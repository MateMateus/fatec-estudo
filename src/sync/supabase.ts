import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import * as db from '../lib/db';
import type { Config, RegistroRedacao, Reporte, Resposta } from '../lib/tipos';
import type { LocalSync, Pacote, Remoto } from './motor';

/**
 * Conexão com o Supabase. Só usa a chave PÚBLICA (anon/publishable), vinda de variável de ambiente.
 * Sem VITE_SUPABASE_URL e VITE_SUPABASE_ANON_KEY o app roda em modo local.
 */
const URL_SUPABASE = (import.meta.env.VITE_SUPABASE_URL as string | undefined)?.trim();
const CHAVE = (import.meta.env.VITE_SUPABASE_ANON_KEY as string | undefined)?.trim();

/** Recusa chave secreta: a service_role nunca pode ir para o navegador. */
export function chaveProibida(chave: string): boolean {
  if (chave.startsWith('sb_secret_')) return true;
  const partes = chave.split('.');
  if (partes.length === 3) {
    try {
      const corpo = JSON.parse(atob(partes[1].replace(/-/g, '+').replace(/_/g, '/')));
      return corpo?.role === 'service_role';
    } catch { return false; }
  }
  return false;
}

export const erroConfiguracao: string | null =
  URL_SUPABASE && CHAVE && chaveProibida(CHAVE)
    ? 'A chave configurada é a service_role/secret. Use a chave pública (anon / publishable) em VITE_SUPABASE_ANON_KEY.'
    : null;

export const supabase: SupabaseClient | null =
  URL_SUPABASE && CHAVE && !erroConfiguracao
    ? createClient(URL_SUPABASE, CHAVE, { auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: false } })
    : null;

/**
 * Login automático (opcional): se VITE_SYNC_EMAIL e VITE_SYNC_SENHA estiverem definidos, o app entra
 * sozinho com esse usuário em todo aparelho, sem tela de login.
 * ATENÇÃO: variáveis VITE_ vão dentro do JavaScript publicado; quem abrir o código do site consegue ler.
 */
const EMAIL_AUTO = (import.meta.env.VITE_SYNC_EMAIL as string | undefined)?.trim();
const SENHA_AUTO = import.meta.env.VITE_SYNC_SENHA as string | undefined;
export const loginAutomatico: { email: string; senha: string } | null =
  supabase && EMAIL_AUTO && SENHA_AUTO ? { email: EMAIL_AUTO, senha: SENHA_AUTO } : null;

// ---- conversão app ↔ colunas ----
const deConfig = (c: Config) => ({ data_prova: c.dataProva, pesos: c.pesos, updated_at: c.updated_at });
const paraConfig = (r: Record<string, unknown>): Config => ({ dataProva: String(r.data_prova), pesos: (r.pesos ?? {}) as Record<string, number>, updated_at: new Date(String(r.updated_at)).toISOString() });
const deRedacao = (r: RegistroRedacao) => ({ id: r.id, edicao: r.edicao, tema: r.tema, data: r.data, nota: r.nota, duracao_seg: r.duracaoSeg, observacao: r.observacao, removida: !!r.removida, updated_at: r.updated_at });
const paraRedacao = (r: Record<string, unknown>): RegistroRedacao => ({
  id: String(r.id), edicao: (r.edicao as string | null) ?? null, tema: String(r.tema), data: String(r.data),
  nota: r.nota === null || r.nota === undefined ? null : Number(r.nota), duracaoSeg: (r.duracao_seg as number | null) ?? null,
  observacao: String(r.observacao ?? ''), removida: !!r.removida, updated_at: new Date(String(r.updated_at)).toISOString(),
});
const deReporte = (r: Reporte) => ({ id: r.id, questao_id: r.questao_id, texto: r.texto, criado_em: r.criado_em, resolvido: r.resolvido, updated_at: r.updated_at });
const paraReporte = (r: Record<string, unknown>): Reporte => ({
  id: String(r.id), questao_id: String(r.questao_id), texto: String(r.texto ?? ''), criado_em: new Date(String(r.criado_em)).toISOString(),
  resolvido: !!r.resolvido, updated_at: new Date(String(r.updated_at)).toISOString(),
});
const deResposta = (r: Resposta) => ({
  id: r.id, questao_id: r.questao_id, alternativa: r.alternativa, confianca: r.confianca, correta: r.correta,
  tentativa: r.tentativa, tipo_erro: r.tipo_erro, bloco_id: r.bloco_id, respondida_em: r.respondida_em,
});
const paraResposta = (r: Record<string, unknown>): Resposta => ({
  id: String(r.id), questao_id: String(r.questao_id), alternativa: (r.alternativa as Resposta['alternativa']) ?? null,
  confianca: (r.confianca as Resposta['confianca']) ?? null, correta: (r.correta as boolean | null) ?? null, tentativa: Number(r.tentativa),
  tipo_erro: (r.tipo_erro as Resposta['tipo_erro']) ?? null, bloco_id: String(r.bloco_id), respondida_em: new Date(String(r.respondida_em)).toISOString(),
});

