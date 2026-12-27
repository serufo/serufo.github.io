-- =====================================================================
-- Atualização de 27/12/2026: tela de moderação no site + correção do upsert de perfis.
-- Cole no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- =====================================================================
grant update (id, apelido, aviso_email, aviso_push) on public.perfis to authenticated;

-- ---------- Moderação pelo site (serufo.github.io/moderacao/) ----------
-- Só quem tem moderador = true consegue usar estas funções.
create or replace function public.moderacao_comentarios(p_filtro text default 'pendentes')
returns table (id bigint, pagina text, texto text, status text, motivo text, criado_em timestamptz,
               autor uuid, apelido text, autor_banido boolean, denuncias int)
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.eh_moderador() then raise exception 'Só moderadores podem ver esta lista.'; end if;
  return query
    select c.id, c.pagina, c.texto, c.status, c.motivo, c.criado_em, c.user_id, f.apelido, f.banido,
           (select count(*)::int from public.denuncias d where d.comentario_id = c.id)
      from public.comentarios c join public.perfis f on f.id = c.user_id
     where case p_filtro
             when 'pendentes'   then c.status = 'pendente'
             when 'denunciados' then exists (select 1 from public.denuncias d where d.comentario_id = c.id)
             when 'ocultos'     then c.status = 'oculto'
             when 'publicados'  then c.status = 'publicado'
             else false end
     order by c.criado_em desc
     limit 200;
end $$;

create or replace function public.moderar_comentario(p_id bigint, p_status text) returns text
language plpgsql security definer set search_path = public as $$
begin
  if not public.eh_moderador() then raise exception 'Só moderadores podem moderar.'; end if;
  if p_status not in ('publicado', 'oculto', 'apagar') then raise exception 'Ação inválida.'; end if;
  if p_status = 'apagar' then
    delete from public.comentarios where id = p_id;
  else
    update public.comentarios set status = p_status, motivo = 'moderação' where id = p_id;
    if p_status = 'publicado' then delete from public.denuncias where comentario_id = p_id; end if;
  end if;
  return p_status;
end $$;

create or replace function public.moderacao_perfis_bloqueados()
returns table (id uuid, apelido text, criado_em timestamptz, comentarios int)
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.eh_moderador() then raise exception 'Só moderadores podem ver esta lista.'; end if;
  return query select f.id, f.apelido, f.criado_em, (select count(*)::int from public.comentarios c where c.user_id = f.id)
    from public.perfis f where f.banido order by f.apelido;
end $$;

create or replace function public.bloquear_perfil(p_id uuid, p_bloquear boolean) returns boolean
language plpgsql security definer set search_path = public as $$
begin
  if not public.eh_moderador() then raise exception 'Só moderadores podem bloquear.'; end if;
  if p_id = auth.uid() then raise exception 'Você não pode bloquear a si mesmo.'; end if;
  if exists (select 1 from public.perfis where id = p_id and moderador) then raise exception 'Não dá para bloquear outro moderador.'; end if;
  update public.perfis set banido = p_bloquear where id = p_id;
  -- ao bloquear, os comentários da pessoa saem do ar
  if p_bloquear then update public.comentarios set status = 'oculto', motivo = 'autor bloqueado' where user_id = p_id and status <> 'oculto'; end if;
  return p_bloquear;
end $$;

revoke all on function public.moderacao_comentarios(text), public.moderar_comentario(bigint, text),
  public.moderacao_perfis_bloqueados(), public.bloquear_perfil(uuid, boolean) from public, anon;
grant execute on function public.moderacao_comentarios(text), public.moderar_comentario(bigint, text),
  public.moderacao_perfis_bloqueados(), public.bloquear_perfil(uuid, boolean), public.eh_moderador() to authenticated;

-- Para virar moderador (troque pelo seu e-mail de login):
--   update public.perfis set moderador = true where id = (select id from auth.users where email = 'SEU_EMAIL');
