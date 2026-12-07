import { useState } from 'react';
import { urlPublica } from '../lib/dados';
import { LETRAS, type Letra, type Questao } from '../lib/tipos';
import { useStore } from '../estado/Store';
import { Md } from './Md';

export type Marca = 'certa' | 'errada' | 'eliminada' | null;

interface Props {
  questao: Questao;
  ordem: Letra[];
  selecionada?: Letra | null;
  onEscolher?: (letraOriginal: Letra) => void;
  marca?: (letraOriginal: Letra) => Marca;
  /** Mostra a letra da prova original ao lado (quando as alternativas foram embaralhadas). */
  mostrarOriginal?: boolean;
  cabecalho?: string;
}

export function VerOriginal({ imagens }: { imagens: string[] }) {
  const [aberto, setAberto] = useState(false);
  if (!imagens.length) return null;
  return (
    <>
      <button className="botao-fantasma px-2 text-sm" onClick={() => setAberto(true)}>🖼️ Ver original</button>
      {aberto && (
        <div className="fixed inset-0 z-50 flex flex-col bg-black/80 p-2" onClick={() => setAberto(false)}>
          <div className="flex justify-end">
            <button className="botao bg-white/90 text-slate-900">Fechar ✕</button>
          </div>
          <div className="mt-2 flex-1 overflow-auto">
            {imagens.map((s) => (
              <img key={s} src={urlPublica(s)} alt="Questão original da prova" className="mx-auto mb-3 max-w-full rounded bg-white" />
            ))}
          </div>
        </div>
      )}
    </>
  );
}

export function QuestaoView({ questao: q, ordem, selecionada, onEscolher, marca, mostrarOriginal, cabecalho }: Props) {
  const { banco } = useStore();
  const apoio = q.apoioId ? banco.apoios.get(q.apoioId) : undefined;
  const rotulo = banco.edicoes.find((e) => e.edicao === q.edicao)?.rotulo ?? q.edicao;
  const figuraNoTexto = q.figura && q.enunciado.includes(q.figura);
  const embaralhada = ordem.some((l, i) => l !== LETRAS[i]);

  return (
    <div className="space-y-3">
      <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500">
        <span>
          {cabecalho ? <strong className="mr-2 text-slate-700 dark:text-slate-200">{cabecalho}</strong> : null}
          {q.disciplina} · {rotulo}, questão {q.numero}
        </span>
        <VerOriginal imagens={q.imagemOriginal} />
      </div>

      {apoio && (
        <details open className="cartao bg-slate-50 dark:bg-slate-900/60">
          <summary className="cursor-pointer text-sm font-medium text-slate-500">
            Texto de apoio (questões {apoio.questoes.join(', ')})
          </summary>
          {apoio.figura && !apoio.texto.includes(apoio.figura) && (
            <img src={urlPublica(apoio.figura)} alt="Figura do texto de apoio" className="my-3 max-w-full rounded-lg bg-white" loading="lazy" />
          )}
          <Md texto={apoio.texto} />
        </details>
      )}

      <div className="cartao">
        <Md texto={q.enunciado} />
        {q.figura && !figuraNoTexto && (
          <img src={urlPublica(q.figura)} alt="Figura da questão" className="my-3 max-h-[70vh] max-w-full rounded-lg bg-white" loading="lazy" />
        )}
      </div>

      <div className="space-y-2">
        {ordem.map((orig, i) => {
          const m = marca?.(orig) ?? null;
          const sel = selecionada === orig;
          const cor =
            m === 'certa' ? 'ring-2 ring-emerald-500 bg-emerald-50 dark:bg-emerald-950/40'
            : m === 'errada' ? 'ring-2 ring-rose-500 bg-rose-50 dark:bg-rose-950/40'
            : m === 'eliminada' ? 'opacity-50 line-through'
            : sel ? 'ring-2 ring-blue-600 bg-blue-50 dark:bg-blue-950/40'
            : 'ring-1 ring-slate-200 dark:ring-slate-800';
          return (
            <button
              key={orig}
              disabled={!onEscolher || m === 'eliminada'}
              onClick={() => onEscolher?.(orig)}
              className={`flex w-full items-start gap-3 rounded-2xl bg-white p-3 text-left transition dark:bg-slate-900 ${cor} ${onEscolher ? 'hover:ring-blue-400' : ''}`}
            >
              <span className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-slate-200 text-sm font-bold dark:bg-slate-700">
                {LETRAS[i]}
              </span>
              <span className="min-w-0 flex-1">
                <Md texto={q.alternativas[orig]} inline />
                {mostrarOriginal && embaralhada && <span className="ml-2 text-xs text-slate-400">(na prova: {orig})</span>}
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
}
