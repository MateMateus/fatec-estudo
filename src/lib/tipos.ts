export const LETRAS = ['A', 'B', 'C', 'D', 'E'] as const;
export type Letra = (typeof LETRAS)[number];
export type Confianca = 'certeza' | 'duvida' | 'chutei';
export type TipoErro = 'conteudo' | 'interpretacao' | 'conta' | 'distracao';

export interface Explicacao {
  dica1: string;
  dica2: string;
  resolucao: string;
  porQueErrada: Partial<Record<Letra, string>>;
}

export interface Questao {
  id: string;
  edicao: string;
  numero: number;
  disciplina: string | null;
  topico: string;
  assunto: string;
  apoioId: string | null;
  enunciado: string;
  figura: string | null;
  dependeFigura: boolean;
  imagemOriginal: string[];
  alternativas: Record<Letra, string>;
  resposta: Letra | null;
  anulada: boolean;
  retificada: boolean;
  podeEmbaralhar: boolean;
  revisao: string[];
  noTreino: boolean;
  explicacao?: Explicacao;
}

export interface Apoio {
  id: string;
  questoes: number[];
  texto: string;
  figura?: string | null;
}

export interface Redacao {
  tema: string;
  instrucao?: string;
  coletanea?: string;
  figura?: string | null;
}

export interface Edicao {
  edicao: string;
  rotulo: string;
  exame: string;
  simulado: boolean;
  totalQuestoes: number;
  arquivo: string;
}

export interface Prova {
  edicao: string;
  rotulo: string;
  exame: string;
  simulado: boolean;
  totalQuestoes: number;
  apoios: Record<string, Apoio>;
  questoes: Questao[];
  redacao?: Redacao | null;
}

export interface Topico {
  disciplina: string;
  questoes: number;
  resumo: string[];
}

export interface Banco {
  edicoes: Edicao[];
  provas: Prova[];
  questoes: Map<string, Questao>;
  apoios: Map<string, Apoio>;
  topicos: Record<string, Topico>;
}

/**
 * Registro só de inserção (vira a tabela "respostas" no Supabase, Fase 4).
 * tentativa: 1 = resposta do bloco/simulado (é a que conta para o agendamento);
 *            2 = nova tentativa depois da dica 1; 3 = depois da dica 2;
 *            0 = classificação do tipo de erro (alternativa/correta nulas, tipo_erro preenchido).
 * bloco_id começa com "sim-" quando a resposta veio de um simulado.
 */
export interface Resposta {
  id: string;
  questao_id: string;
  alternativa: Letra | null;
  confianca: Confianca | null;
  correta: boolean | null;
  tentativa: number;
  tipo_erro: TipoErro | null;
  bloco_id: string;
  respondida_em: string;
}

export interface Config {
  dataProva: string; // AAAA-MM-DD
  pesos: Record<string, number>;
  updated_at: string;
}

export interface RegistroRedacao {
  id: string;
  edicao: string | null;
  tema: string;
  data: string; // AAAA-MM-DD
  nota: number | null;
  duracaoSeg: number | null;
  observacao: string;
  updated_at: string;
  removida?: boolean;
}

export interface Reporte {
  id: string;
  questao_id: string;
  texto: string;
  criado_em: string;
  resolvido: boolean;
  updated_at: string;
}
