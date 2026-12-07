import { embaralhar } from './aleatorio';
import { estaVencida, type EstadoQuestao } from './agenda';
import { LETRAS, type Letra, type Questao } from './tipos';

export interface ItemBloco {
  questaoId: string;
  revisao: boolean;
  /** ordem[i] = letra ORIGINAL mostrada na posição i (A, B, C…). */
  ordem: Letra[];
}

export interface Desempenho {
  acertos: number;
  total: number;
}

export interface EntradaBloco {
  /** Questões elegíveis (no treino, não anuladas, não reportadas, fora de provas de simulado). */
  questoes: Questao[];
  estados: Map<string, EstadoQuestao>;
  hoje: string;
  blocosApos: (desde: string) => number;
  pesos: Record<string, number>;
  desempenho: Record<string, Desempenho>;
  rng?: () => number;
  tamanho?: number;
  maxRevisoes?: number;
  maxPorDisciplina?: number;
}

export function revisoesVencidas(e: Pick<EntradaBloco, 'questoes' | 'estados' | 'hoje' | 'blocosApos'>): Questao[] {
  return e.questoes
    .filter((q) => {
      const s = e.estados.get(q.id);
      return !!s && estaVencida(s, e.hoje, e.blocosApos);
    })
    .sort((a, b) => {
      const sa = e.estados.get(a.id)!, sb = e.estados.get(b.id)!;
      return (sa.venceDia ?? '').localeCompare(sb.venceDia ?? '') || (sa.ultimaEm ?? '').localeCompare(sb.ultimaEm ?? '');
    });
}

/** Taxa de acerto; disciplina ainda sem respostas conta como 0 (entra primeiro, para ser medida). */
export function taxa(d?: Desempenho): number {
  return d && d.total > 0 ? d.acertos / d.total : 0;
}

/** Ordem de prioridade das disciplinas para questões novas: peso maior primeiro, depois pior taxa de acerto. */
export function prioridadeDisciplinas(disciplinas: string[], pesos: Record<string, number>, desempenho: Record<string, Desempenho>, rng: () => number): string[] {
  const sorteio = new Map(disciplinas.map((d) => [d, rng()]));
  return [...disciplinas].sort((a, b) =>
    (pesos[b] ?? 1) - (pesos[a] ?? 1) || taxa(desempenho[a]) - taxa(desempenho[b]) || sorteio.get(a)! - sorteio.get(b)!,
  );
}

export function ordemAlternativas(q: Questao, revisao: boolean, rng: () => number): Letra[] {
  return revisao && q.podeEmbaralhar ? embaralhar(LETRAS, rng) : [...LETRAS];
}

/**
 * Monta um bloco: primeiro as revisões vencidas (no máximo 5); o resto são questões novas,
 * priorizando disciplinas de peso maior e de pior acerto, com no máximo 3 da mesma disciplina
 * no bloco. Se faltarem novas, completa com mais revisões vencidas. A ordem final é misturada.
 */
export function montarBloco(e: EntradaBloco): ItemBloco[] {
  const rng = e.rng ?? Math.random;
  const tamanho = e.tamanho ?? 10;
  const maxRev = e.maxRevisoes ?? 5;
  const maxDisc = e.maxPorDisciplina ?? 3;

  const vencidas = revisoesVencidas(e);
  const escolhidas: { q: Questao; revisao: boolean }[] = vencidas.slice(0, Math.min(maxRev, tamanho)).map((q) => ({ q, revisao: true }));
  const porDisc = new Map<string, number>();
  for (const { q } of escolhidas) porDisc.set(q.disciplina ?? '', (porDisc.get(q.disciplina ?? '') ?? 0) + 1);

  const novasPorDisc = new Map<string, Questao[]>();
  for (const q of e.questoes) {
    if (e.estados.get(q.id)?.status && e.estados.get(q.id)!.status !== 'nova') continue;
    const d = q.disciplina ?? '';
    if (!novasPorDisc.has(d)) novasPorDisc.set(d, []);
    novasPorDisc.get(d)!.push(q);
  }
  for (const [d, l] of novasPorDisc) novasPorDisc.set(d, embaralhar(l, rng));
  const ordem = prioridadeDisciplinas([...novasPorDisc.keys()], e.pesos, e.desempenho, rng);

  // Passo 1: até 2 por disciplina, na ordem de prioridade (mistura e prioriza); passo 2: até o limite (3).
  for (const limite of [Math.min(2, maxDisc), maxDisc]) {
    for (const d of ordem) {
      const fila = novasPorDisc.get(d)!;
      while (escolhidas.length < tamanho && fila.length > 0 && (porDisc.get(d) ?? 0) < limite) {
        escolhidas.push({ q: fila.shift()!, revisao: false });
        porDisc.set(d, (porDisc.get(d) ?? 0) + 1);
      }
      if (escolhidas.length >= tamanho) break;
    }
  }
  // Faltou questão nova: completa com as demais revisões vencidas.
  for (const q of vencidas.slice(escolhidas.filter((x) => x.revisao).length)) {
    if (escolhidas.length >= tamanho) break;
    escolhidas.push({ q, revisao: true });
  }

  return embaralhar(escolhidas, rng).map(({ q, revisao }) => ({ questaoId: q.id, revisao, ordem: ordemAlternativas(q, revisao, rng) }));
}
