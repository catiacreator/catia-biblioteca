# Tabelas e RLS (Supabase → SQL Editor → New query → Run)

```sql
-- Compras: uma linha por pagamento confirmado pela Stripe
create table public.compras (
  id uuid primary key default gen_random_uuid(),
  email text not null,
  produto text not null,              -- ex.: 'all-in', 'maquina-de-conteudo'
  stripe_session_id text unique not null,
  stripe_payment_intent text,
  valor_cent integer,
  estado text not null default 'pago', -- 'pago' ou 'reembolsado'
  criado_em timestamptz not null default now()
);
create index on public.compras (lower(email));
alter table public.compras enable row level security;

-- A aluna só vê as compras do próprio email
create policy "ver as minhas compras" on public.compras
  for select to authenticated
  using (lower(email) = lower(auth.jwt() ->> 'email'));

-- Progresso: que aulas cada aluna concluiu
create table public.progresso (
  user_id uuid not null references auth.users on delete cascade,
  aula text not null,
  concluida_em timestamptz not null default now(),
  primary key (user_id, aula)
);
alter table public.progresso enable row level security;
create policy "o meu progresso" on public.progresso
  for all to authenticated
  using (user_id = auth.uid()) with check (user_id = auth.uid());
```
