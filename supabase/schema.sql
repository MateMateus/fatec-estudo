-- Estudo Fatec — tabelas, segurança (RLS) e regras de sincronização.
-- Rode este arquivo inteiro no Supabase: SQL Editor → New query → colar → Run.
-- Pode rodar de novo sem problema (é idempotente).

-- ---------------------------------------------------------------------------
-- Respostas: registro SÓ DE INSERÇÃO. O estado de cada questão é recalculado no app.
-- ---------------------------------------------------------------------------
create table if not exists public.respostas (
  id            uuid primary key,                        -- gerado no aparelho
  user_id       uuid not null default auth.uid() references auth.users (id) on delete cascade,
  questao_id    text not null,
  alternativa   text check (alternativa in ('A','B','C','D','E')),
  confianca     text check (confianca in ('certeza','duvida','chutei')),
  correta       boolean,
  tentativa     smallint not null check (tentativa between 0 and 3),
  tipo_erro     text check (tipo_erro in ('conteudo','interpretacao','conta','distracao')),
  bloco_id      text not null,
  respondida_em timestamptz not null,
  servidor_em   timestamptz not null default now()      -- quando o servidor recebeu (cursor do download)
);
create index if not exists respostas_user_servidor on public.respostas (user_id, servidor_em);

-- ---------------------------------------------------------------------------
-- Configuração: uma linha por usuário; vence a mais recente (updated_at).
-- ---------------------------------------------------------------------------
create table if not exists public.config (
  user_id     uuid primary key default auth.uid() references auth.users (id) on delete cascade,
  data_prova  date not null,
  pesos       jsonb not null default '{}'::jsonb,
  updated_at  timestamptz not null,
  servidor_em timestamptz not null default now()
);

-- ---------------------------------------------------------------------------
-- Redações registradas e reportes de erro: por id; vence o updated_at mais recente.
-- ---------------------------------------------------------------------------
create table if not exists public.redacoes (
  id          uuid primary key,
  user_id     uuid not null default auth.uid() references auth.users (id) on delete cascade,
  edicao      text,
  tema        text not null,
  data        date not null,
  nota        numeric,
  duracao_seg integer,
  observacao  text not null default '',
  removida    boolean not null default false,
  updated_at  timestamptz not null,
  servidor_em timestamptz not null default now()
);
create index if not exists redacoes_user_servidor on public.redacoes (user_id, servidor_em);

create table if not exists public.reportes (
  id          uuid primary key,
  user_id     uuid not null default auth.uid() references auth.users (id) on delete cascade,
  questao_id  text not null,
  texto       text not null default '',
  criado_em   timestamptz not null,
  resolvido   boolean not null default false,
  updated_at  timestamptz not null,
  servidor_em timestamptz not null default now()
);
create index if not exists reportes_user_servidor on public.reportes (user_id, servidor_em);

-- ---------------------------------------------------------------------------
-- Gatilho: numa atualização, só aceita a versão mais nova e marca a hora do servidor.
-- (Assim dois aparelhos que gravam fora de ordem nunca voltam para um valor antigo.)
-- ---------------------------------------------------------------------------
create or replace function public.manter_mais_recente() returns trigger
language plpgsql set search_path = '' as $$
begin
  if new.user_id is distinct from old.user_id then
    raise exception 'user_id não pode mudar';
  end if;
  if new.updated_at < old.updated_at then
    return old;                       -- versão antiga: ignora
  end if;
  new.servidor_em := now();
  return new;
end $$;

drop trigger if exists config_mais_recente on public.config;
create trigger config_mais_recente before update on public.config
  for each row execute function public.manter_mais_recente();
drop trigger if exists redacoes_mais_recente on public.redacoes;
create trigger redacoes_mais_recente before update on public.redacoes
  for each row execute function public.manter_mais_recente();
drop trigger if exists reportes_mais_recente on public.reportes;
create trigger reportes_mais_recente before update on public.reportes
  for each row execute function public.manter_mais_recente();

-- O servidor é quem define servidor_em também na inserção.
create or replace function public.marcar_servidor() returns trigger
language plpgsql set search_path = '' as $$
begin
  new.servidor_em := now();
  return new;
end $$;
drop trigger if exists respostas_servidor on public.respostas;
create trigger respostas_servidor before insert on public.respostas
  for each row execute function public.marcar_servidor();
drop trigger if exists config_servidor on public.config;
create trigger config_servidor before insert on public.config
  for each row execute function public.marcar_servidor();
drop trigger if exists redacoes_servidor on public.redacoes;
create trigger redacoes_servidor before insert on public.redacoes
  for each row execute function public.marcar_servidor();
drop trigger if exists reportes_servidor on public.reportes;
create trigger reportes_servidor before insert on public.reportes
  for each row execute function public.marcar_servidor();

-- ---------------------------------------------------------------------------
-- Segurança: RLS ligado em TODAS as tabelas; cada um só vê e grava o que é seu.
-- Sem políticas para o papel "anon": quem não fez login não lê nem grava nada.
-- ---------------------------------------------------------------------------
alter table public.respostas enable row level security;
alter table public.config    enable row level security;
alter table public.redacoes  enable row level security;
alter table public.reportes  enable row level security;

drop policy if exists "respostas_select" on public.respostas;
create policy "respostas_select" on public.respostas for select to authenticated
  using (user_id = (select auth.uid()));
drop policy if exists "respostas_insert" on public.respostas;
create policy "respostas_insert" on public.respostas for insert to authenticated
  with check (user_id = (select auth.uid()));
-- Respostas: sem UPDATE e sem DELETE (registro só de inserção).

drop policy if exists "config_select" on public.config;
create policy "config_select" on public.config for select to authenticated
  using (user_id = (select auth.uid()));
drop policy if exists "config_insert" on public.config;
create policy "config_insert" on public.config for insert to authenticated
  with check (user_id = (select auth.uid()));
drop policy if exists "config_update" on public.config;
create policy "config_update" on public.config for update to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

drop policy if exists "redacoes_select" on public.redacoes;
create policy "redacoes_select" on public.redacoes for select to authenticated
  using (user_id = (select auth.uid()));
drop policy if exists "redacoes_insert" on public.redacoes;
create policy "redacoes_insert" on public.redacoes for insert to authenticated
  with check (user_id = (select auth.uid()));
drop policy if exists "redacoes_update" on public.redacoes;
create policy "redacoes_update" on public.redacoes for update to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

drop policy if exists "reportes_select" on public.reportes;
create policy "reportes_select" on public.reportes for select to authenticated
  using (user_id = (select auth.uid()));
drop policy if exists "reportes_insert" on public.reportes;
create policy "reportes_insert" on public.reportes for insert to authenticated
  with check (user_id = (select auth.uid()));
drop policy if exists "reportes_update" on public.reportes;
create policy "reportes_update" on public.reportes for update to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Privilégios mínimos: anon não acessa nada; authenticated só o necessário (a RLS filtra as linhas).
revoke all on public.respostas, public.config, public.redacoes, public.reportes from anon;
revoke all on public.respostas, public.config, public.redacoes, public.reportes from authenticated;
grant select, insert         on public.respostas to authenticated;
grant select, insert, update on public.config, public.redacoes, public.reportes to authenticated;
