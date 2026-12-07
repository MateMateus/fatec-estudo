import { useCallback, useEffect, useState } from 'react';
import { novoId } from '../lib/aleatorio';
import { formatarDia, formatarDuracao } from '../lib/datas';
import { LETRAS, type Confianca, type Letra, type Resposta } from '../lib/tipos';
import { useStore } from '../estado/Store';
import { usePersistente } from '../estado/persistente';
import { Correcao, CORRECAO_INICIAL, type EstadoCorrecao } from '../componentes/Correcao';
import { QuestaoView } from '../componentes/Questao';

interface SimuladoAtual {
  id: string; // "sim-…"
  edicao: string;
  inicio: string;
  fimEm: string | null;
  indice: number;
  respostas: Record<string, { letra: Letra; confianca: Confianca | null }>;
  fase: 'prova' | 'resultado' | 'correcao' | 'fim';
  correcao: EstadoCorrecao;
}

function Cronometro({ desde, ate }: { desde: string; ate: string | null }) {
  const [agora, setAgora] = useState(Date.now());
  useEffect(() => {
    if (ate) return;
    const t = setInterval(() => setAgora(Date.now()), 1000);
    return () => clearInterval(t);
  }, [ate]);
  const seg = Math.max(0, Math.floor(((ate ? Date.parse(ate) : agora) - Date.parse(desde)) / 1000));
  return <span className="tabular-nums">⏱ {formatarDuracao(seg)}</span>;
}

