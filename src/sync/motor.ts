import { juntar, type Dados } from '../lib/backup';
import type { Config, RegistroRedacao, Reporte, Resposta } from '../lib/tipos';

/**
 * Sincronização offline-first.
 * - Toda escrita grava no aparelho e entra numa fila.
 * - sincronizar(): sobe a fila e depois baixa o que mudou no servidor desde o último cursor.
 * - Respostas são só de inserção (união por id). Configuração, redações e reportes: vence o
 *   updated_at mais recente (o servidor também garante isso com um gatilho).
 * - Na primeira sincronização (sem cursor) sobe tudo o que existe no aparelho: é assim que o
 *   progresso do modo local vai para a conta.
 */

export type ItemFila =
  | { id: string; tipo: 'resposta'; valor: Resposta }
  | { id: string; tipo: 'config'; valor: Config }
  | { id: string; tipo: 'redacao'; valor: RegistroRedacao }
  | { id: string; tipo: 'reporte'; valor: Reporte };

export interface Pacote {
  respostas: Resposta[];
  config: Config | null;
  redacoes: RegistroRedacao[];
  reportes: Reporte[];
}

export interface LocalSync {
  dados(): Promise<Dados>;
  /** Junta dados vindos do servidor no aparelho (sem colocar na fila). */
  incorporar(p: Pacote): Promise<void>;
  fila(): Promise<ItemFila[]>;
  removerDaFila(ids: string[]): Promise<void>;
  cursor(): Promise<string | null>;
  definirCursor(c: string): Promise<void>;
}

export interface Remoto {
  enviar(p: Pacote): Promise<void>;
  /** Tudo que o servidor recebeu/alterou depois de `desde` (null = tudo) e o novo cursor. */
  baixar(desde: string | null): Promise<{ pacote: Pacote; cursor: string }>;
}

export function itensParaPacote(itens: ItemFila[]): Pacote {
  const p: Pacote = { respostas: [], config: null, redacoes: [], reportes: [] };
  for (const i of itens) {
    if (i.tipo === 'resposta') p.respostas.push(i.valor);
    else if (i.tipo === 'config') { if (!p.config || i.valor.updated_at > p.config.updated_at) p.config = i.valor; }
    else if (i.tipo === 'redacao') p.redacoes.push(i.valor);
    else p.reportes.push(i.valor);
  }
  return p;
}

export function vazio(p: Pacote): boolean {
  return !p.respostas.length && !p.config && !p.redacoes.length && !p.reportes.length;
}

/** Junta um pacote remoto com os dados locais (mesma regra do backup). */
export function juntarPacote(local: Dados, p: Pacote): Dados {
  return juntar(local, { respostas: p.respostas, config: p.config ?? local.config, redacoes: p.redacoes, reportes: p.reportes });
}

export async function sincronizar(local: LocalSync, remoto: Remoto): Promise<{ enviados: number; recebidos: number }> {
  const fila = await local.fila();
  const cursor = await local.cursor();
  let envio = itensParaPacote(fila);
  if (cursor === null) {
    const d = await local.dados();
    envio = { respostas: d.respostas, config: d.config, redacoes: d.redacoes, reportes: d.reportes };
    // A configuração padrão (nunca salva) não deve sobrescrever a de outro aparelho.
    if (d.config.updated_at <= '1970-01-01T00:00:00.000Z') envio.config = null;
  }
  const enviados = envio.respostas.length + (envio.config ? 1 : 0) + envio.redacoes.length + envio.reportes.length;
  if (!vazio(envio)) await remoto.enviar(envio);
  if (fila.length) await local.removerDaFila(fila.map((i) => i.id));

  const { pacote, cursor: novo } = await remoto.baixar(cursor);
  if (!vazio(pacote)) await local.incorporar(pacote);
  await local.definirCursor(novo);
  const recebidos = pacote.respostas.length + (pacote.config ? 1 : 0) + pacote.redacoes.length + pacote.reportes.length;
  return { enviados, recebidos };
}
