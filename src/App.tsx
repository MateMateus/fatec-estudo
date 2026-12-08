import type { Session } from '@supabase/supabase-js';
import { useEffect, useState } from 'react';
import { BrowserRouter, NavLink, Navigate, Route, Routes } from 'react-router-dom';
import { diaLocal, diasEntre } from './lib/datas';
import { ProvedorStore, useStore, type Conta } from './estado/Store';
import { erroConfiguracao, supabase } from './sync/supabase';
import { tentarLoginAutomatico } from './sync/autoLogin';
import { Config } from './paginas/Config';
import { Estudo } from './paginas/Estudo';
import { Painel } from './paginas/Painel';
import { Redacao } from './paginas/Redacao';
import { Reportes } from './paginas/Reportes';
import { Simulado } from './paginas/Simulado';

const ABAS = [
  { para: '/', icone: '📝', nome: 'Estudar' },
  { para: '/painel', icone: '📊', nome: 'Painel' },
  { para: '/simulado', icone: '⏱', nome: 'Simulado' },
  { para: '/redacao', icone: '✍️', nome: 'Redação' },
  { para: '/config', icone: '⚙️', nome: 'Config' },
];

function ChipStatus() {
  const { status, sincronizarAgora } = useStore();
  const [texto, cor, dica] =
    status.tipo === 'local' ? ['modo local', 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300', 'Dados salvos só neste aparelho']
    : status.tipo === 'sincronizado' ? ['sincronizado', 'bg-emerald-100 text-emerald-800 dark:bg-emerald-900 dark:text-emerald-100', 'Tudo salvo na nuvem']
    : status.tipo === 'sincronizando' ? ['sincronizando…', 'bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-100', 'Enviando e baixando']
    : status.tipo === 'pendente' ? [`pendente (${status.pendentes})`, 'bg-amber-100 text-amber-800 dark:bg-amber-900 dark:text-amber-100', 'Aguardando envio']
    : status.tipo === 'offline' ? [status.pendentes ? `offline (${status.pendentes})` : 'offline', 'bg-slate-200 text-slate-700 dark:bg-slate-700 dark:text-slate-200', 'Sem internet: tudo fica salvo aqui e sobe depois']
    : [`erro (${status.pendentes})`, 'bg-rose-100 text-rose-800 dark:bg-rose-900 dark:text-rose-100', status.mensagem];
  return (
    <button className={`rounded-full px-2 py-1 ${cor}`} title={status.tipo === 'local' ? dica : `${dica} — toque para sincronizar`} onClick={sincronizarAgora}>
      {texto}
    </button>
  );
}

function Topo() {
  const { config } = useStore();
  const dias = diasEntre(diaLocal(new Date()), config.dataProva);
  return (
    <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur dark:border-slate-800 dark:bg-slate-950/90">
      <div className="mx-auto flex h-14 max-w-3xl items-center justify-between gap-3 px-4">
        <span className="font-bold text-blue-800 dark:text-blue-300">Estudo Fatec</span>
        <nav className="hidden gap-1 md:flex">
          {ABAS.map((a) => (
            <NavLink key={a.para} to={a.para} end={a.para === '/'}
              className={({ isActive }) => `rounded-lg px-3 py-1.5 text-sm ${isActive ? 'bg-blue-100 text-blue-900 dark:bg-blue-900 dark:text-blue-100' : 'text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800'}`}>
              {a.nome}
            </NavLink>
          ))}
        </nav>
        <div className="flex items-center gap-2 text-xs">
          {dias >= 0 && <span className="rounded-full bg-blue-100 px-2 py-1 text-blue-900 dark:bg-blue-900 dark:text-blue-100">{dias} dias</span>}
          <ChipStatus />
        </div>
      </div>
    </header>
  );
}

function Rodape() {
  return (
    <nav className="fixed inset-x-0 bottom-0 z-30 border-t border-slate-200 bg-white/95 pb-[env(safe-area-inset-bottom)] backdrop-blur dark:border-slate-800 dark:bg-slate-950/95 md:hidden">
      <div className="grid h-16 grid-cols-5">
        {ABAS.map((a) => (
          <NavLink key={a.para} to={a.para} end={a.para === '/'}
            className={({ isActive }) => `flex flex-col items-center justify-center text-xs ${isActive ? 'text-blue-700 dark:text-blue-300' : 'text-slate-500'}`}>
            <span className="text-lg leading-none">{a.icone}</span>
            {a.nome}
          </NavLink>
        ))}
      </div>
    </nav>
  );
}

/** Sessão do Supabase, se você tiver entrado (opcional). Sem sessão, o app funciona em modo local. */
function useConta(): { pronto: boolean; conta: Conta | null } {
  const [estado, setEstado] = useState<{ pronto: boolean; conta: Conta | null }>({ pronto: !supabase, conta: null });
  useEffect(() => {
    if (!supabase) return;
    const deSessao = (s: Session | null): Conta | null => (s ? { userId: s.user.id, email: s.user.email ?? '' } : null);
    supabase.auth.getSession().then(({ data }) => {
      setEstado({ pronto: true, conta: deSessao(data.session) });
      // Sem sessão: entra sozinho se o login automático estiver configurado (o app já abre em modo local).
      if (!data.session) void tentarLoginAutomatico();
    });
    const { data } = supabase.auth.onAuthStateChange((_ev, s) => setEstado((a) => {
      const c = deSessao(s);
      return a.conta?.userId === c?.userId ? { ...a, pronto: true } : { pronto: true, conta: c };
    }));
    return () => data.subscription.unsubscribe();
  }, []);
  return estado;
}

export default function App() {
  const { pronto, conta } = useConta();
  if (!pronto) return <div className="flex min-h-screen items-center justify-center text-slate-500">Abrindo…</div>;
  // Sem tela de login: o site abre direto. A conta (para sincronizar celular e PC) é opcional, em Config.
  return (
    <BrowserRouter>
      {erroConfiguracao && <p className="bg-rose-600 px-4 py-2 text-center text-sm text-white">{erroConfiguracao} O app está em modo local.</p>}
      <ProvedorStore key={conta?.userId ?? 'local'} conta={conta}>
        <Topo />
        <main className="mx-auto max-w-3xl px-4 pb-28 pt-4 md:pb-10">
          <Routes>
            <Route path="/" element={<Estudo />} />
            <Route path="/painel" element={<Painel />} />
            <Route path="/simulado" element={<Simulado />} />
            <Route path="/redacao" element={<Redacao />} />
            <Route path="/config" element={<Config />} />
            <Route path="/reportes" element={<Reportes />} />
            <Route path="*" element={<Navigate to="/" />} />
          </Routes>
        </main>
        <Rodape />
      </ProvedorStore>
    </BrowserRouter>
  );
}