const LOTE = 500;
const PAGINA = 1000;
/** Margem para trás no cursor: transações longas podem gravar com hora um pouco anterior. Juntar é idempotente. */
const MARGEM_MS = 5 * 60 * 1000;

function falhou(e: { message: string } | null, oque: string) {
  if (e) throw new Error(`${oque}: ${e.message}`);
}

export function remotoSupabase(cli: SupabaseClient): Remoto {
  return {
    async enviar(p: Pacote) {
      for (let i = 0; i < p.respostas.length; i += LOTE) {
        const { error } = await cli.from('respostas').upsert(p.respostas.slice(i, i + LOTE).map(deResposta), { onConflict: 'id', ignoreDuplicates: true });
        falhou(error, 'enviar respostas');
      }
      if (p.config) falhou((await cli.from('config').upsert(deConfig(p.config), { onConflict: 'user_id' })).error, 'enviar configuração');
      if (p.redacoes.length) falhou((await cli.from('redacoes').upsert(p.redacoes.map(deRedacao), { onConflict: 'id' })).error, 'enviar redações');
      if (p.reportes.length) falhou((await cli.from('reportes').upsert(p.reportes.map(deReporte), { onConflict: 'id' })).error, 'enviar reportes');
    },

    async baixar(desde: string | null) {
      const corte = desde ? new Date(Date.parse(desde) - MARGEM_MS).toISOString() : null;
      let maior = desde ?? '1970-01-01T00:00:00.000Z';
      const pegar = async (tabela: string) => {
        const linhas: Record<string, unknown>[] = [];
        for (let de = 0; ; de += PAGINA) {
          let q = cli.from(tabela).select('*').order('servidor_em', { ascending: true }).order(tabela === 'config' ? 'user_id' : 'id').range(de, de + PAGINA - 1);
          if (corte) q = q.gt('servidor_em', corte);
          const { data, error } = await q;
          falhou(error, `baixar ${tabela}`);
          linhas.push(...(data ?? []));
          if (!data || data.length < PAGINA) break;
        }
        for (const l of linhas) { const t = new Date(String(l.servidor_em)).toISOString(); if (t > maior) maior = t; }
        return linhas;
      };
      const [rs, cs, reds, reps] = await Promise.all([pegar('respostas'), pegar('config'), pegar('redacoes'), pegar('reportes')]);
      return {
        pacote: { respostas: rs.map(paraResposta), config: cs[0] ? paraConfig(cs[0]) : null, redacoes: reds.map(paraRedacao), reportes: reps.map(paraReporte) },
        cursor: maior,
      };
    },
  };
}

/** O aparelho (IndexedDB) visto pelo motor de sincronização. O cursor é guardado por usuário. */
export function localIndexedDb(userId: string): LocalSync {
  const chave = 'cursorSync:' + userId;
  return {
    dados: () => db.lerTudo(),
    incorporar: (p) => db.incorporar(p),
    fila: () => db.lerFila(),
    removerDaFila: (ids) => db.removerDaFila(ids),
    cursor: async () => (await db.lerLocal<string>(chave)) ?? null,
    definirCursor: (c) => db.salvarLocal(chave, c),
  };
}

/** Força a próxima sincronização a subir tudo de novo (usado depois de importar um backup). */
export async function reenviarTudo(userId: string) {
  await db.salvarLocal('cursorSync:' + userId, undefined);
}
