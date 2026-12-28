-- Atualização de 28/12/2026: histórico dos avisos enviados pela tela de moderação.
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- Depois publique de novo a função enviar-aviso (o código novo está em supabase/functions/enviar-aviso/index.ts).

-- ---------- Avisos enviados pela tela de moderação ----------
-- A função enviar-aviso grava aqui (com a chave de serviço); só moderadores leem.
create table if not exists public.avisos_enviados (
  id bigint generated always as identity primary key,
  criado_em timestamptz not null default now(),
  por uuid references public.perfis (id) on delete set null,
  modo text not null,
  titulo text not null,
  texto text not null,
  url text,
  tema text,
  enviados int not null default 0,
  removidos int not null default 0,
  falhas int not null default 0
);
alter table public.avisos_enviados enable row level security;
drop policy if exists "avisos: moderadores leem" on public.avisos_enviados;
create policy "avisos: moderadores leem" on public.avisos_enviados for select to authenticated using (public.eh_moderador());
revoke insert, update, delete on public.avisos_enviados from anon, authenticated;
grant select on public.avisos_enviados to authenticated;
