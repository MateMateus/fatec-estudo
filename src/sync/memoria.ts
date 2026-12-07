import type { Dados } from '../lib/backup';
import type { Config, Resposta } from '../lib/tipos';
import { juntarPacote, type ItemFila, type LocalSync, type Pacote, type Remoto } from './motor';

/** Implementações em memória (para testes): um aparelho e um "servidor" com as mesmas regras do SQL. */

export class AparelhoMemoria implements LocalSync {
  d: Dados;
  filaItens: ItemFila[] = [];
  cur: string | null = null;
  private seq = 0;
  constructor(config?: Config) {
    this.d = { respostas: [], config: config ?? { dataProva: '2026-12-13', pesos: {}, updated_at: '1970-01-01T00:00:00.000Z' }, redacoes: [], reportes: [] };
  }
  // Escritas do app (vão para a fila)
  responder(r: Resposta) { this.d.respostas.push(r); this.filaItens.push({ id: 'f' + this.seq++, tipo: 'resposta', valor: r }); }
  configurar(c: Config) { this.d.config = c; this.filaItens.push({ id: 'f' + this.seq++, tipo: 'config', valor: c }); }
  redigir(r: Dados['redacoes'][number]) { this.d.redacoes = [...this.d.redacoes.filter((x) => x.id !== r.id), r]; this.filaItens.push({ id: 'f' + this.seq++, tipo: 'redacao', valor: r }); }
  // LocalSync
  async dados() { return structuredClone(this.d); }
  async incorporar(p: Pacote) { this.d = juntarPacote(this.d, structuredClone(p)); }
  async fila() { return [...this.filaItens]; }
  async removerDaFila(ids: string[]) { this.filaItens = this.filaItens.filter((i) => !ids.includes(i.id)); }
  async cursor() { return this.cur; }
  async definirCursor(c: string) { this.cur = c; }
}

type ComServidor<T> = T & { servidor_em: number };

export class ServidorMemoria implements Remoto {
  online = true;
  private relogio = 0;
  respostas = new Map<string, ComServidor<Resposta>>();
  config: ComServidor<Config> | null = null;
  redacoes = new Map<string, ComServidor<Dados['redacoes'][number]>>();
  reportes = new Map<string, ComServidor<Dados['reportes'][number]>>();

  async enviar(p: Pacote) {
    if (!this.online) throw new Error('offline');
    // respostas: INSERT … ON CONFLICT (id) DO NOTHING
    for (const r of p.respostas) if (!this.respostas.has(r.id)) this.respostas.set(r.id, { ...r, servidor_em: ++this.relogio });
    // demais: upsert, mas o gatilho mantém a linha com updated_at mais recente
    if (p.config && (!this.config || p.config.updated_at > this.config.updated_at)) this.config = { ...p.config, servidor_em: ++this.relogio };
    for (const r of p.redacoes) { const a = this.redacoes.get(r.id); if (!a || r.updated_at > a.updated_at) this.redacoes.set(r.id, { ...r, servidor_em: ++this.relogio }); }
    for (const r of p.reportes) { const a = this.reportes.get(r.id); if (!a || r.updated_at > a.updated_at) this.reportes.set(r.id, { ...r, servidor_em: ++this.relogio }); }
  }

  async baixar(desde: string | null) {
    if (!this.online) throw new Error('offline');
    const d = desde === null ? 0 : Number(desde);
    const tira = <T extends { servidor_em: number }>(x: T) => { const { servidor_em: _s, ...resto } = x; void _s; return resto; };
    const pacote: Pacote = {
      respostas: [...this.respostas.values()].filter((r) => r.servidor_em > d).map(tira) as Resposta[],
      config: this.config && this.config.servidor_em > d ? (tira(this.config) as Config) : null,
      redacoes: [...this.redacoes.values()].filter((r) => r.servidor_em > d).map(tira) as Dados['redacoes'],
      reportes: [...this.reportes.values()].filter((r) => r.servidor_em > d).map(tira) as Dados['reportes'],
    };
    return { pacote, cursor: String(this.relogio) };
  }
}
