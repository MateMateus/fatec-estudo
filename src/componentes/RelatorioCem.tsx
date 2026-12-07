import { diaLocal, formatarDia } from '../lib/datas';
import { LIMITE_RUIM, TAMANHO_RELATORIO, type Relatorio } from '../lib/relatorio';

const pct = (x: number) => `${Math.round(x * 100)}%`;

export function RelatorioCem({ rel, aoFechar }: { rel: Relatorio; aoFechar?: () => void }) {
  const de = (rel.numero - 1) * TAMANHO_RELATORIO + 1;
  const ate = rel.numero * TAMANHO_RELATORIO;
  const piores = rel.ruins.length ? rel.ruins : rel.porDisciplina.slice(0, 2);
  return (
    <div className="cartao space-y-4 border-l-4 border-blue-600">
      <div>
        <p className="text-sm font-semibold text-blue-700 dark:text-blue-400">📋 Relatório das questões {de} a {ate}</p>
        <p className="text-xs text-slate-500">
          {formatarDia(diaLocal(rel.inicio))} a {formatarDia(diaLocal(rel.fim))}
        </p>
      </div>

      <div className="grid grid-cols-3 gap-2 text-center">
        <div className="rounded-xl bg-rose-50 p-2 dark:bg-rose-950/40">
          <div className="text-3xl font-bold text-rose-700 dark:text-rose-300">{rel.erros}</div>
          <div className="text-xs text-slate-500">erros</div>
        </div>
        <div className="rounded-xl bg-emerald-50 p-2 dark:bg-emerald-950/40">
          <div className="text-3xl font-bold text-emerald-700 dark:text-emerald-300">{rel.acertos}</div>
          <div className="text-xs text-slate-500">acertos</div>
        </div>
        <div className="rounded-xl bg-slate-100 p-2 dark:bg-slate-800">
          <div className="text-3xl font-bold">{pct(rel.acertos / rel.total)}</div>
          <div className="text-xs text-slate-500">
            {rel.variacao === null ? 'aproveitamento' : rel.variacao >= 0 ? `▲ ${rel.variacao} pts` : `▼ ${-rel.variacao} pts`}
          </div>
        </div>
      </div>

      <div>
        <p className="font-semibold">
          {rel.ruins.length ? '⚠️ Onde você está ruim' : '✅ Nenhuma disciplina abaixo de 60% — as mais fracas foram:'}
        </p>
        <ul className="mt-2 space-y-1">
          {piores.map((d) => (
            <li key={d.nome} className="flex justify-between gap-2 text-sm">
              <span>{d.nome}</span>
              <span className={d.taxa < LIMITE_RUIM ? 'font-semibold text-rose-600 dark:text-rose-400' : ''}>
                {pct(d.taxa)} <span className="text-slate-400">({d.total - d.acertos} erros em {d.total})</span>
              </span>
            </li>
          ))}
        </ul>
      </div>

      {rel.piorTopicos.length > 0 && (
        <div>
          <p className="font-semibold">Tópicos com mais erros</p>
          <ul className="mt-1 list-disc pl-5 text-sm">
            {rel.piorTopicos.map((t) => (
              <li key={t.nome}>{t.nome} — {t.total - t.acertos} {t.total - t.acertos === 1 ? 'erro' : 'erros'} em {t.total}</li>
            ))}
          </ul>
        </div>
      )}

      <details>
        <summary className="cursor-pointer text-sm text-slate-500">Todas as disciplinas</summary>
        <ul className="mt-2 space-y-1">
          {rel.porDisciplina.map((d) => (
            <li key={d.nome} className="flex justify-between text-sm"><span>{d.nome}</span><span>{pct(d.taxa)} ({d.acertos}/{d.total})</span></li>
          ))}
        </ul>
      </details>

      {aoFechar && <button className="botao-primario w-full" onClick={aoFechar}>Entendi, continuar</button>}
    </div>
  );
}
