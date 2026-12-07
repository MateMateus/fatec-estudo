import { useMemo } from 'react';
import { revisoesVencidas } from '../lib/bloco';
import { diaLocal, diasEntre, formatarDia } from '../lib/datas';
import { contarStatus, contarTiposErro, desempenhoPor, estimativaNota, mediaQuestoesPorProva } from '../lib/estatisticas';
import { faltamParaRelatorio, relatorios } from '../lib/relatorio';
import { useStore } from '../estado/Store';
import { RelatorioCem } from '../componentes/RelatorioCem';
import { Numero } from './Estudo';

const ROTULO_ERRO = { conteudo: 'Conteúdo', interpretacao: 'Interpretação', conta: 'Conta', distracao: 'Distração' } as const;

function Barra({ rotulo, acertos, total, extra }: { rotulo: string; acertos: number; total: number; extra?: string }) {
  const p = total ? acertos / total : 0;
  const cor = p >= 0.7 ? 'bg-emerald-500' : p >= 0.5 ? 'bg-amber-500' : 'bg-rose-500';
  return (
    <div>
      <div className="flex justify-between gap-2 text-sm">
        <span className="truncate">{rotulo}{extra && <span className="text-slate-400"> · {extra}</span>}</span>
        <span className="shrink-0 tabular-nums">{Math.round(p * 100)}% <span className="text-slate-400">({acertos}/{total})</span></span>
      </div>
      <div className="mt-1 h-2 rounded-full bg-slate-200 dark:bg-slate-800"><div className={`h-2 rounded-full ${cor}`} style={{ width: `${p * 100}%` }} /></div>
    </div>
  );
}

export function Painel() {
  const s = useStore();
  const hoje = diaLocal(new Date());
  const faltam = diasEntre(hoje, s.config.dataProva);

  const v = useMemo(() => {
    const porDisc = desempenhoPor(s.respostas, s.banco.questoes, (q) => q.disciplina);
    const porTopico = desempenhoPor(s.respostas, s.banco.questoes, (q) => q.topico);
    const provasTreino = s.banco.provas.filter((p) => !p.simulado);
    return {
      porDisc, porTopico,
      status: contarStatus(s.treino, s.estados),
      vencidas: revisoesVencidas({ questoes: s.treino, estados: s.estados, hoje, blocosApos: s.blocosApos }).length,
      erros: contarTiposErro(s.respostas),
      estimativa: estimativaNota(porDisc, s.config.pesos, mediaQuestoesPorProva(provasTreino)),
      respondidas: s.respostas.filter((r) => r.tentativa === 1).length,
      rels: relatorios(s.respostas, s.banco.questoes),
    };
  }, [s, hoje]);

  const totalErros = Object.values(v.erros).reduce((a, b) => a + b, 0);
  const disciplinas = Object.entries(v.porDisc).sort((a, b) => a[0].localeCompare(b[0]));
  const topicos = Object.entries(v.porTopico).sort((a, b) => a[1].acertos / a[1].total - b[1].acertos / b[1].total);

  return (
    <div className="space-y-4">
      <div className="cartao flex items-center justify-between">
        <div>
          <p className="text-sm text-slate-500">Prova em {formatarDia(s.config.dataProva)}</p>
          <p className="text-3xl font-bold">{faltam >= 0 ? `${faltam} ${faltam === 1 ? 'dia' : 'dias'}` : 'Já passou'}</p>
        </div>
        <div className="text-right">
          <p className="text-sm text-slate-500">Nota objetiva estimada</p>
          <p className="text-3xl font-bold">{v.estimativa ? `${v.estimativa.percentual.toFixed(0)}%` : '—'}</p>
        </div>
      </div>
      {v.estimativa && (
        <p className="-mt-2 px-1 text-xs text-slate-500">
          Estimativa: acerto atual de cada disciplina, ponderado pelos pesos da Configuração e pelo nº médio de questões dela por prova.
          Baseada em {Math.round(v.estimativa.cobertura * 100)}% das questões de uma prova (disciplinas já respondidas).
        </p>
      )}

      <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
        <Numero valor={v.status.nova} rotulo="novas" />
        <Numero valor={v.status.revisao} rotulo="em revisão" />
        <Numero valor={v.status.dominada} rotulo="dominadas" />
        <Numero valor={v.vencidas} rotulo="revisões vencidas" />
      </div>

      <div className="cartao space-y-3">
        <h2 className="font-semibold">Acerto por disciplina</h2>
        {disciplinas.length ? disciplinas.map(([d, x]) => <Barra key={d} rotulo={d} {...x} />)
          : <p className="text-sm text-slate-500">Responda um bloco para ver seu desempenho.</p>}
      </div>

      <div className="cartao space-y-3">
        <h2 className="font-semibold">Tipos de erro</h2>
        {totalErros ? (
          <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
            {Object.entries(v.erros).map(([k, n]) => <Numero key={k} valor={n} rotulo={ROTULO_ERRO[k as keyof typeof ROTULO_ERRO]} />)}
          </div>
        ) : <p className="text-sm text-slate-500">Ainda sem erros classificados.</p>}
      </div>

      <details className="cartao">
        <summary className="cursor-pointer font-semibold">Acerto por tópico (piores primeiro)</summary>
        <div className="mt-3 space-y-3">
          {topicos.length ? topicos.map(([t, x]) => <Barra key={t} rotulo={t} extra={s.banco.topicos[t]?.disciplina} {...x} />)
            : <p className="text-sm text-slate-500">Sem respostas ainda.</p>}
        </div>
      </details>

      <div className="space-y-2">
        <h2 className="px-1 font-semibold">📋 Relatórios a cada 100 questões</h2>
        {v.rels.length === 0 && (
          <p className="cartao text-sm text-slate-500">O primeiro relatório sai quando você completar 100 questões (faltam {faltamParaRelatorio(s.respostas)}).</p>
        )}
        {[...v.rels].reverse().map((r) => (
          <details key={r.numero} className="cartao">
            <summary className="cursor-pointer text-sm">
              <strong>Questões {(r.numero - 1) * 100 + 1}–{r.numero * 100}</strong>: {r.erros} erros
              {r.ruins.length ? <span className="text-rose-600 dark:text-rose-400"> · pior em {r.ruins.slice(0, 3).map((d) => d.nome).join(', ')}{r.ruins.length > 3 ? ` e mais ${r.ruins.length - 3}` : ''}</span> : ''}
            </summary>
            <div className="mt-3"><RelatorioCem rel={r} /></div>
          </details>
        ))}
      </div>

      <p className="text-center text-xs text-slate-400">{v.respondidas} respostas registradas · {s.treino.length} questões no treino</p>
    </div>
  );
}
