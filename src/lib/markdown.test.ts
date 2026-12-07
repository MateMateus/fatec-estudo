import { describe, expect, it } from 'vitest';
import { renderizar } from './markdown';

describe('markdown + KaTeX', () => {
  it('renderiza fórmula e mantém cifrão escapado', () => {
    const h = renderizar('Custa R\\$ 10 e vale $x^2$.', true);
    expect(h).toContain('R$ 10');
    expect(h).toContain('katex');
  });
  it('não deixa o Markdown estragar a fórmula', () => {
    const h = renderizar('$a_1 * b_2 * c$');
    expect(h).not.toContain('<em>');
  });
  it('tabela GFM e imagem relativa', () => {
    const h = renderizar('| a | b |\n|---|---|\n| 1 | 2 |\n\n![fig](questoes/x/q1.webp)');
    expect(h).toContain('<table>');
    expect(h).toContain('src="/questoes/x/q1.webp"');
  });
});
