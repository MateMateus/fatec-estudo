import { loginAutomatico, supabase } from './supabase';

/** Último erro do login automático (mostrado em Config). */
export let erroLoginAutomatico: string | null = null;

let tentando = false;

/**
 * Entra sozinho com o usuário das variáveis VITE_SYNC_*, se não houver sessão.
 * Sem internet, tenta de novo quando a conexão voltar. A sessão fica guardada no aparelho.
 */
export async function tentarLoginAutomatico(): Promise<void> {
  if (!supabase || !loginAutomatico || tentando) return;
  tentando = true;
  try {
    const { data } = await supabase.auth.getSession();
    if (data.session) return;
    const { error } = await supabase.auth.signInWithPassword({ email: loginAutomatico.email, password: loginAutomatico.senha });
    erroLoginAutomatico = error
      ? /invalid login credentials/i.test(error.message)
        ? 'Login automático falhou: e-mail ou senha das variáveis VITE_SYNC_EMAIL / VITE_SYNC_SENHA não batem com o usuário do Supabase.'
        : `Login automático falhou: ${error.message}`
      : null;
  } finally {
    tentando = false;
  }
}

if (typeof window !== 'undefined' && loginAutomatico) {
  window.addEventListener('online', () => void tentarLoginAutomatico());
}
