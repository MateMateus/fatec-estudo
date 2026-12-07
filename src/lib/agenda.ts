import { diaLocal, somarDias } from './datas';
import type { Resposta } from './tipos';

/**
 * Agendamento — o estado de cada questão é SEMPRE recalculado a partir do registro de respostas.
 *
 * Só contam as respostas de tentativa 1 (bloco ou simulado). As tentativas da correção
 * (2 e 3) e a classificação do erro (0) não mexem no agendamento.
 *
 * - Errou, ou acertou chutando → ciclo recomeça: volta no MESMO dia com pelo menos 1 bloco de
 *   intervalo (etapa 0); depois em 2 dias (etapa 1); depois em 5 dias (etapa 2, e de 5 em 5 dias
 *   até dominar).
 * - Acertou (com certeza ou em dúvida) → avança uma etapa. Questão nova acertada entra direto
 *   na etapa de 2 dias (não precisa repetir no mesmo dia).
 * - Dominada = 2 acertos "com certeza" em dias diferentes desde o último erro/chute.
 */

export type Status = 'nova' | 'revisao' | 'dominada';

export interface EstadoQuestao {
  status: Status;
  etapa: number; // 0 = mesmo dia (+1 bloco), 1 = 2 dias, 2 = 5 dias
  venceDia: string | null;
  /** Para a etapa 0: momento da resposta que (re)iniciou o ciclo. */
  reinicioEm: string | null;
  diasCerteza: string[];
  respondidas: number;
  acertos: number;
  ultimaEm: string | null;
}

export const INTERVALOS = [0, 2, 5];

export function estadoNovo(): EstadoQuestao {
  return { status: 'nova', etapa: 0, venceDia: null, reinicioEm: null, diasCerteza: [], respondidas: 0, acertos: 0, ultimaEm: null };
}

export function respostasPrincipais(respostas: Iterable<Resposta>): Resposta[] {
  const r: Resposta[] = [];
  for (const x of respostas) if (x.tentativa === 1 && x.correta !== null) r.push(x);
  return r.sort((a, b) => (a.respondida_em < b.respondida_em ? -1 : a.respondida_em > b.respondida_em ? 1 : a.id < b.id ? -1 : 1));
}

export function aplicar(e: EstadoQuestao, r: Resposta): EstadoQuestao {
  const dia = diaLocal(r.respondida_em);
  const s: EstadoQuestao = { ...e, diasCerteza: [...e.diasCerteza], respondidas: e.respondidas + 1, ultimaEm: r.respondida_em };
  if (r.correta) s.acertos++;
  if (!r.correta || r.confianca === 'chutei') {
    s.status = 'revisao';
    s.etapa = 0;
    s.venceDia = dia;
    s.reinicioEm = r.respondida_em;
    s.diasCerteza = [];
    return s;
  }
  if (r.confianca === 'certeza' && !s.diasCerteza.includes(dia)) s.diasCerteza.push(dia);
  if (s.diasCerteza.length >= 2) {
    s.status = 'dominada';
    s.venceDia = null;
    s.reinicioEm = null;
    return s;
  }
  s.etapa = e.status === 'nova' ? 1 : Math.min(e.etapa + 1, INTERVALOS.length - 1);
  s.status = 'revisao';
  s.venceDia = somarDias(dia, INTERVALOS[s.etapa]);
  s.reinicioEm = null;
  return s;
}

export function calcularEstados(respostas: Iterable<Resposta>): Map<string, EstadoQuestao> {
  const porQuestao = new Map<string, EstadoQuestao>();
  for (const r of respostasPrincipais(respostas)) {
    porQuestao.set(r.questao_id, aplicar(porQuestao.get(r.questao_id) ?? estadoNovo(), r));
  }
  return porQuestao;
}

/**
 * Quantos blocos de estudo (não simulados) começaram depois de um instante.
 * Um bloco "começa" na primeira resposta de tentativa 1 dele.
 */
export function contadorBlocos(respostas: Iterable<Resposta>): (desde: string) => number {
  const inicio = new Map<string, string>();
  for (const r of respostas) {
    if (r.tentativa !== 1 || r.bloco_id.startsWith('sim-')) continue;
    const atual = inicio.get(r.bloco_id);
    if (!atual || r.respondida_em < atual) inicio.set(r.bloco_id, r.respondida_em);
  }
  const inicios = [...inicio.values()].sort();
  return (desde: string) => inicios.filter((t) => t > desde).length;
}

/**
 * A etapa 0 vence quando já houve pelo menos 1 bloco começado DEPOIS da resposta errada
 * (o bloco logo seguinte ainda não pode trazê-la; o próximo depois dele pode), ou já virou o dia.
 * O bloco do próprio erro começou antes (ou no mesmo instante) da resposta, então não conta.
 */
export function estaVencida(e: EstadoQuestao, hoje: string, blocosApos: (desde: string) => number): boolean {
  if (e.status !== 'revisao' || !e.venceDia) return false;
  if (e.etapa === 0) {
    if (hoje > e.venceDia) return true;
    if (hoje < e.venceDia) return false;
    return e.reinicioEm !== null && blocosApos(e.reinicioEm) >= 1;
  }
  return hoje >= e.venceDia;
}
