import { PGlite } from '@electric-sql/pglite';
import { readFileSync } from 'node:fs';
import { beforeAll, describe, expect, it } from 'vitest';

/**
 * Roda supabase/schema.sql num Postgres embutido (PGlite), com uma imitação mínima do que o
 * Supabase já tem (schema auth, auth.uid(), papéis anon/authenticated), e confere RLS e gatilhos.
 */
const SQL = readFileSync(new URL('../../supabase/schema.sql', import.meta.url), 'utf8');
const U1 = '11111111-1111-4111-8111-111111111111';
const U2 = '22222222-2222-4222-8222-222222222222';
let db: PGlite;

async function como(usuario: string | null, sql: string, params: unknown[] = []) {
  await db.exec(usuario
    ? `set role authenticated; select set_config('teste.uid', '${usuario}', false);`
    : `set role anon; select set_config('teste.uid', '', false);`);
  try {
    return await db.query(sql, params);
  } finally {
    await db.exec('reset role;');
  }
}

beforeAll(async () => {
  db = new PGlite();
  await db.exec(`
    create role anon; create role authenticated;
    create schema auth;
    create table auth.users (id uuid primary key);
    create function auth.uid() returns uuid language sql stable as
      $$ select nullif(current_setting('teste.uid', true), '')::uuid $$;
    grant usage on schema auth to anon, authenticated;
    grant execute on function auth.uid() to anon, authenticated;
    grant usage on schema public to anon, authenticated;
    insert into auth.users values ('${U1}'), ('${U2}');
  `);
  await db.exec(SQL);
  await db.exec(SQL); // idempotente: rodar de novo não pode dar erro
}, 60000);

const resp = (id: string) => `insert into public.respostas (id, questao_id, alternativa, confianca, correta, tentativa, bloco_id, respondida_em)
  values ('${id}', '2024-2-q01', 'A', 'certeza', true, 1, 'b1', now())`;

describe('schema.sql (RLS e regras)', () => {
  it('cada usuário só vê as próprias respostas', async () => {
    await como(U1, resp('aaaaaaaa-0000-4000-8000-000000000001'));
    await como(U2, resp('aaaaaaaa-0000-4000-8000-000000000002'));
    const r1 = await como(U1, 'select id from public.respostas');
    expect(r1.rows).toHaveLength(1);
    const r2 = await como(U2, 'select user_id from public.respostas');
    expect(r2.rows).toEqual([{ user_id: U2 }]);
  });

  it('não dá para gravar em nome de outro usuário', async () => {
    await expect(como(U1, `insert into public.respostas (id, user_id, questao_id, tentativa, bloco_id, respondida_em)
      values ('aaaaaaaa-0000-4000-8000-000000000003', '${U2}', 'x', 1, 'b', now())`)).rejects.toThrow();
  });

  it('respostas não podem ser alteradas nem apagadas', async () => {
    await expect(como(U1, `update public.respostas set correta = false`)).rejects.toThrow();
    await expect(como(U1, `delete from public.respostas`)).rejects.toThrow();
  });

  it('inserir a mesma resposta de novo não duplica (ON CONFLICT DO NOTHING)', async () => {
    await como(U1, resp('aaaaaaaa-0000-4000-8000-000000000001') + ' on conflict (id) do nothing');
    const r = await como(U1, 'select count(*)::int as n from public.respostas');
    expect(r.rows[0]).toEqual({ n: 1 });
  });

  it('sem login (anon) não lê nem grava nada', async () => {
    await expect(como(null, 'select * from public.respostas')).rejects.toThrow();
    await expect(como(null, resp('aaaaaaaa-0000-4000-8000-000000000009'))).rejects.toThrow();
  });

  it('configuração: vence a mais recente, mesmo chegando fora de ordem', async () => {
    const up = (pesos: string, quando: string) => como(U1, `insert into public.config (data_prova, pesos, updated_at)
      values ('2026-12-13', '${pesos}', '${quando}')
      on conflict (user_id) do update set data_prova = excluded.data_prova, pesos = excluded.pesos, updated_at = excluded.updated_at`);
    await up('{"Física":2}', '2026-11-02T10:00:00Z');
    await up('{"Física":1}', '2026-11-01T10:00:00Z'); // mais antiga: ignorada
    const r = await como(U1, 'select pesos from public.config');
    expect(r.rows).toEqual([{ pesos: { 'Física': 2 } }]);
    expect((await como(U2, 'select * from public.config')).rows).toHaveLength(0);
  });

  it('redações e reportes: só o dono vê; versão antiga não sobrescreve a nova', async () => {
    const red = (nota: number, quando: string) => como(U1, `insert into public.redacoes (id, tema, data, nota, updated_at)
      values ('bbbbbbbb-0000-4000-8000-000000000001', 'T', '2026-11-01', ${nota}, '${quando}')
      on conflict (id) do update set nota = excluded.nota, updated_at = excluded.updated_at`);
    await red(9, '2026-11-03T00:00:00Z');
    await red(5, '2026-11-02T00:00:00Z');
    expect((await como(U1, 'select nota::int as nota from public.redacoes')).rows).toEqual([{ nota: 9 }]);
    expect((await como(U2, 'select * from public.redacoes')).rows).toHaveLength(0);
    await como(U1, `insert into public.reportes (id, questao_id, criado_em, updated_at) values ('cccccccc-0000-4000-8000-000000000001', 'q', now(), now())`);
    expect((await como(U2, 'select * from public.reportes')).rows).toHaveLength(0);
  });
});
