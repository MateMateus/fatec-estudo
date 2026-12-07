import { respostasPrincipais, type EstadoQuestao } from './agenda';
import type { Desempenho } from './bloco';
import type { Questao, Resposta, TipoErro } from './tipos';

export function desempenhoPor(respostas: Resposta[], questoes: Map<string, Questao>, chave: (q: Questao) => string | null): Record<string, Desempenho> {
  const out: Record<string, Desempenho> = {};
  for (const r of respostasPrincipais(respostas)) {
    const q = questoes.get(r.questao_id);
    const k = q && chave(q);
    if (!k) continue;
    out[k] ??= { acertos: 0, total: 0 };
    out[k].total++;
    if (r.correta) out[k].acertos++;
  }
  return out;
}

/** Erros (tentativa 1) por tópico, ignorando as respostas de um bloco (o que está em andamento). */
export function errosPorTopico(respostas: Resposta[], questoes: Map<string, Questao>, ignorarBloco?: string): Record<string, number> {
  const out: Record<string, number> = {};
  for (const r of respostas) {
    if (r.tentativa !== 1 || r.correta !== false || r.bloco_id === ignorarBloco) continue;
    const q = questoes.get(r.questao_id);
    if (q) out[q.topico] = (out[q.topico] ?? 0) + 1;
  }
  return out;
}

export function contarStatus(questoes: Questao[], estados: Map<string, EstadoQuestao>) {
  const c = { nova: 0, revisao: 0, dominada: 0 };
  for (const q of questoes) c[estados.get(q.id)?.status ?? 'nova']++;
  return c;
}

export function contarTiposErro(respostas: Resposta[]): Record<TipoErro, number> {
  const c: Record<TipoErro, number> = { conteudo: 0, interpretacao: 0, conta: 0, distracao: 0 };
  for (const r of respostas) if (r.tentativa === 0 && r.tipo_erro) c[r.tipo_erro]++;
  return c;
}

/**
 * Estimativa da nota objetiva: cada disciplina pesa (peso configurado × nº médio de questões dela por prova),
 * e entra com a taxa de acerto atual. Só entram disciplinas que já têm respostas.
 */
export function estimativaNota(
  desempenho: Record<string, Desempenho>,
  pesos: Record<string, number>,
  mediaQuestoesPorProva: Record<string, number>,
): { percentual: number; cobertura: number } | null {
  let num = 0, den = 0, cobertas = 0, totalQ = 0;
  for (const [d, n] of Object.entries(mediaQuestoesPorProva)) {
    totalQ += n;
    const des = desempenho[d];
    if (!des || des.total === 0) continue;
    const w = (pesos[d] ?? 1) * n;
    num += w * (des.acertos / des.total);
    den += w;
    cobertas += n;
  }
  if (den === 0) return null;
  return { percentual: (num / den) * 100, cobertura: totalQ ? cobertas / totalQ : 0 };
}

export function mediaQuestoesPorProva(provas: { questoes: Questao[] }[]): Record<string, number> {
  const soma: Record<string, number> = {};
  for (const p of provas) for (const q of p.questoes) if (q.disciplina && !q.anulada) soma[q.disciplina] = (soma[q.disciplina] ?? 0) + 1;
  for (const k of Object.keys(soma)) soma[k] /= Math.max(1, provas.length);
  return soma;
}
