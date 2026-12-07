import { useCallback, useEffect, useRef, useState } from 'react';
import { lerLocal, salvarLocal } from '../lib/db';

/**
 * Estado guardado só neste aparelho (IndexedDB, store "local"): bloco/simulado em andamento etc.
 * Retorna [valor, definir, carregado].
 */
export function usePersistente<T>(chave: string, inicial: T): [T, (v: T | ((a: T) => T)) => void, boolean] {
  const [valor, setValor] = useState<T>(inicial);
  const [carregado, setCarregado] = useState(false);
  const atual = useRef(valor);

  useEffect(() => {
    let vivo = true;
    lerLocal<T>(chave).then((v) => {
      if (!vivo) return;
      if (v !== undefined) { atual.current = v; setValor(v); }
      setCarregado(true);
    });
    return () => { vivo = false; };
  }, [chave]);

  const definir = useCallback((v: T | ((a: T) => T)) => {
    const novo = typeof v === 'function' ? (v as (a: T) => T)(atual.current) : v;
    atual.current = novo;
    setValor(novo);
    void salvarLocal(chave, novo ?? undefined);
  }, [chave]);

  return [valor, definir, carregado];
}
