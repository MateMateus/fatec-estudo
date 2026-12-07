import type { Config, RegistroRedacao, Reporte, Resposta } from './tipos';

export interface Dados {
  respostas: Resposta[];
  config: Config;
  redacoes: RegistroRedacao[];
  reportes: Reporte[];
}

export interface Backup extends Dados {
  formato: 'fatec-estudo-backup';
  versao: 1;
  exportado_em: string;
}

export function gerarBackup(d: Dados): Backup {
  return { formato: 'fatec-estudo-backup', versao: 1, exportado_em: new Date().toISOString(), ...d };
}

function maisRecente<T extends { id: string; updated_at: string }>(a: T[], b: T[]): T[] {
  const m = new Map<string, T>();
  for (const x of [...a, ...b]) {
    const atual = m.get(x.id);
    if (!atual || x.updated_at > atual.updated_at) m.set(x.id, x);
  }
  return [...m.values()];
}

/**
 * Junta dois conjuntos de dados (backup importado, ou outro aparelho na Fase 4):
 * respostas = união por id (registro só de inserção); configuração = vence a mais recente;
 * redações e reportes = por id, vence o updated_at mais recente.
 */
export function juntar(a: Dados, b: Dados): Dados {
  const respostas = new Map<string, Resposta>();
  for (const r of [...a.respostas, ...b.respostas]) if (!respostas.has(r.id)) respostas.set(r.id, r);
  return {
    respostas: [...respostas.values()],
    config: b.config.updated_at > a.config.updated_at ? b.config : a.config,
    redacoes: maisRecente(a.redacoes, b.redacoes),
    reportes: maisRecente(a.reportes, b.reportes),
  };
}

export function lerBackup(texto: string): Backup {
  const o = JSON.parse(texto);
  if (o?.formato !== 'fatec-estudo-backup' || !Array.isArray(o.respostas) || !o.config) {
    throw new Error('Arquivo não é um backup deste app.');
  }
  return { ...o, redacoes: o.redacoes ?? [], reportes: o.reportes ?? [] };
}
