import { useEffect, useState } from 'react';
import { novoId } from '../lib/aleatorio';
import { urlPublica } from '../lib/dados';
import { diaLocal, formatarDia, formatarDuracao } from '../lib/datas';
import { useStore } from '../estado/Store';
import { usePersistente } from '../estado/persistente';
import { Md } from '../componentes/Md';

interface Relogio { acumuladoSeg: number; rodandoDesde: string | null }

function useRelogio() {
  const [r, setR] = usePersistente<Relogio>('relogioRedacao', { acumuladoSeg: 0, rodandoDesde: null });
  const [, tique] = useState(0);
  useEffect(() => {
    if (!r.rodandoDesde) return;
    const t = setInterval(() => tique((x) => x + 1), 1000);
    return () => clearInterval(t);
  }, [r.rodandoDesde]);
  const seg = r.acumuladoSeg + (r.rodandoDesde ? Math.floor((Date.now() - Date.parse(r.rodandoDesde)) / 1000) : 0);
  return {
    seg, rodando: !!r.rodandoDesde,
    iniciar: () => setR({ ...r, rodandoDesde: new Date().toISOString() }),
    pausar: () => setR({ acumuladoSeg: seg, rodandoDesde: null }),
    zerar: () => setR({ acumuladoSeg: 0, rodandoDesde: null }),
  };
}

export function Redacao() {
  const s = useStore();
  const relogio = useRelogio();
  const temas = s.banco.provas.filter((p) => p.redacao?.tema).map((p) => ({ edicao: p.edicao, rotulo: p.rotulo, ...p.redacao! }));
  const [aberto, setAberto] = useState<string | null>(null);
  const [form, setForm] = useState({ edicao: temas[0]?.edicao ?? '', data: diaLocal(new Date()), nota: '', obs: '', usarTempo: true });
  const registros = s.redacoes.filter((r) => !r.removida).sort((a, b) => b.data.localeCompare(a.data));

  const registrar = async () => {
    const t = temas.find((x) => x.edicao === form.edicao);
    const nota = form.nota.trim() === '' ? null : Number(form.nota.replace(',', '.'));
    if (nota !== null && !Number.isFinite(nota)) { alert('Nota inválida.'); return; }
    await s.salvarRedacao({
      id: novoId(), edicao: t?.edicao ?? null, tema: t?.tema ?? 'Tema livre', data: form.data, nota,
      duracaoSeg: form.usarTempo && relogio.seg > 0 ? relogio.seg : null, observacao: form.obs.trim(),
    });
    setForm({ ...form, nota: '', obs: '' });
    relogio.zerar();
  };

  return (
    <div className="space-y-4">
      <div className="cartao">
        <h1 className="text-xl font-bold">Redação</h1>
        <div className="mt-3 flex items-center justify-between gap-2">
          <span className="text-4xl font-bold tabular-nums">{formatarDuracao(relogio.seg)}</span>
          <div className="flex gap-2">
            {relogio.rodando ? <button className="botao-secundario" onClick={relogio.pausar}>⏸ Pausar</button>
              : <button className="botao-primario" onClick={relogio.iniciar}>▶ {relogio.seg ? 'Continuar' : 'Iniciar'}</button>}
            <button className="botao-fantasma" onClick={relogio.zerar} disabled={!relogio.seg}>Zerar</button>
          </div>
        </div>
      </div>

      <div className="cartao space-y-3">
        <h2 className="font-semibold">Registrar uma redação</h2>
        <div>
          <label className="rotulo" htmlFor="tema">Tema</label>
          <select id="tema" className="entrada" value={form.edicao} onChange={(e) => setForm({ ...form, edicao: e.target.value })}>
            {temas.map((t) => <option key={t.edicao} value={t.edicao}>{t.rotulo} — {t.tema}</option>)}
            <option value="">Tema livre</option>
          </select>
        </div>
        <div className="grid grid-cols-2 gap-2">
          <div>
            <label className="rotulo" htmlFor="dataR">Data</label>
            <input id="dataR" type="date" className="entrada" value={form.data} onChange={(e) => setForm({ ...form, data: e.target.value })} />
          </div>
          <div>
            <label className="rotulo" htmlFor="nota">Nota</label>
            <input id="nota" inputMode="decimal" className="entrada" placeholder="ex.: 8,5" value={form.nota} onChange={(e) => setForm({ ...form, nota: e.target.value })} />
          </div>
        </div>
        <div>
          <label className="rotulo" htmlFor="obs">Observações</label>
          <textarea id="obs" className="entrada" rows={2} value={form.obs} onChange={(e) => setForm({ ...form, obs: e.target.value })} />
        </div>
        <label className="flex items-center gap-2 text-sm">
          <input type="checkbox" checked={form.usarTempo} onChange={(e) => setForm({ ...form, usarTempo: e.target.checked })} />
          Guardar o tempo do cronômetro ({formatarDuracao(relogio.seg)})
        </label>
        <button className="botao-primario w-full" onClick={registrar}>Registrar</button>
      </div>

      {registros.length > 0 && (
        <div className="cartao space-y-2">
          <h2 className="font-semibold">Minhas redações</h2>
          {registros.map((r) => (
            <div key={r.id} className="flex items-start justify-between gap-3 border-t border-slate-100 pt-2 text-sm first:border-0 dark:border-slate-800">
              <div>
                <p className="font-medium">{formatarDia(r.data)} · {r.nota === null ? 'sem nota' : `nota ${r.nota.toLocaleString('pt-BR')}`}{r.duracaoSeg ? ` · ${formatarDuracao(r.duracaoSeg)}` : ''}</p>
                <p className="text-slate-500">{r.tema}</p>
                {r.observacao && <p className="text-slate-500">{r.observacao}</p>}
              </div>
              <button className="botao-fantasma px-2 text-xs" onClick={() => { if (confirm('Remover este registro?')) void s.salvarRedacao({ ...r, removida: true }); }}>Remover</button>
            </div>
          ))}
        </div>
      )}

      <div className="space-y-2">
        <h2 className="px-1 font-semibold">Temas das provas</h2>
        {temas.map((t) => (
          <div key={t.edicao} className="cartao">
            <button className="w-full text-left" onClick={() => setAberto(aberto === t.edicao ? null : t.edicao)}>
              <p className="text-xs text-slate-500">{t.rotulo}</p>
              <p className="font-medium">{t.tema}</p>
            </button>
            {aberto === t.edicao && (
              <div className="mt-3 space-y-2 border-t border-slate-100 pt-3 dark:border-slate-800">
                {t.instrucao && <Md texto={t.instrucao} />}
                {t.figura && <img src={urlPublica(t.figura)} alt="Coletânea" className="max-w-full rounded-lg bg-white" loading="lazy" />}
                {t.coletanea && <Md texto={t.coletanea} />}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
