import { useState, type FormEvent } from 'react';
import { supabase } from '../sync/supabase';

function traduzir(msg: string): string {
  if (/invalid login credentials/i.test(msg)) return 'E-mail ou senha incorretos.';
  if (/email not confirmed/i.test(msg)) return 'E-mail ainda não confirmado. No painel do Supabase, crie o usuário com "Auto Confirm User".';
  if (/fetch|network/i.test(msg)) return 'Sem conexão com o servidor. Verifique a internet.';
  return msg;
}

/** Login por e-mail e senha (sem link mágico). O usuário é criado no painel do Supabase. */
export function Login() {
  const [email, setEmail] = useState('');
  const [senha, setSenha] = useState('');
  const [erro, setErro] = useState<string | null>(null);
  const [entrando, setEntrando] = useState(false);

  const entrar = async (e: FormEvent) => {
    e.preventDefault();
    if (!supabase) return;
    setEntrando(true);
    setErro(null);
    const { error } = await supabase.auth.signInWithPassword({ email: email.trim(), password: senha });
    setEntrando(false);
    if (error) setErro(traduzir(error.message));
  };

  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <form onSubmit={entrar} className="cartao w-full max-w-sm space-y-4">
        <div>
          <h1 className="text-xl font-bold text-blue-800 dark:text-blue-300">Estudo Fatec</h1>
          <p className="text-sm text-slate-500">Entre para sincronizar seu progresso entre o celular e o PC.</p>
        </div>
        <div>
          <label className="rotulo" htmlFor="email">E-mail</label>
          <input id="email" type="email" autoComplete="username" required className="entrada" value={email} onChange={(e) => setEmail(e.target.value)} />
        </div>
        <div>
          <label className="rotulo" htmlFor="senha">Senha</label>
          <input id="senha" type="password" autoComplete="current-password" required className="entrada" value={senha} onChange={(e) => setSenha(e.target.value)} />
        </div>
        {erro && <p className="text-sm text-rose-600" role="alert">{erro}</p>}
        <button className="botao-primario w-full" disabled={entrando}>{entrando ? 'Entrando…' : 'Entrar'}</button>
      </form>
    </div>
  );
}
