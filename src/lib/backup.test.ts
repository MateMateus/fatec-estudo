import { describe, expect, it } from 'vitest';
import { calcularEstados } from './agenda';
import { gerarBackup, juntar, lerBackup, type Dados } from './backup';
import type { Resposta } from './tipos';

const r = (id: string, q: string, correta: boolean, dia: number): Resposta => ({
  id, questao_id: q, alternativa: 'A', confianca: 'certeza', correta, tentativa: 1, tipo_erro: null,
  bloco_id: 'b' + id, respondida_em: new Date(2026, 10, dia, 10).toISOString(),
});
const vazio = (): Dados => ({ respostas: [], config: { dataProva: '2026-12-13', pesos: {}, updated_at: '2026-01-01' }, redacoes: [], reportes: [] });

describe('backup e junção', () => {
  it('importar o mesmo backup duas vezes não duplica nada', () => {
    const a = { ...vazio(), respostas: [r('1', 'q', true, 1)] };
    const j = juntar(juntar(vazio(), a), a);
    expect(j.respostas).toHaveLength(1);
  });

  it('respostas de dois aparelhos chegam ao mesmo estado, em qualquer ordem', () => {
    const celular = { ...vazio(), respostas: [r('c1', 'q', true, 1), r('c2', 'w', false, 2)] };
    const pc = { ...vazio(), respostas: [r('p1', 'q', true, 3)], config: { dataProva: '2026-12-13', pesos: { Física: 2 }, updated_at: '2026-02-01' } };
    const ab = juntar(celular, pc), ba = juntar(pc, celular);
    expect(calcularEstados(ab.respostas)).toEqual(calcularEstados(ba.respostas));
    expect(calcularEstados(ab.respostas).get('q')!.status).toBe('dominada');
    expect(ab.config).toEqual(ba.config);
    expect(ab.config.pesos).toEqual({ Física: 2 });
  });

  it('lê o arquivo exportado e recusa arquivo estranho', () => {
    const b = gerarBackup({ ...vazio(), respostas: [r('1', 'q', true, 1)] });
    expect(lerBackup(JSON.stringify(b)).respostas).toHaveLength(1);
    expect(() => lerBackup('{"a":1}')).toThrow();
  });
});
