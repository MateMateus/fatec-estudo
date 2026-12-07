import { describe, expect, it } from 'vitest';
import { calcularEstados, contadorBlocos, estaVencida } from './agenda';
import { diaLocal } from './datas';
import type { Confianca, Resposta } from './tipos';

let seq = 0;
/** Instante local: dia (1 = 01/11/2026) e minuto do dia. */
function em(dia: number, minuto = 600) {
  return new Date(2026, 10, dia, 0, minuto).toISOString();
}
function resp(q: string, correta: boolean, confianca: Confianca, quando: string, bloco = 'b' + seq): Resposta {
  seq++;
  return { id: 'r' + seq, questao_id: q, alternativa: 'A', confianca, correta, tentativa: 1, tipo_erro: null, bloco_id: bloco, respondida_em: quando };
}
const hoje = (d: number) => diaLocal(new Date(2026, 10, d));

describe('agendamento', () => {
  it('questão sem resposta é nova', () => {
    expect(calcularEstados([]).get('q1')).toBeUndefined();
  });

  it('erro volta no mesmo dia só depois de 1 bloco de intervalo, depois 2 e 5 dias', () => {
    const rs: Resposta[] = [resp('q1', false, 'certeza', em(1, 600), 'b1')];
    let e = calcularEstados(rs).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.etapa).toBe(0);

    // Montando o bloco seguinte (b2 ainda não começou): não vence.
    expect(estaVencida(e, hoje(1), contadorBlocos(rs))).toBe(false);
    // b2 começou depois do erro → no bloco b3 a questão já pode voltar.
    rs.push(resp('outra', true, 'certeza', em(1, 620), 'b2'));
    expect(estaVencida(e, hoje(1), contadorBlocos(rs))).toBe(true);

    // Acertou na revisão do mesmo dia → 2 dias.
    rs.push(resp('q1', true, 'certeza', em(1, 640), 'b3'));
    e = calcularEstados(rs).get('q1')!;
    expect(e.etapa).toBe(1);
    expect(e.venceDia).toBe(hoje(3));
    expect(estaVencida(e, hoje(2), contadorBlocos(rs))).toBe(false);
    expect(estaVencida(e, hoje(3), contadorBlocos(rs))).toBe(true);

    // Acertou em dúvida no dia 3 → 5 dias (dúvida não conta para dominar).
    rs.push(resp('q1', true, 'duvida', em(3), 'b4'));
    e = calcularEstados(rs).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.etapa).toBe(2);
    expect(e.venceDia).toBe(hoje(8));

    // Acerto com certeza no dia 8 (dia diferente do dia 1) → dominada.
    rs.push(resp('q1', true, 'certeza', em(8), 'b5'));
    e = calcularEstados(rs).get('q1')!;
    expect(e.status).toBe('dominada');
    expect(e.venceDia).toBeNull();
  });

  it('erro de dia anterior não espera bloco: já está vencida no dia seguinte', () => {
    const rs = [resp('q1', false, 'duvida', em(1), 'b1')];
    const e = calcularEstados(rs).get('q1')!;
    expect(estaVencida(e, hoje(2), contadorBlocos(rs))).toBe(true);
  });

  it('acerto chutado entra no ciclo como erro', () => {
    const e = calcularEstados([resp('q1', true, 'chutei', em(1))]).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.etapa).toBe(0);
  });

  it('questão nova acertada vai direto para 2 dias', () => {
    const e = calcularEstados([resp('q1', true, 'certeza', em(1))]).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.etapa).toBe(1);
    expect(e.venceDia).toBe(hoje(3));
  });

  it('dois acertos com certeza no MESMO dia não dominam', () => {
    const e = calcularEstados([resp('q1', true, 'certeza', em(1, 500)), resp('q1', true, 'certeza', em(1, 900))]).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.diasCerteza).toHaveLength(1);
  });

  it('erro reinicia o ciclo e zera os acertos com certeza', () => {
    const e = calcularEstados([
      resp('q1', true, 'certeza', em(1)),
      resp('q1', false, 'certeza', em(3)),
      resp('q1', true, 'certeza', em(4)),
    ]).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.diasCerteza).toEqual([hoje(4)]);
    expect(e.etapa).toBe(1);
  });

  it('errar de novo uma questão dominada recomeça o ciclo', () => {
    const e = calcularEstados([
      resp('q1', true, 'certeza', em(1)),
      resp('q1', true, 'certeza', em(3)),
      resp('q1', false, 'chutei', em(10)),
    ]).get('q1')!;
    expect(e.status).toBe('revisao');
    expect(e.etapa).toBe(0);
  });

  it('tentativas da correção e classificação não mexem no agendamento', () => {
    const base = resp('q1', false, 'certeza', em(1), 'b1');
    const extra: Resposta[] = [
      { ...base, id: 'x1', tentativa: 2, correta: true },
      { ...base, id: 'x2', tentativa: 0, correta: null, alternativa: null, tipo_erro: 'conta' },
    ];
    expect(calcularEstados([base, ...extra]).get('q1')).toEqual(calcularEstados([base]).get('q1'));
  });

  it('a ordem de chegada das respostas não muda o resultado', () => {
    const rs = [resp('q1', true, 'certeza', em(1)), resp('q1', false, 'certeza', em(2)), resp('q1', true, 'certeza', em(3))];
    expect(calcularEstados([...rs].reverse())).toEqual(calcularEstados(rs));
  });

  it('respostas de simulado não contam como bloco de intervalo', () => {
    const rs = [resp('q1', false, 'certeza', em(1, 600), 'b1'), resp('q2', true, 'certeza', em(1, 620), 'sim-1')];
    const e = calcularEstados(rs).get('q1')!;
    expect(estaVencida(e, hoje(1), contadorBlocos(rs))).toBe(false);
  });
});
