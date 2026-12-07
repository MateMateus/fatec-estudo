import { describe, expect, it } from 'vitest';
import { faltamParaRelatorio, relatorios } from './relatorio';
import type { Questao, Resposta } from './tipos';

const q = (id: string, disciplina: string, topico: string) => ({ id, disciplina, topico } as Questao);
const questoes = new Map<string, Questao>([
  ['m1', q('m1', 'Matemática', 'Porcentagem')],
  ['p1', q('p1', 'Português', 'Interpretação de texto')],
  ['f1', q('f1', 'Física', 'Cinemática')],
]);

let n = 0;
function r(questao: string, correta: boolean, tentativa = 1): Resposta {
  n++;
  return {
    id: 'r' + n, questao_id: questao, alternativa: 'A', confianca: 'certeza', correta, tentativa, tipo_erro: null,
    bloco_id: 'b', respondida_em: new Date(2026, 11, 1, 0, n).toISOString(),
  };
}

/** 100 respostas: Matemática 40 (10 certas), Português 40 (36 certas), Física 20 (12 certas). */
function lote(): Resposta[] {
  const out: Resposta[] = [];
  for (let i = 0; i < 40; i++) out.push(r('m1', i < 10));
  for (let i = 0; i < 40; i++) out.push(r('p1', i < 36));
  for (let i = 0; i < 20; i++) out.push(r('f1', i < 12));
  return out;
}

describe('relatório a cada 100 questões', () => {
  it('não gera relatório antes de 100 respostas', () => {
    const rs = lote().slice(0, 99);
    expect(relatorios(rs, questoes)).toHaveLength(0);
    expect(faltamParaRelatorio(rs)).toBe(1);
  });

  it('conta erros e aponta as disciplinas ruins (abaixo de 60%), a pior primeiro', () => {
    const [rel] = relatorios(lote(), questoes);
    expect(rel.total).toBe(100);
    expect(rel.acertos).toBe(58);
    expect(rel.erros).toBe(42);
    expect(rel.ruins.map((d) => d.nome)).toEqual(['Matemática']);   // 25%; Física 60% não é "ruim"
    expect(rel.porDisciplina.map((d) => d.nome)).toEqual(['Matemática', 'Física', 'Português']);
    expect(rel.piorTopicos[0]).toMatchObject({ nome: 'Porcentagem', total: 40, acertos: 10 });
    expect(rel.variacao).toBeNull();
  });

  it('tentativas da correção não contam; o segundo relatório compara com o primeiro', () => {
    const rs = [...lote(), r('m1', true, 2), r('m1', true, 3)];
    expect(relatorios(rs, questoes)).toHaveLength(1);
    const segundo = Array.from({ length: 100 }, () => r('p1', true));
    const rels = relatorios([...rs, ...segundo], questoes);
    expect(rels).toHaveLength(2);
    expect(rels[1].acertos).toBe(100);
    expect(rels[1].variacao).toBe(42);
    expect(rels[1].ruins).toHaveLength(0);
  });
});