export function Simulado() {
  const s = useStore();
  const [sim, setSim, carregado] = usePersistente<SimuladoAtual | null>('simuladoAtual', null);
  const reservadas = s.banco.edicoes.filter((e) => e.simulado);
  const terminar = useCallback(() => setSim((x) => (x && x.fase === 'correcao' ? { ...x, fase: 'fim' } : x)), [setSim]);
  useEffect(() => { window.scrollTo({ top: 0 }); }, [sim?.indice, sim?.fase]);

  if (!carregado) return null;

  if (!sim) {
    return (
      <div className="space-y-4">
        <div className="cartao">
          <h1 className="text-xl font-bold">Simulado</h1>
          <p className="mt-1 text-sm text-slate-500">Prova inteira reservada, com cronômetro e sem correção até o fim. Depois, a correção segue as dicas e os erros entram no agendamento.</p>
        </div>
        {reservadas.length === 0 && (
          <div className="cartao text-sm text-slate-600 dark:text-slate-300">
            Nenhuma prova reservada para simulado está no banco ainda. As provas de 1º e 2º sem 2026 são as reservadas,
            mas ainda faltam os gabaritos delas. Quando forem processadas, aparecem aqui.
          </div>
        )}
        {reservadas.map((e) => {
          const prova = s.banco.provas.find((p) => p.edicao === e.edicao);
          const feito = s.respostas.some((r) => r.tentativa === 1 && r.bloco_id.startsWith('sim-') && prova?.questoes.some((q) => q.id === r.questao_id));
          return (
            <div key={e.edicao} className="cartao flex items-center justify-between gap-3">
              <div>
                <p className="font-semibold">{e.rotulo}</p>
                <p className="text-sm text-slate-500">Exame de {formatarDia(e.exame)} · {e.totalQuestoes} questões{feito ? ' · já feito' : ''}</p>
              </div>
              <button className="botao-primario" disabled={!prova}
                onClick={() => setSim({ id: 'sim-' + novoId(), edicao: e.edicao, inicio: new Date().toISOString(), fimEm: null, indice: 0, respostas: {}, fase: 'prova', correcao: CORRECAO_INICIAL })}>
                Começar
              </button>
            </div>
          );
        })}
      </div>
    );
  }

  const prova = s.banco.provas.find((p) => p.edicao === sim.edicao);
  if (!prova) return <div className="cartao">Prova não encontrada. <button className="botao-secundario" onClick={() => setSim(null)}>Voltar</button></div>;
  const questoes = prova.questoes.filter((q) => !q.anulada && q.resposta);
  const atualizar = (p: Partial<SimuladoAtual>) => setSim({ ...sim, ...p });

  if (sim.fase === 'prova') {
    const q = questoes[sim.indice];
    const r = sim.respostas[q.id];
    const respondidas = Object.keys(sim.respostas).length;
    const finalizar = async () => {
      if (!confirm(`Entregar o simulado? ${questoes.length - respondidas} em branco.`)) return;
      const agora = new Date().toISOString();
      const rs: Resposta[] = questoes.map((x) => {
        const a = sim.respostas[x.id];
        return {
          id: novoId(), questao_id: x.id, alternativa: a?.letra ?? null, confianca: a?.confianca ?? null,
          correta: a?.letra === x.resposta, tentativa: 1, tipo_erro: null, bloco_id: sim.id, respondida_em: agora,
        };
      });
      await s.registrarRespostas(rs);
      atualizar({ fase: 'resultado', fimEm: agora });
    };
    return (
      <div className="space-y-4 pb-24">
        <div className="sticky top-14 z-10 flex items-center justify-between rounded-xl bg-slate-900 px-3 py-2 text-sm text-white">
          <span>{prova.rotulo} · {sim.indice + 1}/{questoes.length}</span>
          <Cronometro desde={sim.inicio} ate={null} />
        </div>
        <QuestaoView questao={q} ordem={[...LETRAS]} selecionada={r?.letra ?? null}
          onEscolher={(l) => atualizar({ respostas: { ...sim.respostas, [q.id]: { letra: l, confianca: r?.confianca ?? null } } })} />
        {r && (
          <div className="flex flex-wrap items-center gap-2 text-sm">
            <span className="text-slate-500">Confiança (opcional):</span>
            {(['certeza', 'duvida', 'chutei'] as Confianca[]).map((c) => (
              <button key={c} className={`botao px-3 text-sm ${r.confianca === c ? 'bg-blue-700 text-white' : 'bg-slate-200 dark:bg-slate-800'}`}
                onClick={() => atualizar({ respostas: { ...sim.respostas, [q.id]: { ...r, confianca: c } } })}>
                {c === 'certeza' ? 'Certeza' : c === 'duvida' ? 'Dúvida' : 'Chute'}
              </button>
            ))}
          </div>
        )}
        <div className="flex gap-2">
          <button className="botao-secundario flex-1" disabled={sim.indice === 0} onClick={() => atualizar({ indice: sim.indice - 1 })}>← Anterior</button>
          <button className="botao-secundario flex-1" disabled={sim.indice === questoes.length - 1} onClick={() => atualizar({ indice: sim.indice + 1 })}>Próxima →</button>
        </div>
        <details className="cartao">
          <summary className="cursor-pointer text-sm font-medium">Ir para questão ({respondidas}/{questoes.length} respondidas)</summary>
          <div className="mt-3 grid grid-cols-8 gap-1 sm:grid-cols-12">
            {questoes.map((x, i) => (
              <button key={x.id} onClick={() => atualizar({ indice: i })}
                className={`rounded-lg py-1 text-sm ${i === sim.indice ? 'ring-2 ring-blue-600' : ''} ${sim.respostas[x.id] ? 'bg-blue-100 dark:bg-blue-900' : 'bg-slate-100 dark:bg-slate-800'}`}>
                {x.numero}
              </button>
            ))}
          </div>
        </details>
        <button className="botao-primario w-full" onClick={finalizar}>Entregar simulado</button>
        <button className="botao-fantasma w-full text-sm" onClick={() => { if (confirm('Abandonar o simulado? Nada será registrado.')) setSim(null); }}>Abandonar</button>
      </div>
    );
  }

  const fila = questoes.filter((q) => {
    const r = sim.respostas[q.id];
    return !r || r.letra !== q.resposta || r.confianca === 'chutei';
  });

  if (sim.fase === 'resultado') {
    const acertos = questoes.filter((q) => sim.respostas[q.id]?.letra === q.resposta).length;
    return (
      <div className="space-y-4">
        <div className="cartao text-center">
          <p className="text-sm text-slate-500">{prova.rotulo} — resultado</p>
          <p className="text-5xl font-bold">{acertos}<span className="text-2xl text-slate-400">/{questoes.length}</span></p>
          <p className="mt-2 text-sm text-slate-500">Tempo: <Cronometro desde={sim.inicio} ate={sim.fimEm} /></p>
        </div>
        <button className="botao-primario w-full" disabled={!fila.length} onClick={() => atualizar({ fase: 'correcao', correcao: CORRECAO_INICIAL })}>
          Corrigir {fila.length} (erros, brancos e chutes)
        </button>
        <button className="botao-secundario w-full" onClick={() => setSim(null)}>Sair (os erros já estão agendados)</button>
      </div>
    );
  }

  if (sim.fase === 'correcao') {
    return (
      <Correcao itens={fila.map((q) => ({ questaoId: q.id, ordem: [...LETRAS], marcada: sim.respostas[q.id]?.letra ?? null }))}
        blocoId={sim.id} estado={sim.correcao} setEstado={(c) => atualizar({ correcao: c })} aoTerminar={terminar} />
    );
  }

  return (
    <div className="cartao space-y-3 text-center">
      <p className="text-lg font-semibold">Correção do simulado concluída</p>
      <button className="botao-primario" onClick={() => setSim(null)}>Voltar</button>
    </div>
  );
}
