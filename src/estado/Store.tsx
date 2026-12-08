import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { calcularEstados, contadorBlocos, type EstadoQuestao } from '../lib/agenda';
import { novoId } from '../lib/aleatorio';
import { juntar, type Dados } from '../lib/backup';
import { carregarBanco, questoesDeTreino } from '../lib/dados';
import * as db from '../lib/db';
import type { Banco, Config, Questao, RegistroRedacao, Reporte, Resposta } from '../lib/tipos';
import { sincronizar } from '../sync/motor';
import { localIndexedDb, remotoSupabase, supabase } from '../sync/supabase';

export type StatusSync =
  | { tipo: 'local' }
  | { tipo: 'sincronizando'; pendentes: number }
  | { tipo: 'sincronizado' }
  | { tipo: 'pendente'; pendentes: number }
  | { tipo: 'offline'; pendentes: number }
  | { tipo: 'erro'; pendentes: number; mensagem: string };

export interface Conta { userId: string; email: string }

interface Store extends Dados {
  banco: Banco;
  estados: Map<string, EstadoQuestao>;
  blocosApos: (desde: string) => number;
  reportadas: Set<string>;
  treino: Questao[];
  conta: Conta | null;
  status: StatusSync;
  sincronizarAgora: () => void;
  registrarRespostas: (rs: Resposta[]) => Promise<void>;
  salvarConfig: (c: Omit<Config, 'updated_at'>) => Promise<void>;
  salvarRedacao: (r: Omit<RegistroRedacao, 'updated_at'>) => Promise<void>;
  reportar: (questaoId: string, texto: string) => Promise<void>;
  resolverReporte: (r: Reporte) => Promise<void>;
  importar: (d: Dados) => Promise<void>;
}

const Ctx = createContext<Store | null>(null);

export function useStore(): Store {
  const s = useContext(Ctx);
  if (!s) throw new Error('Store fora do provider');
  return s;
}

