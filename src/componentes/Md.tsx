import { useMemo } from 'react';
import { renderizar } from '../lib/markdown';

export function Md({ texto, inline = false, className = '' }: { texto: string; inline?: boolean; className?: string }) {
  const html = useMemo(() => renderizar(texto, inline), [texto, inline]);
  const Tag = inline ? 'span' : 'div';
  return <Tag className={`md ${className}`} dangerouslySetInnerHTML={{ __html: html }} />;
}
