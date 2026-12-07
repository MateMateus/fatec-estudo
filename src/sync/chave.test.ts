import { describe, expect, it } from 'vitest';
import { chaveProibida } from './supabase';

const jwt = (role: string) => `eyJhbGciOiJIUzI1NiJ9.${btoa(JSON.stringify({ role, iss: 'supabase' })).replace(/=+$/, '')}.assinatura`;

describe('chave do Supabase no navegador', () => {
  it('aceita a chave pública (anon / publishable)', () => {
    expect(chaveProibida(jwt('anon'))).toBe(false);
    expect(chaveProibida('sb_publishable_abc123')).toBe(false);
  });
  it('recusa a service_role / secret', () => {
    expect(chaveProibida(jwt('service_role'))).toBe(true);
    expect(chaveProibida('sb_secret_abc123')).toBe(true);
  });
});
