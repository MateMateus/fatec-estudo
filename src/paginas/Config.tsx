import { useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { gerarBackup, lerBackup } from '../lib/backup';
import { diaLocal } from '../lib/datas';
import { useStore } from '../estado/Store';
import { loginAutomatico, supabase } from '../sync/supabase';
import { erroLoginAutomatico } from '../sync/autoLogin';
import { Login } from './Login';

export function Config() {
  const s = useStore();
  const disciplinas = useMemo(
    () => [...new Set([...s.banco.questoes.values()].map((q) => q.disciplina).filter((d): d is string => !!d))].sort(),
    [s.banco],
  );
  const [data, setData] = useState(s.config.dataProva);
  const [pesos, setPesos] = useState<Record<string, string>>(
    Object.fromEntries(disciplinas.map((d) => [d, String(s.config.pesos[d] ?? 1)])),
  );
  const [msg, setMsg] = useState<string | null>(null);
  const arquivo = useRef<HTMLInputElement>(null);

  const salvar = async () => {
    const p: Record<string, number> = {};
    for (const [d, v] of Object.entries(pesos)) {
      const n = Number(v.replace(',', '.'));
      if (!Number.isFinite(n) || n < 0) { setMsg(`Peso inválido em ${d}.`); return; }
      p[d] = n;
    }
    await s.salvarConfig({ dataProva: data, pesos: p });
    setMsg('Configuração salva.');
  };

  const exportar = () => {
    const b = gerarBackup({ respostas: s.respostas, config: s.config, redacoes: s.redacoes, reportes: s.reportes });
    const url = URL.createObjectURL(new Blob([JSON.stringify(b)], { type: 'application/json' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = `fatec-estudo-backup-${diaLocal(new Date())}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const importar = async (f: File) => {
    try {
      const b = lerBackup(await f.text());
      await s.importar(b);
      setMsg(`Backup importado: ${b.respostas.length} respostas juntadas às atuais (nada foi apagado).`);
    } catch (e) {
      setMsg(e instanceof Error ? e.message : 'Não consegui ler o arquivo.');
    }
  };

  const abertos = s.reportes.filter((r) => !r.resolvido).length;

  return (
    <div className="space-y-4">
      <div className="cartao space-y-4">
        <h1 className="text-xl font-bold">Configuração</h1>
        <div>
          <label className="rotulo" htmlFor="data">Data da prova</label>
          <input id="data" type="date" className="entrada" value={data} onChange={(e) => setData(e.target.value)} />
        </div>
        <div>
          <p className="rotulo">Peso de cada disciplina</p>
          <p className="mb-2 text-xs text-slate-500">Preencha conforme o Manual do Candidato do seu curso. Usado na prioridade das questões novas e na nota estimada.</p>
          <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
            {disciplinas.map((d) => (
              <label key={d} className="flex items-center justify-between gap-3 rounded-xl bg-slate-50 px-3 py-2 dark:bg-slate-800/50">
                <span className="text-sm">{d}</span>
                <input inputMode="decimal" className="entrada w-20 text-center" value={pesos[d] ?? '1'}
                  onChange={(e) => setPesos({ ...pesos, [d]: e.target.value })} />
              </label>
            ))}
          </div>
        </div>
        <button className="botao-primario w-full" onClick={salvar}>Salvar</button>
        {msg && <p className="text-sm text-slate-600 dark:text-slate-300" role="status">{msg}</p>}
      </div>

      <div className="cartao space-y-3">
        <h2 className="font-semibold">Backup</h2>
        <p className="text-sm text-slate-500">Exporta respostas, configuração, redações e reportes num arquivo JSON. Importar junta com o que já está aqui.</p>
        <div className="flex flex-col gap-2 sm:flex-row">
          <button className="botao-secundario" onClick={exportar}>⬇️ Exportar backup</button>
          <button className="botao-secundario" onClick={() => arquivo.current?.click()}>⬆️ Importar backup</button>
          <input ref={arquivo} type="file" accept="application/json,.json" className="hidden"
            onChange={(e) => { const f = e.target.files?.[0]; if (f) void importar(f); e.target.value = ''; }} />
        </div>
      </div>

      <Link to="/reportes" className="cartao flex items-center justify-between">
        <span>⚑ Questões reportadas</span>
        <span className="rounded-full bg-amber-100 px-2 text-sm text-amber-800 dark:bg-amber-900 dark:text-amber-100">{abertos}</span>
      </Link>
      {s.conta ? (
        <div className="cartao space-y-3">
          <h2 className="font-semibold">Conta</h2>
          <p className="text-sm text-slate-500">Conectado como <strong>{s.conta.email}</strong>. Respostas, configuração, redações e reportes sincronizam entre os aparelhos; bloco em andamento fica só neste aparelho.</p>
          {s.status.tipo === 'erro' && <p className="text-sm text-rose-600">Último erro: {s.status.mensagem}</p>}
          <div className="flex flex-col gap-2 sm:flex-row">
            <button className="botao-secundario" onClick={s.sincronizarAgora}>🔄 Sincronizar agora</button>
            {!loginAutomatico && <button className="botao-fantasma" onClick={async () => {
              const pend = s.status.tipo === 'pendente' || s.status.tipo === 'offline' || s.status.tipo === 'erro' ? s.status.pendentes : 0;
              if (pend && !confirm(`Há ${pend} alterações ainda não enviadas. Elas continuam guardadas neste aparelho e sobem quando você entrar de novo. Sair mesmo assim?`)) return;
              await supabase?.auth.signOut();
            }}>Sair da conta</button>}
          </div>
        </div>
      ) : supabase ? (
        <>
          {loginAutomatico && (
            <p className={`px-1 text-sm ${erroLoginAutomatico ? 'text-rose-600' : 'text-slate-500'}`}>
              {erroLoginAutomatico ?? 'Conectando sozinho para sincronizar… (precisa de internet na primeira vez)'}
            </p>
          )}
          <Login />
        </>
      ) : (
        <p className="px-1 text-xs text-slate-400">Seus dados ficam salvos neste aparelho. Para levar para outro aparelho, use o backup acima.</p>
      )}
    </div>
  );
}
