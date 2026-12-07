import { useState } from 'react';
import { formatarDia, diaLocal } from '../lib/datas';
import { LETRAS } from '../lib/tipos';
import { useStore } from '../estado/Store';
import { AvisoIA } from '../componentes/Apoio';
import { Md } from '../componentes/Md';
import { QuestaoView } from '../componentes/Questao';

export function Reportes() {
  const s = useStore();
  const [aberto, setAberto] = useState<string | null>(null);
  const lista = [...s.reportes].sort((a, b) => Number(a.resolvido) - Number(b.resolvido) || b.criado_em.localeCompare(a.criado_em));

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-bold">Questões reportadas</h1>
      {!lista.length && <p className="cartao text-sm text-slate-500">Nenhuma questão reportada.</p>}
      {lista.map((r) => {
        const q = s.banco.questoes.get(r.questao_id);
        return (
          <div key={r.id} className={`cartao space-y-2 ${r.resolvido ? 'opacity-60' : ''}`}>
            <div className="flex items-center justify-between gap-2 text-sm">
              <span className="font-medium">{q ? `${q.edicao} · questão ${q.numero} · ${q.disciplina}` : r.questao_id}</span>
              <span className="text-slate-500">{formatarDia(diaLocal(r.criado_em))}</span>
            </div>
            {r.texto && <p className="text-sm">“{r.texto}”</p>}
            <div className="flex flex-wrap gap-2">
              <button className="botao-secundario text-sm" onClick={() => setAberto(aberto === r.id ? null : r.id)}>
                {aberto === r.id ? 'Fechar' : 'Conferir questão'}
              </button>
              {!r.resolvido && <button className="botao-primario text-sm" onClick={() => s.resolverReporte(r)}>Está certa — devolver à fila</button>}
              {r.resolvido && <span className="text-sm text-emerald-600">Devolvida à fila</span>}
            </div>
            {aberto === r.id && q && (
              <div className="space-y-3 pt-2">
                <QuestaoView questao={q} ordem={[...LETRAS]} marca={(l) => (l === q.resposta ? 'certa' : null)} />
                {q.explicacao && (
                  <div className="cartao space-y-2">
                    <p className="font-semibold">Gabarito oficial: {q.resposta}</p>
                    <Md texto={q.explicacao.resolucao} />
                    <AvisoIA />
                  </div>
                )}
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
