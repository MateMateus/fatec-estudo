import { respostasPrincipais } from './agenda';
import type { Questao, Resposta } from './tipos';

/**
 * Relatório a cada 100 questões respondidas (respostas de bloco e de simulado, na ordem em que
 * foram dadas). Só conta a primeira resposta de cada vez que a questão apareceu (tentativa 1);
 * as novas tentativas da correção não entram.
 */

export const TAMANHO_RELATORIO = 100;
/** Abaixo disso a disciplina é apontada como "ruim" (se tiver pelo menos MIN_QUESTOES no período). */
export const LIMITE_RUIM = 0.6;
export const MIN_QUESTOES = 3;

export interface LinhaRelatorio {
  nome: string;
  acertos: number;
  total: number;
  taxa: number;
}

export interface Relatorio {
  numero: number; // 1 = questões 1–100, 2 = 101–200…
  inicio: string;
  fim: string;
  total: number;
  acertos: number;
  erros: number;
  porDisciplina: LinhaRelatorio[]; // pior primeiro
  ruins: LinhaRelatorio[];         // abaixo de 60% (pior primeiro)
  piorTopicos: LinhaRelatorio[];   // até 5 tópicos com mais erros
  /** Diferença de acerto (pontos percentuais) para o relatório anterior; null no primeiro. */
  variacao: number | null;
}

function agrupar(rs: Resposta[], questoes: Map<string, Questao>, chave: (q: Questao) => string | null): LinhaRelatorio[] {
  const m = new Map<string, { acertos: number; total: number }>();
  for (const r of rs) {
    const q = questoes.get(r.questao_id);
    const k = q ? chave(q) : null;
    if (!k) continue;
    const x = m.get(k) ?? { acertos: 0, total: 0 };
    x.total++;
    if (r.correta) x.acertos++;
    m.set(k, x);
  }
  return [...m.entries()]
    .map(([nome, x]) => ({ nome, ...x, taxa: x.acertos / x.total }))
    .sort((a, b) => a.taxa - b.taxa || b.total - a.total || a.nome.localeCompare(b.nome));
}

export function relatorios(respostas: Resposta[], questoes: Map<string, Questao>): Relatorio[] {
  const principais = respostasPrincipais(respostas);
  const out: Relatorio[] = [];
  for (let i = 0; i + TAMANHO_RELATORIO <= principais.length; i += TAMANHO_RELATORIO) {
    const lote = principais.slice(i, i + TAMANHO_RELATORIO);
    const acertos = lote.filter((r) => r.correta).length;
    const porDisciplina = agrupar(lote, questoes, (q) => q.disciplina);
    const topicos = agrupar(lote, questoes, (q) => q.topico)
      .filter((t) => t.total - t.acertos > 0)
      .sort((a, b) => (b.total - b.acertos) - (a.total - a.acertos) || a.taxa - b.taxa)
      .slice(0, 5);
    const anterior = out.at(-1);
    out.push({
      numero: out.length + 1,
      inicio: lote[0].respondida_em,
      fim: lote[lote.length - 1].respondida_em,
      total: lote.length,
      acertos,
      erros: lote.length - acertos,
      porDisciplina,
      ruins: porDisciplina.filter((d) => d.total >= MIN_QUESTOES && d.taxa < LIMITE_RUIM),
      piorTopicos: topicos,
      variacao: anterior ? Math.round((acertos / lote.length - anterior.acertos / anterior.total) * 100) : null,
    });
  }
  return out;
}

/** Quantas respostas faltam para o próximo relatório. */
export function faltamParaRelatorio(respostas: Resposta[]): number {
  const n = respostasPrincipais(respostas).length;
  return TAMANHO_RELATORIO - (n % TAMANHO_RELATORIO);
}
