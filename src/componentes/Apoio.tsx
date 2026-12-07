import { useState } from 'react';
import { useStore } from '../estado/Store';
import { Md } from './Md';

export function AvisoIA() {
  return <p className="text-xs text-slate-500">🤖 Explicação gerada por IA — pode conter erros.</p>;
}

export function BotaoReportar({ questaoId, aoReportar }: { questaoId: string; aoReportar?: () => void }) {
  const { reportar, reportadas } = useStore();
  const [abrindo, setAbrindo] = useState(false);
  const [texto, setTexto] = useState('');
  if (reportadas.has(questaoId)) return <p className="text-xs text-amber-600">⚑ Reportada: fora da fila até você conferir.</p>;
  if (!abrindo) return <button className="botao-fantasma px-2 text-sm text-amber-700 dark:text-amber-400" onClick={() => setAbrindo(true)}>⚑ Reportar erro</button>;
  return (
    <div className="space-y-2 rounded-xl bg-amber-50 p-3 dark:bg-amber-950/30">
      <label className="rotulo" htmlFor={'rep-' + questaoId}>O que parece errado? (opcional)</label>
      <textarea id={'rep-' + questaoId} className="entrada" rows={2} value={texto} onChange={(e) => setTexto(e.target.value)} />
      <div className="flex gap-2">
        <button className="botao-primario" onClick={async () => { await reportar(questaoId, texto.trim()); setAbrindo(false); aoReportar?.(); }}>
          Reportar e tirar da fila
        </button>
        <button className="botao-fantasma" onClick={() => setAbrindo(false)}>Cancelar</button>
      </div>
    </div>
  );
}

export function ResumoTopico({ topico, aoContinuar }: { topico: string; aoContinuar?: () => void }) {
  const { banco } = useStore();
  const t = banco.topicos[topico];
  return (
    <div className="cartao border-l-4 border-amber-500">
      <p className="text-sm font-semibold text-amber-700 dark:text-amber-400">Revisão rápida do tópico — você errou 3 questões dele</p>
      <h2 className="mt-1 text-lg font-bold">{topico}</h2>
      {t ? (
        <ul className="mt-2 list-disc space-y-1 pl-5">
          {t.resumo.map((l, i) => <li key={i}><Md texto={l} inline /></li>)}
        </ul>
      ) : <p className="mt-2 text-sm text-slate-500">Sem resumo para este tópico.</p>}
      <div className="mt-3"><AvisoIA /></div>
      {aoContinuar && <button className="botao-primario mt-4 w-full" onClick={aoContinuar}>Continuar</button>}
    </div>
  );
}