export function ProvedorStore({ children, conta = null }: { children: ReactNode; conta?: Conta | null }) {
  const [banco, setBanco] = useState<Banco | null>(null);
  const [dados, setDados] = useState<Dados | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [status, setStatus] = useState<StatusSync>({ tipo: 'local' });
  const rodando = useRef(false);
  const deNovo = useRef(false);
  const espera = useRef<ReturnType<typeof setTimeout> | null>(null);

  // Com conta, toda escrita entra na fila (precisa estar ligado antes da primeira escrita).
  db.ativarFila(!!conta && !!supabase);

  useEffect(() => {
    Promise.all([carregarBanco(), db.lerTudo()])
      .then(([b, d]) => { setBanco(b); setDados(d); })
      .catch((e: unknown) => setErro(e instanceof Error ? e.message : String(e)));
  }, []);

  const sincronizarAgora = useCallback(async () => {
    if (!conta || !supabase) return;
    if (rodando.current) { deNovo.current = true; return; }
    rodando.current = true;
    try {
      do {
        deNovo.current = false;
        const pendentes = await db.contarFila();
        if (!navigator.onLine) { setStatus({ tipo: 'offline', pendentes }); break; }
        setStatus({ tipo: 'sincronizando', pendentes });
        try {
          const r = await sincronizar(localIndexedDb(conta.userId), remotoSupabase(supabase));
          if (r.recebidos > 0) setDados(await db.lerTudo());
          const resto = await db.contarFila();
          setStatus(resto ? { tipo: 'pendente', pendentes: resto } : { tipo: 'sincronizado' });
        } catch (e) {
          const resto = await db.contarFila();
          setStatus(navigator.onLine
            ? { tipo: 'erro', pendentes: resto, mensagem: e instanceof Error ? e.message : String(e) }
            : { tipo: 'offline', pendentes: resto });
          break;
        }
      } while (deNovo.current);
    } finally {
      rodando.current = false;
    }
  }, [conta]);

  /** Depois de gravar: mostra "pendente" na hora e sobe em seguida (agrupando escritas próximas). */
  const agendar = useCallback(async () => {
    if (!conta || !supabase) return;
    const pendentes = await db.contarFila();
    setStatus((s) => (s.tipo === 'sincronizando' ? s : navigator.onLine ? { tipo: 'pendente', pendentes } : { tipo: 'offline', pendentes }));
    if (espera.current) clearTimeout(espera.current);
    espera.current = setTimeout(() => void sincronizarAgora(), 1500);
  }, [conta, sincronizarAgora]);

  // Sincroniza ao abrir, ao voltar para a aba, ao voltar a internet e a cada minuto com a aba aberta.
  useEffect(() => {
    if (!conta || !supabase || !banco) return;
    void sincronizarAgora();
    const aoVoltar = () => { if (document.visibilityState === 'visible') void sincronizarAgora(); };
    const aoOnline = () => void sincronizarAgora();
    const aoOffline = async () => setStatus({ tipo: 'offline', pendentes: await db.contarFila() });
    document.addEventListener('visibilitychange', aoVoltar);
    window.addEventListener('online', aoOnline);
    window.addEventListener('offline', aoOffline);
    // A cada minuto com a aba aberta: envia o que sobrou e baixa o que veio do outro aparelho.
    const t = setInterval(() => { if (document.visibilityState === 'visible') void sincronizarAgora(); }, 60000);
    return () => {
      document.removeEventListener('visibilitychange', aoVoltar);
      window.removeEventListener('online', aoOnline);
      window.removeEventListener('offline', aoOffline);
      clearInterval(t);
    };
  }, [conta, banco, sincronizarAgora]);

  const registrarRespostas = useCallback(async (rs: Resposta[]) => {
    await db.inserirRespostas(rs);
    setDados((d) => d && { ...d, respostas: [...d.respostas, ...rs.filter((r) => !d.respostas.some((x) => x.id === r.id))] });
    void agendar();
  }, [agendar]);

  const salvarConfig = useCallback(async (c: Omit<Config, 'updated_at'>) => {
    const nova = { ...c, updated_at: new Date().toISOString() };
    await db.salvarConfig(nova);
    setDados((d) => d && { ...d, config: nova });
    void agendar();
  }, [agendar]);

  const salvarRedacao = useCallback(async (r: Omit<RegistroRedacao, 'updated_at'>) => {
    const nova = { ...r, updated_at: new Date().toISOString() };
    await db.salvarRedacao(nova);
    setDados((d) => d && { ...d, redacoes: [...d.redacoes.filter((x) => x.id !== nova.id), nova] });
    void agendar();
  }, [agendar]);

  const guardarReporte = useCallback(async (r: Reporte) => {
    await db.salvarReporte(r);
    setDados((d) => d && { ...d, reportes: [...d.reportes.filter((x) => x.id !== r.id), r] });
    void agendar();
  }, [agendar]);

  const reportar = useCallback(async (questaoId: string, texto: string) => {
    const agora = new Date().toISOString();
    await guardarReporte({ id: novoId(), questao_id: questaoId, texto, criado_em: agora, resolvido: false, updated_at: agora });
  }, [guardarReporte]);

  const resolverReporte = useCallback(async (r: Reporte) => {
    await guardarReporte({ ...r, resolvido: true, updated_at: new Date().toISOString() });
  }, [guardarReporte]);

  /** Importa um backup: junta com o que existe; com conta, o que veio do arquivo entra na fila. */
  const importar = useCallback(async (externo: Dados) => {
    const atual = await db.lerTudo();
    const j = juntar(atual, externo);
    await db.inserirRespostas(j.respostas);
    if (j.config.updated_at > atual.config.updated_at) await db.salvarConfig(j.config);
    for (const r of j.redacoes) if (!atual.redacoes.some((x) => x.id === r.id && x.updated_at >= r.updated_at)) await db.salvarRedacao(r);
    for (const r of j.reportes) if (!atual.reportes.some((x) => x.id === r.id && x.updated_at >= r.updated_at)) await db.salvarReporte(r);
    setDados(await db.lerTudo());
    void agendar();
  }, [agendar]);

  const derivado = useMemo(() => {
    if (!banco || !dados) return null;
    const reportadas = new Set(dados.reportes.filter((r) => !r.resolvido).map((r) => r.questao_id));
    return {
      estados: calcularEstados(dados.respostas),
      blocosApos: contadorBlocos(dados.respostas),
      reportadas,
      treino: questoesDeTreino(banco, reportadas),
    };
  }, [banco, dados]);

  if (erro) {
    return (
      <div className="mx-auto max-w-md p-6">
        <div className="cartao">
          <p className="font-semibold">Não consegui carregar o banco de questões.</p>
          <p className="mt-2 text-sm text-slate-500">{erro}</p>
          <button className="botao-primario mt-4" onClick={() => location.reload()}>Tentar de novo</button>
        </div>
      </div>
    );
  }
  if (!banco || !dados || !derivado) {
    return <div className="flex min-h-screen items-center justify-center text-slate-500">Carregando questões…</div>;
  }

  const valor: Store = {
    banco, ...dados, ...derivado, conta, status,
    sincronizarAgora: () => void sincronizarAgora(),
    registrarRespostas, salvarConfig, salvarRedacao, reportar, resolverReporte, importar,
  };
  return <Ctx.Provider value={valor}>{children}</Ctx.Provider>;
}
