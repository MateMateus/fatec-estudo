import { openDB, type DBSchema, type IDBPDatabase } from 'idb';
import type { ItemFila } from '../sync/motor';
import { novoId } from './aleatorio';
import type { Config, RegistroRedacao, Reporte, Resposta } from './tipos';

/**
 * Banco local (IndexedDB). Tudo grava aqui na hora.
 * - "fila": o que ainda precisa subir para o servidor (só usada com conta Supabase).
 * - "local": o que é só deste aparelho (bloco/simulado em andamento, resumos vistos, cursor da sincronização).
 */
interface Esquema extends DBSchema {
  respostas: { key: string; value: Resposta; indexes: { questao: string } };
  config: { key: string; value: Config };
  redacoes: { key: string; value: RegistroRedacao };
  reportes: { key: string; value: Reporte };
  local: { key: string; value: unknown };
  fila: { key: string; value: ItemFila };
}

export const CONFIG_PADRAO: Config = { dataProva: '2026-12-13', pesos: {}, updated_at: '1970-01-01T00:00:00.000Z' };

let promessa: Promise<IDBPDatabase<Esquema>> | null = null;
export function abrir(nome = 'fatec-estudo'): Promise<IDBPDatabase<Esquema>> {
  promessa ??= openDB<Esquema>(nome, 2, {
    upgrade(db, versaoAntiga) {
      if (versaoAntiga < 1) {
        db.createObjectStore('respostas', { keyPath: 'id' }).createIndex('questao', 'questao_id');
        db.createObjectStore('config');
        db.createObjectStore('redacoes', { keyPath: 'id' });
        db.createObjectStore('reportes', { keyPath: 'id' });
        db.createObjectStore('local');
      }
      if (versaoAntiga < 2) db.createObjectStore('fila', { keyPath: 'id' });
    },
  });
  return promessa;
}

/** Quando há conta conectada, cada escrita também entra na fila de sincronização. */
let usarFila = false;
export function ativarFila(ativa: boolean) { usarFila = ativa; }

async function enfileirar(itens: Omit<ItemFila, 'id'>[]) {
  if (!usarFila || !itens.length) return;
  const db = await abrir();
  const tx = db.transaction('fila', 'readwrite');
  await Promise.all(itens.map((i) => tx.store.put({ ...i, id: novoId() } as ItemFila)));
  await tx.done;
}

export async function lerTudo() {
  const db = await abrir();
  const [respostas, config, redacoes, reportes] = await Promise.all([
    db.getAll('respostas'), db.get('config', 'eu'), db.getAll('redacoes'), db.getAll('reportes'),
  ]);
  return { respostas, config: config ?? CONFIG_PADRAO, redacoes, reportes };
}

/** Grava respostas (só inserção: id que já existe é mantido). Devolve as que eram novas. */
async function gravarRespostas(rs: Resposta[]): Promise<Resposta[]> {
  const db = await abrir();
  const tx = db.transaction('respostas', 'readwrite');
  const novas: Resposta[] = [];
  for (const r of rs) {
    if (!(await tx.store.get(r.id))) { await tx.store.put(r); novas.push(r); }
  }
  await tx.done;
  return novas;
}

export async function inserirRespostas(rs: Resposta[]) {
  const novas = await gravarRespostas(rs);
  await enfileirar(novas.map((valor) => ({ tipo: 'resposta' as const, valor })));
}
export async function salvarConfig(c: Config) {
  await (await abrir()).put('config', c, 'eu');
  await enfileirar([{ tipo: 'config', valor: c }]);
}
export async function salvarRedacao(r: RegistroRedacao) {
  await (await abrir()).put('redacoes', r);
  await enfileirar([{ tipo: 'redacao', valor: r }]);
}
export async function salvarReporte(r: Reporte) {
  await (await abrir()).put('reportes', r);
  await enfileirar([{ tipo: 'reporte', valor: r }]);
}

/** Junta dados vindos de fora (servidor ou backup) sem colocar na fila. */
export async function incorporar(p: { respostas: Resposta[]; config: Config | null; redacoes: RegistroRedacao[]; reportes: Reporte[] }) {
  await gravarRespostas(p.respostas);
  const db = await abrir();
  const atual = (await db.get('config', 'eu')) ?? CONFIG_PADRAO;
  if (p.config && p.config.updated_at > atual.updated_at) await db.put('config', p.config, 'eu');
  for (const r of p.redacoes) {
    const a = await db.get('redacoes', r.id);
    if (!a || r.updated_at > a.updated_at) await db.put('redacoes', r);
  }
  for (const r of p.reportes) {
    const a = await db.get('reportes', r.id);
    if (!a || r.updated_at > a.updated_at) await db.put('reportes', r);
  }
}

export async function lerFila(): Promise<ItemFila[]> {
  return (await abrir()).getAll('fila');
}
export async function contarFila(): Promise<number> {
  return (await abrir()).count('fila');
}
export async function removerDaFila(ids: string[]) {
  const db = await abrir();
  const tx = db.transaction('fila', 'readwrite');
  await Promise.all(ids.map((id) => tx.store.delete(id)));
  await tx.done;
}

export async function lerLocal<T>(chave: string): Promise<T | undefined> {
  return (await (await abrir()).get('local', chave)) as T | undefined;
}
export async function salvarLocal(chave: string, valor: unknown) {
  const db = await abrir();
  if (valor === undefined) await db.delete('local', chave);
  else await db.put('local', valor, chave);
}
