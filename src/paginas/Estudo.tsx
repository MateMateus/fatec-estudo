import { useCallback, useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { novoId } from '../lib/aleatorio';
import { montarBloco, revisoesVencidas, type ItemBloco } from '../lib/bloco';
import { diaLocal } from '../lib/datas';
import { desempenhoPor, errosPorTopico } from '../lib/estatisticas';
import { faltamParaRelatorio, relatorios } from '../lib/relatorio';
import { RelatorioCem } from '../componentes/RelatorioCem';
import type { Confianca, Letra } from '../lib/tipos';
import { useStore } from '../estado/Store';
import { usePersistente } from '../estado/persistente';
import { ResumoTopico } from '../componentes/Apoio';
import { Correcao, CORRECAO_INICIAL, type EstadoCorrecao } from '../componentes/Correcao';
import { QuestaoView } from '../componentes/Questao';

interface BlocoAtual {
  id: string;
  criadoEm: string;
  itens: ItemBloco[];
  indice: number;
  respostas: Record<string, { letra: Letra; confianca: Confianca; correta: boolean }>;
  fase: 'respondendo' | 'placar' | 'correcao' | 'fim';
  correcao: EstadoCorrecao;
}

const CONFIANCAS: { valor: Confianca; rotulo: string }[] = [
  { valor: 'certeza', rotulo: '💪 Tenho certeza' },
  { valor: 'duvida', rotulo: '🤔 Em dúvida' },
  { valor: 'chutei', rotulo: '🎲 Chutei' },
];

export function Estudo() {
  const s = useStore();
  const [bloco, setBloco, carregado] = usePersistente<BlocoAtual | null>('blocoAtual', null);
  const [vistos, setVistos] = usePersistente<Record<string, number>>('resumosVistos', {});
  const [escolha, setEscolha] = useState<Letra | null>(null);
  const [salvando, setSalvando] = useState(false);
  const hoje = diaLocal(new Date());

  const vencidas = useMemo(
    () => revisoesVencidas({ questoes: s.treino, estados: s.estados, hoje, blocosApos: s.blocosApos }).length,
    [s.treino, s.estados, hoje, s.blocosApos],
  );
  const novas = s.treino.filter((q) => !s.estados.has(q.id)).length;

  // Relatório a cada 100 questões: aparece fora do bloco (no fim dele ou na tela inicial), nunca no meio.
  const rels = useMemo(() => relatorios(s.respostas, s.banco.questoes), [s.respostas, s.banco.questoes]);
  const [relVistos, setRelVistos, relCarregado] = usePersistente<number>('relatoriosVistos', 0);
  const relPendente = relCarregado && rels.length > relVistos ? rels[rels.length - 1] : null;
  const relatorio = relPendente && <RelatorioCem rel={relPendente} aoFechar={() => setRelVistos(rels.length)} />;

  useEffect(() => { setEscolha(null); window.scrollTo({ top: 0 }); }, [bloco?.indice, bloco?.fase]);

  const iniciar = () => {
    const itens = montarBloco({
      questoes: s.treino, estados: s.estados, hoje, blocosApos: s.blocosApos,
      pesos: s.config.pesos, desempenho: desempenhoPor(s.respostas, s.banco.questoes, (q) => q.disciplina),
    });
    if (!itens.length) return;
    setBloco({ id: novoId(), criadoEm: new Date().toISOString(), itens, indice: 0, respostas: {}, fase: 'respondendo', correcao: CORRECAO_INICIAL });
  };

  const terminarCorrecao = useCallback(() => setBloco((b) => (b && b.fase === 'correcao' ? { ...b, fase: 'fim' } : b)), [setBloco]);

  if (!carregado) return null;

  if (!bloco) {
    if (relatorio) return relatorio;
    return (
      <div className="space-y-4">
        <div className="cartao">
          <h1 className="text-xl font-bold">Bloco de 10 questões</h1>
          <p className="mt-1 text-sm text-slate-500">Disciplinas misturadas. Marque a alternativa e a confiança; a correção vem no fim.</p>
          <div className="mt-4 grid grid-cols-3 gap-2 text-center">
            <Numero valor={vencidas} rotulo="revisões vencidas" />
            <Numero valor={novas} rotulo="questões novas" />
            <Numero valor={s.treino.length} rotulo="no banco de treino" />
          </div>
          <button className="botao-primario mt-4 w-full text-lg" disabled={!vencidas && !novas} onClick={iniciar}>
            Começar bloco
          </button>
          {!vencidas && !novas && (
            <p className="mt-3 text-sm text-slate-500">Nada para hoje: todas as questões já foram vistas e as revisões ainda não venceram. Volte depois! 🎉</p>
          )}
          <p className="mt-3 text-center text-xs text-slate-500">
            📋 Faltam {faltamParaRelatorio(s.respostas)} questões para o próximo relatório de erros
          </p>
        </div>
      </div>
    );
  }

  const atualizar = (parcial: Partial<BlocoAtual>) => setBloco({ ...bloco, ...parcial });

  if (bloco.fase === 'respondendo') {
    const item = bloco.itens[bloco.indice];
    const q = s.banco.questoes.get(item.questaoId);
    if (!q) { atualizar({ indice: bloco.indice + 1, fase: bloco.indice + 1 >= bloco.itens.length ? 'placar' : 'respondendo' }); return null; }

    const erros = errosPorTopico(s.respostas, s.banco.questoes, bloco.id)[q.topico] ?? 0;
    if (erros - (vistos[q.topico] ?? 0) >= 3) {
      return <ResumoTopico topico={q.topico} aoContinuar={() => setVistos({ ...vistos, [q.topico]: erros })} />;
    }

    const responder = async (confianca: Confianca) => {
      if (!escolha || salvando) return;
      setSalvando(true);
      const correta = escolha === q.resposta;
      await s.registrarRespostas([{
        id: novoId(), questao_id: q.id, alternativa: escolha, confianca, correta, tentativa: 1, tipo_erro: null,
        bloco_id: bloco.id, respondida_em: new Date().toISOString(),
      }]);
      const fim = bloco.indice + 1 >= bloco.itens.length;
      setSalvando(false);
      atualizar({ respostas: { ...bloco.respostas, [q.id]: { letra: escolha, confianca, correta } }, indice: fim ? bloco.indice : bloco.indice + 1, fase: fim ? 'placar' : 'respondendo' });
    };

    return (
      <div className="space-y-4 pb-40">
        <Progresso atual={bloco.indice + 1} total={bloco.itens.length} />
        <QuestaoView questao={q} ordem={item.ordem} selecionada={escolha} onEscolher={setEscolha}
          cabecalho={item.revisao ? '🔁 Revisão' : '✨ Nova'} />
        <div className="fixed inset-x-0 bottom-16 z-20 border-t border-slate-200 bg-white/95 p-3 backdrop-blur dark:border-slate-800 dark:bg-slate-950/95 md:bottom-0">
          <div className="mx-auto max-w-3xl">
            <p className="mb-2 text-center text-sm text-slate-500">{escolha ? 'Quanta confiança?' : 'Escolha uma alternativa'}</p>
            <div className="grid grid-cols-3 gap-2">
              {CONFIANCAS.map((c) => (
                <button key={c.valor} className="botao-primario px-2 text-sm" disabled={!escolha || salvando} onClick={() => responder(c.valor)}>{c.rotulo}</button>
              ))}
            </div>
          </div>
        </div>
      </div>
    );
  }

  const fila = bloco.itens.filter((it) => {
    const r = bloco.respostas[it.questaoId];
    return r && (!r.correta || r.confianca === 'chutei');
  });

  if (bloco.fase === 'placar') {
    const acertos = Object.values(bloco.respostas).filter((r) => r.correta).length;
    return (
      <div className="space-y-4">
        <div className="cartao text-center">
          <p className="text-sm text-slate-500">Placar do bloco</p>
          <p className="text-5xl font-bold">{acertos}<span className="text-2xl text-slate-400">/{bloco.itens.length}</span></p>
        </div>
        <div className="cartao divide-y divide-slate-100 dark:divide-slate-800">
          {bloco.itens.map((it, i) => {
            const q = s.banco.questoes.get(it.questaoId);
            const r = bloco.respostas[it.questaoId];
            return (
              <div key={it.questaoId} className="flex items-center justify-between py-2 text-sm">
                <span>{i + 1}. {q?.disciplina} <span className="text-slate-400">· {q?.topico}</span></span>
                <span>{r?.correta ? (r.confianca === 'chutei' ? '✅🎲' : '✅') : '❌'}</span>
              </div>
            );
          })}
        </div>
        {fila.length ? (
          <button className="botao-primario w-full" onClick={() => atualizar({ fase: 'correcao', correcao: CORRECAO_INICIAL })}>
            Corrigir {fila.length} {fila.length === 1 ? 'questão' : 'questões'} (erros e chutes)
          </button>
        ) : (
          <button className="botao-primario w-full" onClick={() => atualizar({ fase: 'fim' })}>Sem erros nem chutes — concluir</button>
        )}
      </div>
    );
  }

  if (bloco.fase === 'correcao') {
    return (
      <Correcao
        itens={fila.map((it) => ({ questaoId: it.questaoId, ordem: it.ordem, marcada: bloco.respostas[it.questaoId].letra }))}
        blocoId={bloco.id}
        estado={bloco.correcao}
        setEstado={(c) => atualizar({ correcao: c })}
        aoTerminar={terminarCorrecao}
      />
    );
  }

  if (relatorio) return relatorio;

  return (
    <div className="cartao space-y-3 text-center">
      <p className="text-3xl">🎯</p>
      <p className="text-lg font-semibold">Bloco concluído!</p>
      <p className="text-sm text-slate-500">Os erros e chutes já estão agendados para voltar.</p>
      <div className="flex flex-col gap-2 sm:flex-row sm:justify-center">
        <button className="botao-primario" onClick={() => { setBloco(null); }}>Próximo bloco</button>
        <Link className="botao-secundario" to="/painel" onClick={() => setBloco(null)}>Ver painel</Link>
      </div>
    </div>
  );
}

export function Numero({ valor, rotulo }: { valor: number | string; rotulo: string }) {
  return (
    <div className="rounded-xl bg-slate-100 p-2 dark:bg-slate-800">
      <div className="text-2xl font-bold">{valor}</div>
      <div className="text-xs text-slate-500">{rotulo}</div>
    </div>
  );
}

export function Progresso({ atual, total }: { atual: number; total: number }) {
  return (
    <div>
      <div className="mb-1 flex justify-between text-xs text-slate-500"><span>Questão {atual} de {total}</span></div>
      <div className="h-2 rounded-full bg-slate-200 dark:bg-slate-800">
        <div className="h-2 rounded-full bg-blue-600 transition-all" style={{ width: `${(atual / total) * 100}%` }} />
      </div>
    </div>
  );
}
