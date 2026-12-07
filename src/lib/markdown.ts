import katex from 'katex';
import { marked } from 'marked';

marked.setOptions({ gfm: true, breaks: false });

/**
 * Markdown do banco → HTML. Fórmulas $…$ e $$…$$ são separadas antes (para o Markdown não mexer nelas)
 * e renderizadas com KaTeX; "\$" é cifrão comum (R\$ 10). Imagens relativas viram caminhos da raiz.
 */
export function renderizar(texto: string, inline = false): string {
  const formulas: string[] = [];
  const guardar = (tex: string, display: boolean) => {
    formulas.push(katex.renderToString(tex, { displayMode: display, throwOnError: false, strict: false }));
    return `@@F${formulas.length - 1}@@`;
  };
  let s = texto.replace(/\\\$/g, '@@CIFRAO@@');
  s = s.replace(/\$\$([\s\S]+?)\$\$/g, (_, t: string) => guardar(t, true));
  s = s.replace(/\$([^$\n]+?)\$/g, (_, t: string) => guardar(t, false));
  let html = inline ? (marked.parseInline(s) as string) : (marked.parse(s) as string);
  html = html
    .replace(/@@F(\d+)@@/g, (_, i: string) => formulas[Number(i)])
    .replace(/@@CIFRAO@@/g, '$')
    .replace(/(<img[^>]*?src=")(?!https?:|\/|data:)([^"]+)"/g, '$1/$2"')
    .replace(/<img /g, '<img loading="lazy" ');
  return html;
}
