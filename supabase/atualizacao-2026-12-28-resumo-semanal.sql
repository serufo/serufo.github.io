-- Atualização de 28/12/2026: inscrições do resumo semanal guardadas no banco do site.
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- Rode ANTES de publicar o site que liga o formulário ao banco.
--
-- O que muda:
-- - Quem preenche o formulário do resumo semanal (sem precisar de conta) fica guardado aqui.
-- - Ninguém lê essa lista pelo site: nem visitantes, nem quem tem conta. Só a conta
--   moderadora (a sua) exporta, pela função exportar_resumo(), ou você no painel.
-- - Limites contra abuso: no máximo 5 inscrições por hora vindas do mesmo endereço de
--   internet e 60 por hora no site todo. O endereço de internet não é guardado: fica só
--   um código que muda todo dia e é apagado depois de 24 horas.
-- - Quem cancela é apagado na hora (a página de privacidade promete até 30 dias).

-- ---------- Tabela (fechada para o site) ----------
create table if not exists public.inscricoes_resumo (
  id bigint generated always as identity primary key,
  email text not null check (char_length(email) <= 254),
  nome text check (nome is null or char_length(nome) <= 80),
  origem text check (origem is null or char_length(origem) <= 80),
  idioma text check (idioma is null or idioma in ('pt', 'en', 'es', 'it')),
  consentimento_em timestamptz not null default now(),
  criado_em timestamptz not null default now(),
  token_cancelar uuid not null default gen_random_uuid(),
  ip_dia text
);
create unique index if not exists inscricoes_resumo_email_un on public.inscricoes_resumo (lower(email));
create index if not exists inscricoes_resumo_ip on public.inscricoes_resumo (ip_dia, criado_em);
alter table public.inscricoes_resumo enable row level security;
-- Sem nenhuma regra (policy) de leitura ou escrita: o site só chega aqui pelas funções abaixo.
revoke all on public.inscricoes_resumo from anon, authenticated;

-- ---------- Inscrever (qualquer visitante, sem conta) ----------
create or replace function public.inscrever_resumo(
  p_email text, p_nome text default null, p_origem text default null,
  p_idioma text default null, p_consentimento boolean default false)
returns text
language plpgsql security definer set search_path = public as $$
declare
  v_email text := lower(btrim(coalesce(p_email, '')));
  v_nome text := nullif(left(btrim(coalesce(p_nome, '')), 80), '');
  v_origem text := nullif(left(btrim(coalesce(p_origem, '')), 80), '');
  v_idioma text := case when p_idioma in ('pt', 'en', 'es', 'it') then p_idioma else 'pt' end;
  v_ip text := '';
  v_ip_dia text;
begin
  if not coalesce(p_consentimento, false) then return 'sem_consentimento'; end if;
  if char_length(v_email) > 254 or v_email !~ '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$' then
    return 'email_invalido';
  end if;

  -- limpeza: código do endereço de internet some depois de 24 horas
  update public.inscricoes_resumo set ip_dia = null
   where ip_dia is not null and criado_em < now() - interval '24 hours';

  begin
    v_ip := btrim(split_part(coalesce(current_setting('request.headers', true)::json ->> 'x-forwarded-for', ''), ',', 1));
  exception when others then v_ip := '';
  end;
  v_ip_dia := case when v_ip <> '' then md5(v_ip || ':' || current_date::text) end;

  if v_ip_dia is not null and (select count(*) from public.inscricoes_resumo
       where ip_dia = v_ip_dia and criado_em > now() - interval '1 hour') >= 5 then
    return 'limite';
  end if;
  if (select count(*) from public.inscricoes_resumo where criado_em > now() - interval '1 hour') >= 60 then
    return 'limite';
  end if;

  insert into public.inscricoes_resumo (email, nome, origem, idioma, ip_dia)
  values (v_email, v_nome, v_origem, v_idioma, v_ip_dia)
  on conflict (lower(email)) do update
     set nome = coalesce(public.inscricoes_resumo.nome, excluded.nome),
         consentimento_em = now();
  -- mesma resposta para e-mail novo ou repetido: o site não revela quem já está na lista
  return 'ok';
end $$;
revoke all on function public.inscrever_resumo(text, text, text, text, boolean) from public;
grant execute on function public.inscrever_resumo(text, text, text, text, boolean) to anon, authenticated;

-- ---------- Cancelar (pelo link com o código de cada inscrito) ----------
create or replace function public.cancelar_resumo(p_token uuid) returns text
language plpgsql security definer set search_path = public as $$
begin
  delete from public.inscricoes_resumo where token_cancelar = p_token;
  return 'ok';
end $$;
revoke all on function public.cancelar_resumo(uuid) from public;
grant execute on function public.cancelar_resumo(uuid) to anon, authenticated;

-- ---------- Exportar (só a conta moderadora) ----------
create or replace function public.exportar_resumo()
returns table (email text, nome text, idioma text, origem text, inscrito_em timestamptz, token_cancelar uuid)
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.eh_moderador() then raise exception 'só a conta moderadora exporta a lista'; end if;
  return query select i.email, i.nome, i.idioma, i.origem, i.consentimento_em, i.token_cancelar
                 from public.inscricoes_resumo i order by i.criado_em;
end $$;
revoke all on function public.exportar_resumo() from public;
grant execute on function public.exportar_resumo() to authenticated;

-- ---------- Para você, no painel ----------
-- Ver a lista:            select email, nome, idioma, origem, consentimento_em from inscricoes_resumo order by criado_em;
-- Quantos inscritos:      select count(*) from inscricoes_resumo;
-- Tirar alguém que pediu: delete from inscricoes_resumo where lower(email) = lower('EMAIL');
-- Link de cancelamento de cada um: https://serufo.github.io/resumo/cancelar.html?t=<token_cancelar>
