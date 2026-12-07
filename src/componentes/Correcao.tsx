import { useEffect } from 'react';
import { novoId } from '../lib/aleatorio';
import type { Letra, TipoErro } from '../lib/tipos';
import { useStore } from '../estado/Store';
import { AvisoIA, BotaoReportar } from './Apoio';
import { Md } from './Md';
import { QuestaoView } from './Questao';

export interface ItemCorrecao {
  questaoId: string;
  ordem: Letra[];
  /** Alternativa marcada no bloco/simulado (null = deixou em branco). */
  marcada: Letra | null;
}

export interface EstadoCorrecao {
  indice: number;
  etapa: 'dica1' | 'dica2' | 'revelado';
  tentativas: Letra[];
}

export const CORRECAO_INICIAL: EstadoCorrecao = { indice: 0, etapa: 'dica1', tentativas: [] };

const TIPOS: { tipo: TipoErro; rotulo: string }[] = [
  { tipo: 'conteudo', rotulo: '📚 Conteúdo' },
  { tipo: 'interpretacao', rotulo: '🔎 Interpretação' },
  { tipo: 'conta', rotulo: '🧮 Conta' },
  { tipo: 'distracao', rotulo: '💭 Distração' },
];

/**
 * Correção uma por vez: dica 1 → nova tentativa; se errar, dica 2 → mais uma tentativa;
 * depois revela resolução e por que as alternativas marcadas estão erradas; por fim, tipo de erro.
 */
export function Correcao({ itens, blocoId, estado, setEstado, aoTerminar }: {
  itens: ItemCorrecao[];
  blocoId: string;
  estado: EstadoCorrecao;
  setEstado: (e: EstadoCorrecao) => void;
  aoTerminar: () => void;
}) {
  const { banco, registrarRespostas } = useStore();
  const item = itens[estado.indice];
  const q = item ? banco.questoes.get(item.questaoId) : undefined;

  useEffect(() => { window.scrollTo({ top: 0 }); }, [estado.indice, estado.etapa]);
  useEffect(() => { if (!item) aoTerminar(); }, [item, aoTerminar]);
  if (!item || !q || !q.explicacao || !q.resposta) return null;
  const exp = q.explicacao;
  const certa = q.resposta;
  const errouNoBloco = item.marcada !== certa;

  const proxima = () => setEstado({ indice: estado.indice + 1, etapa: 'dica1', tentativas: [] });

  const tentar = async (letra: Letra) => {
    const tentativa = estado.etapa === 'dica1' ? 2 : 3;
    const correta = letra === certa;
    await registrarRespostas([{
      id: novoId(), questao_id: q.id, alternativa: letra, confianca: null, correta, tentativa, tipo_erro: null,
      bloco_id: blocoId, respondida_em: new Date().toISOString(),
    }]);
    const tentativas = [...estado.tentativas, letra];
    setEstado({ ...estado, tentativas, etapa: correta || estado.etapa === 'dica2' ? 'revelado' : 'dica2' });
  };

  const classificar = async (tipo: TipoErro | null) => {
    if (tipo) {
      await registrarRespostas([{
        id: novoId(), questao_id: q.id, alternativa: null, confianca: null, correta: null, tentativa: 0, tipo_erro: tipo,
        bloco_id: blocoId, respondida_em: new Date().toISOString(),
      }]);
    }
    proxima();
  };

  const erradasMarcadas = [...new Set([item.marcada, ...estado.tentativas].filter((l): l is Letra => !!l && l !== certa))];
  const revelado = estado.etapa === 'revelado';
  const marca = (l: Letra) => {
    if (revelado) return l === certa ? 'certa' : erradasMarcadas.includes(l) ? 'errada' : null;
    return erradasMarcadas.includes(l) ? 'eliminada' : null;
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between text-sm text-slate-500">
        <span>Correção {estado.indice + 1} de {itens.length}</span>
        <span>{errouNoBloco ? (item.marcada ? `Sua resposta: ${item.marcada}` : 'Ficou em branco') : 'Você acertou, mas chutou'}</span>
      </div>

      <div className="cartao space-y-2 border-l-4 border-blue-600">
        <p className="text-sm font-semibold text-blue-700 dark:text-blue-400">💡 Dica 1</p>
        <Md texto={exp.dica1} />
        {(estado.etapa === 'dica2' || (revelado && estado.tentativas.length > 1)) && (
          <>
            <p className="pt-2 text-sm font-semibold text-blue-700 dark:text-blue-400">💡 Dica 2</p>
            <Md texto={exp.dica2} />
          </>
        )}
        <AvisoIA />
      </div>

      {!revelado && (
        <p className="text-sm text-slate-600 dark:text-slate-300">
          {estado.etapa === 'dica1' ? 'Tente de novo com a dica:' : 'Ainda não. Leia a dica 2 e tente mais uma vez:'}
        </p>
      )}

      <QuestaoView questao={q} ordem={item.ordem} onEscolher={revelado ? undefined : tentar} marca={marca} mostrarOriginal={revelado} />

      {revelado && (
        <div className="space-y-4">
          <div className="cartao space-y-2 border-l-4 border-emerald-600">
            <p className="font-semibold text-emerald-700 dark:text-emerald-400">
              {estado.tentativas.at(-1) === certa ? '✅ Acertou na nova tentativa.' : '❌ Ainda não foi.'} Resposta (letra da prova): {certa}
            </p>
            <Md texto={exp.resolucao} />
          </div>
          {erradasMarcadas.length > 0 && (
            <div className="cartao space-y-2 border-l-4 border-rose-500">
              <p className="font-semibold text-rose-700 dark:text-rose-400">Por que não é…</p>
              {erradasMarcadas.map((l) => (
                <p key={l}><strong>{l} (na prova):</strong> <Md texto={exp.porQueErrada[l] ?? ''} inline /></p>
              ))}
            </div>
          )}
          <div className="flex flex-wrap items-center justify-between gap-2">
            <AvisoIA />
            <BotaoReportar questaoId={q.id} />
          </div>
          <div className="cartao">
            <p className="mb-2 font-medium">{errouNoBloco ? 'Qual foi o tipo de erro?' : 'O chute escondia algum erro?'}</p>
            <div className="grid grid-cols-2 gap-2">
              {TIPOS.map((t) => <button key={t.tipo} className="botao-secundario" onClick={() => classificar(t.tipo)}>{t.rotulo}</button>)}
            </div>
            {!errouNoBloco && <button className="botao-fantasma mt-2 w-full" onClick={() => classificar(null)}>Não, só faltou confiança — seguir</button>}
          </div>
        </div>
      )}
    </div>
  );
}
