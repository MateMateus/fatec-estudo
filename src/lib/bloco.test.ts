import { describe, expect, it } from 'vitest';
import { criarRng } from './aleatorio';
import { calcularEstados, contadorBlocos } from './agenda';
import { montarBloco, prioridadeDisciplinas } from './bloco';
import { diaLocal } from './datas';
import type { Questao, Resposta } from './tipos';

const DISC = ['Matemática', 'Português', 'Física', 'Química', 'Biologia', 'História', 'Geografia', 'Inglês', 'Raciocínio Lógico', 'Multidisciplinar'];

function questao(id: string, disciplina: string, podeEmbaralhar = true): Questao {
  return {
    id, edicao: 'x', numero: 1, disciplina, topico: 't-' + disciplina, assunto: '', apoioId: null, enunciado: '', figura: null,
    dependeFigura: false, imagemOriginal: [], alternativas: { A: 'a', B: 'b', C: 'c', D: 'd', E: 'e' }, resposta: 'A',
    anulada: false, retificada: false, podeEmbaralhar, revisao: [], noTreino: true,
  };
}
const banco = DISC.flatMap((d) => Array.from({ length: 8 }, (_, i) => questao(`${d}-${i}`, d)));
const agora = new Date(2026, 10, 10, 9, 0);
const hoje = diaLocal(agora);

function errosOntem(ids: string[]): Resposta[] {
  return ids.map((id, i) => ({
    id: 'r' + i, questao_id: id, alternativa: 'B', confianca: 'certeza', correta: false, tentativa: 1, tipo_erro: null,
    bloco_id: 'ontem', respondida_em: new Date(2026, 10, 9, 10, i).toISOString(),
  }));
}

function montar(respostas: Resposta[], extra: Partial<Parameters<typeof montarBloco>[0]> = {}) {
  return montarBloco({
    questoes: banco, estados: calcularEstados(respostas), hoje, blocosApos: contadorBlocos(respostas),
    pesos: {}, desempenho: {}, rng: criarRng(42), ...extra,
  });
}

describe('montagem do bloco', () => {
  it('tem 10 questões, sem repetição, com no máximo 3 por disciplina', () => {
    const b = montar([]);
    expect(b).toHaveLength(10);
    expect(new Set(b.map((x) => x.questaoId)).size).toBe(10);
    const cont: Record<string, number> = {};
    for (const x of b) { const d = x.questaoId.split('-')[0]; cont[d] = (cont[d] ?? 0) + 1; }
    expect(Math.max(...Object.values(cont))).toBeLessThanOrEqual(3);
  });

  it('coloca no máximo 5 revisões vencidas e completa com novas', () => {
    const vencidas = banco.slice(0, 8).map((q) => q.id).concat(banco.slice(8, 12).map((q) => q.id));
    const b = montar(errosOntem(vencidas));
    expect(b.filter((x) => x.revisao)).toHaveLength(5);
    expect(b).toHaveLength(10);
    for (const x of b.filter((y) => !y.revisao)) expect(vencidas).not.toContain(x.questaoId);
  });

  it('revisão ainda não vencida não entra', () => {
    const r = errosOntem(['Física-0']).map((x) => ({ ...x, respondida_em: new Date(2026, 10, 10, 8, 0).toISOString(), bloco_id: 'agora' }));
    const b = montar(r);
    expect(b.map((x) => x.questaoId)).not.toContain('Física-0');
  });

  it('prioriza disciplinas de peso 2 e as de pior acerto', () => {
    const pesos = { Matemática: 2, Português: 2 };
    const desempenho = { Física: { acertos: 1, total: 10 }, Química: { acertos: 9, total: 10 } };
    const ordem = prioridadeDisciplinas(DISC, pesos, desempenho, criarRng(1));
    expect(ordem.slice(0, 2).sort()).toEqual(['Matemática', 'Português']);
    expect(ordem.indexOf('Física')).toBeLessThan(ordem.indexOf('Química'));

    const b = montar([], { pesos, desempenho: Object.fromEntries(DISC.map((d) => [d, { acertos: 5, total: 10 }])) });
    const ids = b.map((x) => x.questaoId);
    expect(ids.filter((i) => i.startsWith('Matemática'))).toHaveLength(2);
    expect(ids.filter((i) => i.startsWith('Português'))).toHaveLength(2);
  });

  it('não passa de 3 por disciplina mesmo com poucas disciplinas disponíveis', () => {
    const poucas = banco.filter((q) => ['Matemática', 'Física'].includes(q.disciplina!));
    const b = montarBloco({ questoes: poucas, estados: new Map(), hoje, blocosApos: () => 0, pesos: {}, desempenho: {}, rng: criarRng(3) });
    expect(b).toHaveLength(6);
  });

  it('sem questões novas, completa com mais revisões vencidas', () => {
    const poucas = banco.slice(0, 7);
    const r = errosOntem(poucas.map((q) => q.id));
    const b = montarBloco({ questoes: poucas, estados: calcularEstados(r), hoje, blocosApos: contadorBlocos(r), pesos: {}, desempenho: {}, rng: criarRng(5) });
    expect(b).toHaveLength(7);
    expect(b.every((x) => x.revisao)).toBe(true);
  });

  it('embaralha alternativas só na volta (revisão) e só quando pode', () => {
    const qs = [questao('p-1', 'Física', true), questao('p-2', 'Física', false), questao('n-1', 'Química', true)];
    const r = errosOntem(['p-1', 'p-2']);
    const b = montarBloco({ questoes: qs, estados: calcularEstados(r), hoje, blocosApos: contadorBlocos(r), pesos: {}, desempenho: {}, rng: criarRng(9) });
    const pega = (id: string) => b.find((x) => x.questaoId === id)!;
    expect([...pega('p-1').ordem].sort()).toEqual(['A', 'B', 'C', 'D', 'E']);
    expect(pega('p-1').ordem).not.toEqual(['A', 'B', 'C', 'D', 'E']);
    expect(pega('p-2').ordem).toEqual(['A', 'B', 'C', 'D', 'E']);
    expect(pega('n-1').ordem).toEqual(['A', 'B', 'C', 'D', 'E']);
  });

  it('questões dominadas não voltam', () => {
    const r: Resposta[] = [1, 3].map((d, i) => ({
      id: 'd' + i, questao_id: 'Física-0', alternativa: 'A', confianca: 'certeza', correta: true, tentativa: 1, tipo_erro: null,
      bloco_id: 'b' + i, respondida_em: new Date(2026, 10, d, 10).toISOString(),
    }));
    for (let s = 0; s < 20; s++) {
      const b = montar(r, { rng: criarRng(s) });
      expect(b.map((x) => x.questaoId)).not.toContain('Física-0');
    }
  });
});
