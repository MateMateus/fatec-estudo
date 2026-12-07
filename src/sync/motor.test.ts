import { describe, expect, it } from 'vitest';
import { calcularEstados } from '../lib/agenda';
import type { Confianca, Resposta } from '../lib/tipos';
import { AparelhoMemoria, ServidorMemoria } from './memoria';
import { sincronizar } from './motor';

let n = 0;
function resp(q: string, correta: boolean, dia: number, hora: number, conf: Confianca = 'certeza'): Resposta {
  n++;
  return {
    id: `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`, questao_id: q, alternativa: correta ? 'A' : 'B', confianca: conf,
    correta, tentativa: 1, tipo_erro: null, bloco_id: 'b' + n, respondida_em: new Date(2026, 10, dia, hora).toISOString(),
  };
}

describe('sincronização entre dois aparelhos', () => {
  it('celular e PC respondendo offline chegam ao mesmo estado depois de sincronizar', async () => {
    const servidor = new ServidorMemoria();
    const celular = new AparelhoMemoria();
    const pc = new AparelhoMemoria();

    // Ambos começam sincronizados (vazios).
    await sincronizar(celular, servidor);
    await sincronizar(pc, servidor);

    // Offline: cada um responde coisas diferentes, inclusive a MESMA questão em dias diferentes.
    servidor.online = false;
    celular.responder(resp('q1', true, 1, 9));          // q1 certa com certeza no dia 1 (celular)
    celular.responder(resp('q2', false, 1, 10));        // q2 errada
    celular.configurar({ dataProva: '2026-12-13', pesos: { Matemática: 2 }, updated_at: '2026-11-01T10:00:00.000Z' });
    pc.responder(resp('q1', true, 3, 20));              // q1 certa com certeza no dia 3 (PC) → junto, dominada
    pc.responder(resp('q3', true, 2, 8, 'chutei'));
    pc.configurar({ dataProva: '2026-12-13', pesos: { Matemática: 2, Física: 2 }, updated_at: '2026-11-02T10:00:00.000Z' });
    pc.redigir({ id: 'r1', edicao: '2024-2', tema: 'T', data: '2026-11-02', nota: 8, duracaoSeg: null, observacao: '', updated_at: '2026-11-02T00:00:00.000Z' });

    // Sem internet a sincronização falha e a fila continua lá.
    await expect(sincronizar(celular, servidor)).rejects.toThrow();
    expect(celular.filaItens).toHaveLength(3);

    // Volta a internet: celular, PC e celular de novo.
    servidor.online = true;
    await sincronizar(celular, servidor);
    await sincronizar(pc, servidor);
    await sincronizar(celular, servidor);

    expect(celular.filaItens).toHaveLength(0);
    expect(pc.filaItens).toHaveLength(0);
    const ec = calcularEstados(celular.d.respostas), ep = calcularEstados(pc.d.respostas);
    expect(ec).toEqual(ep);
    expect(ec.get('q1')!.status).toBe('dominada');
    expect(ec.get('q2')!.status).toBe('revisao');
    expect(celular.d.respostas).toHaveLength(4);
    expect(celular.d.config).toEqual(pc.d.config);
    expect(celular.d.config.pesos).toEqual({ Matemática: 2, Física: 2 }); // a mais recente venceu
    expect(celular.d.redacoes).toEqual(pc.d.redacoes);
  });

  it('sincronizar de novo não duplica nada', async () => {
    const servidor = new ServidorMemoria();
    const a = new AparelhoMemoria();
    a.responder(resp('q1', true, 1, 9));
    for (let i = 0; i < 3; i++) await sincronizar(a, servidor);
    expect(servidor.respostas.size).toBe(1);
    expect(a.d.respostas).toHaveLength(1);
  });

  it('a primeira sincronização sobe o progresso feito em modo local (sem fila)', async () => {
    const servidor = new ServidorMemoria();
    const a = new AparelhoMemoria();
    a.d.respostas.push(resp('q9', false, 1, 9)); // gravado antes de existir conta: não está na fila
    await sincronizar(a, servidor);
    const b = new AparelhoMemoria();
    await sincronizar(b, servidor);
    expect(b.d.respostas.map((r) => r.questao_id)).toEqual(['q9']);
  });

  it('configuração nunca salva de um aparelho novo não apaga a do outro', async () => {
    const servidor = new ServidorMemoria();
    const a = new AparelhoMemoria();
    a.configurar({ dataProva: '2026-12-13', pesos: { Química: 2 }, updated_at: '2026-11-05T00:00:00.000Z' });
    await sincronizar(a, servidor);
    const novo = new AparelhoMemoria();
    await sincronizar(novo, servidor);
    expect(novo.d.config.pesos).toEqual({ Química: 2 });
  });

  it('edição mais antiga de redação não vence a mais nova', async () => {
    const servidor = new ServidorMemoria();
    const a = new AparelhoMemoria(), b = new AparelhoMemoria();
    const base = { id: 'r1', edicao: null, tema: 'T', data: '2026-11-01', nota: 5, duracaoSeg: null, observacao: '' };
    a.redigir({ ...base, nota: 9, updated_at: '2026-11-03T00:00:00.000Z' });
    b.redigir({ ...base, nota: 6, updated_at: '2026-11-02T00:00:00.000Z' });
    await sincronizar(a, servidor);
    await sincronizar(b, servidor);
    await sincronizar(a, servidor);
    expect(a.d.redacoes[0].nota).toBe(9);
    expect(b.d.redacoes[0].nota).toBe(9);
  });
});
