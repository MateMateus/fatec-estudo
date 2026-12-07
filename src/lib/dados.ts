import type { Banco, Edicao, Prova, Questao, Topico } from './tipos';

/** Carrega o banco estático (public/data). Provas novas entram só por aparecer no index.json. */
export async function carregarBanco(base = '/'): Promise<Banco> {
  const pegar = async <T,>(caminho: string): Promise<T> => {
    const r = await fetch(base + caminho);
    if (!r.ok) throw new Error(`Falha ao carregar ${caminho} (${r.status})`);
    return r.json() as Promise<T>;
  };
  const idx = await pegar<{ edicoes: Edicao[] }>('data/index.json');
  const [provas, topicos] = await Promise.all([
    Promise.all(idx.edicoes.map((e) => pegar<Prova>(e.arquivo))),
    pegar<{ topicos: Record<string, Topico> }>('data/topicos.json').then((t) => t.topicos).catch(() => ({})),
  ]);
  const questoes = new Map<string, Questao>();
  const apoios = new Map<string, Banco['apoios'] extends Map<string, infer A> ? A : never>();
  for (const p of provas) {
    for (const q of p.questoes) questoes.set(q.id, q);
    for (const [id, a] of Object.entries(p.apoios ?? {})) apoios.set(id, a);
  }
  return { edicoes: idx.edicoes, provas, questoes, apoios, topicos };
}

/** Questões que podem entrar em blocos de estudo. */
export function questoesDeTreino(banco: Banco, reportadas: Set<string>): Questao[] {
  const simulado = new Set(banco.edicoes.filter((e) => e.simulado).map((e) => e.edicao));
  return [...banco.questoes.values()].filter(
    (q) => q.noTreino && !q.anulada && q.resposta && q.explicacao && !simulado.has(q.edicao) && !reportadas.has(q.id),
  );
}

/** Caminhos de imagem do banco são relativos à raiz do site. */
export function urlPublica(caminho: string): string {
  return /^(https?:|\/|data:)/.test(caminho) ? caminho : '/' + caminho;
}
