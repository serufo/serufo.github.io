-- =====================================================================
-- serufo.github.io · banco de dados do site (Supabase / Postgres)
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar de novo
-- sem perder dados (usa "if not exists" e "create or replace").
-- Guarda: perfis (apelido e avisos), partidas do modo arcade, curtidas,
-- comentários, denúncias e inscrições de notificação push.
-- E-mail de quem entra fica só no Supabase Auth: nada aqui o mostra.
-- =====================================================================

-- ---------- Perfis ----------
create table if not exists public.perfis (
  id uuid primary key references auth.users (id) on delete cascade,
  apelido text unique check (char_length(apelido) between 3 and 20 and apelido ~ '^[A-Za-zÀ-ÿ0-9 _.-]+$'),
  aviso_email boolean not null default false,
  aviso_push boolean not null default false,
  moderador boolean not null default false,
  banido boolean not null default false,
  -- foto do login (Google/GitHub), só de quem marcou "Mostrar a foto"; vazia para os demais
  foto text check (foto is null or (char_length(foto) <= 600 and foto ~ '^https://(lh3\.googleusercontent\.com|avatars\.githubusercontent\.com)/[A-Za-z0-9/_=.?&%:+~-]+$')),
  criado_em timestamptz not null default now()
);
alter table public.perfis enable row level security;
drop policy if exists "perfil: ler o seu" on public.perfis;
create policy "perfil: ler o seu" on public.perfis for select to authenticated using (id = auth.uid());
drop policy if exists "perfil: criar o seu" on public.perfis;
create policy "perfil: criar o seu" on public.perfis for insert to authenticated with check (id = auth.uid());
drop policy if exists "perfil: mudar o seu" on public.perfis;
create policy "perfil: mudar o seu" on public.perfis for update to authenticated using (id = auth.uid()) with check (id = auth.uid());
drop policy if exists "perfil: apagar o seu" on public.perfis;
create policy "perfil: apagar o seu" on public.perfis for delete to authenticated using (id = auth.uid());
-- A pessoa só mexe no apelido e nos avisos; moderador e banido ficam com você.
revoke insert, update on public.perfis from anon, authenticated;
grant select, delete on public.perfis to authenticated;
grant insert (id, apelido, aviso_email, aviso_push, foto) on public.perfis to authenticated;
-- id entra no update porque o upsert do site (PostgREST) repete o id; a regra acima impede trocar por outro
grant update (id, apelido, aviso_email, aviso_push, foto) on public.perfis to authenticated;

create or replace function public.eh_moderador() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select moderador from public.perfis where id = auth.uid()), false);
$$;

-- ---------- Modo arcade ----------
-- (a view mural_arcade vem depois da função; ela não mostra id nem e-mail)
create table if not exists public.partidas (
  id bigint generated always as identity primary key,
  user_id uuid not null references public.perfis (id) on delete cascade,
  jogo text not null,
  semana int not null,
  pontos int not null,
  duracao_s int not null,
  focos int not null default 0,
  mosquitos int not null default 0,
  versao text,
  suspeita boolean not null default false,
  motivo text,
  criado_em timestamptz not null default now(),
  rodada uuid,                                        -- a mesma partida do arcade, gravada ao fim de cada semana
  atualizada_em timestamptz not null default now()
);
create unique index if not exists partidas_rodada_unica on public.partidas (user_id, rodada) where rodada is not null;
create index if not exists partidas_mural on public.partidas (jogo, semana desc, pontos desc) where not suspeita;
create index if not exists partidas_usuario on public.partidas (user_id, criado_em desc);
alter table public.partidas enable row level security;
drop policy if exists "partidas: ler as suas" on public.partidas;
create policy "partidas: ler as suas" on public.partidas for select to authenticated using (user_id = auth.uid());
revoke insert, update, delete on public.partidas from anon, authenticated;

-- Mesmas fórmulas do jogo (praticas/patrulha-antidengue.js, confArcade).
create or replace function public.arcade_enchentes(n int) returns int language sql immutable as $$
  select round(least(30, 6 + 2.2 * power(n - 1, 0.85)) + greatest(0, n - 40) * 0.25)::int $$;
create or replace function public.arcade_intervalo(n int) returns numeric language sql immutable as $$
  select 2.4 + 5.6 * exp(-(n - 1) / 9.0) $$;
create or replace function public.arcade_tempo(n int) returns numeric language sql immutable as $$
  select 75 + least(30, 2 * (n - 1)) $$;
-- Uma semana vencida dura pelo menos até a última chuva (5,4 s + 1 intervalo por enchente depois da 3ª).
create or replace function public.arcade_min_semana(n int) returns numeric language sql immutable as $$
  select 5.4 + greatest(0, public.arcade_enchentes(n) - 3) * public.arcade_intervalo(n) $$;
-- Teto de pontos de uma semana, com folga de 30%.
create or replace function public.teto_semana(n int) returns numeric language sql immutable as $$
  select (public.arcade_enchentes(n) * 60     -- focos
          + 80 * 10                           -- mosquitos
          + 100 + 3 * public.arcade_tempo(n)  -- semana limpa
          + 100                               -- sem picadas
         ) * (1 + 0.1 * (n - 1)) * 1.3 $$;

-- Patrulha Antidengue 2 (praticas/patrulha-antidengue-2.js, confArcade). Mapa com 105 focos.
create or replace function public.arcade2_enchentes(n int) returns int language sql immutable as $$
  select least(48, round(least(36, 7 + 3.2 * power(n - 1, 0.85)) + greatest(0, n - 40) * 0.25))::int $$;
create or replace function public.arcade2_tempo(n int) returns numeric language sql immutable as $$
  select 100 + least(40, 2.5 * (n - 1)) $$;
create or replace function public.arcade2_min_semana(n int) returns numeric language sql immutable as $$
  select least(public.arcade2_tempo(n), 5.4 + greatest(0, public.arcade2_enchentes(n) - 3) * (2.6 + 4.9 * exp(-(n - 1) / 9.0))) $$;
-- mosquitos possíveis numa semana: sobra da anterior + chegada + vizinhos + criadouros
create or replace function public.arcade2_mosquitos(n int) returns numeric language sql immutable as $$
  select 40 + least(14, 2 + floor(0.7 * (n - 1))) + case when n > 3 then floor(public.arcade2_tempo(n) / 2) + 1 else 0 end
         + 105 + public.arcade2_enchentes(n) + ceil(12 * public.arcade2_tempo(n) / (0.85 * (3.2 + 3.3 * exp(-(n - 1) / 10.0)))) $$;
create or replace function public.arcade2_teto(n int) returns numeric language sql immutable as $$
  select (60 * public.arcade2_enchentes(n) + 10 * public.arcade2_mosquitos(n)
          + 100 + 3 * (public.arcade2_tempo(n) - public.arcade2_min_semana(n)) + 100) * (1 + 0.1 * (n - 1)) * 1.3 $$;

-- Patrulha Antidengue 3 (jogo 3D, confArcade): meta de focos e limite de mosquitos por semana.
create or replace function public.arcade3_meta(n int) returns int language sql immutable as $$
  select least(16, 4 + floor(1.25 * (n - 1)))::int $$;
create or replace function public.arcade3_tempo(n int) returns numeric language sql immutable as $$
  select 96 + 6 * public.arcade3_meta(n) + 1 $$;
create or replace function public.arcade3_min_semana(n int) returns numeric language sql immutable as $$
  select greatest(0.75, 0.85 * (public.arcade3_meta(n) - 4)) $$;
create or replace function public.arcade3_mosquitos(n int) returns int language sql immutable as $$
  select 3 * least(14, 4 + floor(0.8 * (n - 1)))::int $$;
create or replace function public.arcade3_teto(n int) returns numeric language sql immutable as $$
  select ((1 + 0.1 * (n - 1)) * (1250 * (public.arcade3_meta(n) + 4) + 100 * public.arcade3_mosquitos(n) + 5 * (96 + 6 * public.arcade3_meta(n)) + 250)
          + 0.5 * (public.arcade3_meta(n) + public.arcade3_mosquitos(n) + 5)) * 1.3 $$;

drop function if exists public.registrar_partida(text, int, int, int, int, int, text);
create or replace function public.registrar_partida(
  p_jogo text, p_semana int, p_pontos int, p_duracao int,
  p_focos int default 0, p_mosquitos int default 0, p_versao text default null,
  p_rodada uuid default null
) returns json
language plpgsql security definer set search_path = public as $$
declare
  uid uuid := auth.uid();
  perfil public.perfis%rowtype;
  ultima timestamptz;
  hoje int;
  teto numeric := 0;
  dmin numeric := 0;
  dmax numeric := 0;
  mmax numeric := 0;
  i int;
  motivo text := null;
  posicao int;
  antiga public.partidas%rowtype;
  v_motivo text;
begin
  if uid is null then raise exception 'Entre para gravar no mural.'; end if;
  select * into perfil from public.perfis where id = uid;
  if not found or perfil.apelido is null then raise exception 'Escolha um apelido antes de gravar.'; end if;
  if perfil.banido then raise exception 'Conta bloqueada no mural.'; end if;
  if p_jogo not in ('patrulha-antidengue', 'patrulha-antidengue-2', 'patrulha-antidengue-3') then raise exception 'Jogo desconhecido.'; end if;
  if p_semana < 1 or p_semana > 2000 or p_pontos < 0 or p_duracao < 1 then raise exception 'Partida inválida.'; end if;

  -- a mesma partida do arcade é gravada ao fim de cada semana: atualiza a linha dela em vez de criar outra
  if p_rodada is not null then
    select * into antiga from public.partidas where user_id = uid and rodada = p_rodada and jogo = p_jogo;
  end if;
  if antiga.id is not null then
    -- só avança: semana maior, ou a mesma semana com mais pontos
    if p_semana < antiga.semana or (p_semana = antiga.semana and p_pontos <= antiga.pontos) then
      p_semana := antiga.semana; p_pontos := antiga.pontos; p_duracao := greatest(antiga.duracao_s, p_duracao);
      p_focos := antiga.focos; p_mosquitos := antiga.mosquitos;
    end if;
  else
    select max(criado_em) into ultima from public.partidas where user_id = uid;
    if ultima is not null and ultima > now() - interval '20 seconds' then raise exception 'Espere alguns segundos para gravar outra partida.'; end if;
    select count(*) into hoje from public.partidas where user_id = uid and criado_em > now() - interval '1 day';
    if hoje >= 150 then raise exception 'Limite de partidas por dia atingido.'; end if;
  end if;

  -- cada jogo tem as suas fórmulas (as mesmas do código do jogo)
  for i in 1..p_semana loop
    if p_jogo = 'patrulha-antidengue-2' then
      teto := teto + public.arcade2_teto(i); dmax := dmax + public.arcade2_tempo(i); mmax := mmax + public.arcade2_mosquitos(i);
      if i < p_semana then dmin := dmin + public.arcade2_min_semana(i); end if;
    elsif p_jogo = 'patrulha-antidengue-3' then
      teto := teto + public.arcade3_teto(i); dmax := dmax + public.arcade3_tempo(i); mmax := mmax + public.arcade3_mosquitos(i);
      if i < p_semana then dmin := dmin + public.arcade3_min_semana(i); end if;
    else
      teto := teto + public.teto_semana(i); dmax := dmax + public.arcade_tempo(i); mmax := mmax + 150;
      if i < p_semana then dmin := dmin + public.arcade_min_semana(i); end if;
    end if;
  end loop;
  if p_pontos > teto then motivo := 'pontos acima do possível'; end if;
  if p_duracao < dmin * 0.9 then motivo := coalesce(motivo, 'rápido demais para tantas semanas'); end if;
  if p_duracao > dmax * 1.1 + 30 then motivo := coalesce(motivo, 'tempo maior que o das semanas'); end if;
  if p_mosquitos > mmax then motivo := coalesce(motivo, 'mosquitos demais'); end if;

  v_motivo := motivo;
  if antiga.id is not null and v_motivo is not null and not antiga.suspeita then
    null;  -- semana nova fora das regras: mantém a última semana válida no mural
  elsif antiga.id is not null then
    update public.partidas set semana = p_semana, pontos = p_pontos, duracao_s = p_duracao, focos = p_focos, mosquitos = p_mosquitos,
           versao = left(p_versao, 20), suspeita = v_motivo is not null, motivo = v_motivo, atualizada_em = now()
     where id = antiga.id;
  else
    insert into public.partidas (user_id, jogo, semana, pontos, duracao_s, focos, mosquitos, versao, suspeita, motivo, rodada)
    values (uid, p_jogo, p_semana, p_pontos, p_duracao, p_focos, p_mosquitos, left(p_versao, 20), motivo is not null, motivo, p_rodada);
  end if;

  select count(*) + 1 into posicao from (
    select distinct on (p.user_id) p.user_id, p.semana, p.pontos
      from public.partidas p join public.perfis f on f.id = p.user_id
     where p.jogo = p_jogo and not p.suspeita and not f.banido and p.user_id <> uid
     order by p.user_id, p.semana desc, p.pontos desc) m
   where m.semana > p_semana or (m.semana = p_semana and m.pontos > p_pontos);
  return json_build_object('gravada', true, 'no_mural', motivo is null, 'posicao', case when motivo is null then posicao end);
end $$;
revoke all on function public.registrar_partida from public, anon;
grant execute on function public.registrar_partida to authenticated;

-- Mural público: a melhor partida de cada pessoa (quem foi mais longe, depois pontos).
create or replace view public.mural_arcade as
  select jogo, apelido, semana, pontos, criado_em, foto from (
    select distinct on (p.jogo, p.user_id)
           p.jogo, f.apelido, p.semana, p.pontos, p.criado_em, f.foto
      from public.partidas p join public.perfis f on f.id = p.user_id
     where not p.suspeita and not f.banido and f.apelido is not null
     order by p.jogo, p.user_id, p.semana desc, p.pontos desc, p.criado_em) melhores;
grant select on public.mural_arcade to anon, authenticated;

-- ---------- Curtidas ----------
create table if not exists public.curtidas (
  pagina text not null check (char_length(pagina) <= 200 and pagina ~ '^[a-z0-9/_.-]+$'),
  user_id uuid not null default auth.uid() references public.perfis (id) on delete cascade,
  criado_em timestamptz not null default now(),
  primary key (pagina, user_id)
);
alter table public.curtidas enable row level security;
drop policy if exists "curtidas: ver as suas" on public.curtidas;
create policy "curtidas: ver as suas" on public.curtidas for select to authenticated using (user_id = auth.uid());
drop policy if exists "curtidas: curtir" on public.curtidas;
create policy "curtidas: curtir" on public.curtidas for insert to authenticated
  with check (user_id = auth.uid() and not exists (select 1 from public.perfis where id = auth.uid() and banido));
drop policy if exists "curtidas: descurtir" on public.curtidas;
create policy "curtidas: descurtir" on public.curtidas for delete to authenticated using (user_id = auth.uid());
grant select, insert (pagina), delete on public.curtidas to authenticated;

create or replace view public.curtidas_total as
  select pagina, count(*)::int as total from public.curtidas group by pagina;
grant select on public.curtidas_total to anon, authenticated;

-- ---------- Comentários ----------
create table if not exists public.comentarios (
  id bigint generated always as identity primary key,
  pagina text not null check (char_length(pagina) <= 200 and pagina ~ '^[a-z0-9/_.-]+$'),
  user_id uuid not null references public.perfis (id) on delete cascade,
  texto text not null check (char_length(texto) between 2 and 1000),
  status text not null default 'pendente' check (status in ('publicado', 'pendente', 'oculto')),
  motivo text,
  criado_em timestamptz not null default now()
);
create index if not exists comentarios_pagina on public.comentarios (pagina, criado_em);
alter table public.comentarios enable row level security;
drop policy if exists "comentarios: ver os seus e moderar" on public.comentarios;
create policy "comentarios: ver os seus e moderar" on public.comentarios for select to authenticated
  using (user_id = auth.uid() or public.eh_moderador());
drop policy if exists "comentarios: apagar o seu" on public.comentarios;
create policy "comentarios: apagar o seu" on public.comentarios for delete to authenticated
  using (user_id = auth.uid() or public.eh_moderador());
drop policy if exists "comentarios: moderar" on public.comentarios;
create policy "comentarios: moderar" on public.comentarios for update to authenticated
  using (public.eh_moderador()) with check (public.eh_moderador());
revoke insert, update on public.comentarios from anon, authenticated;
grant select, delete on public.comentarios to authenticated;
grant update (status, motivo) on public.comentarios to authenticated;

create or replace function public.comentar(p_pagina text, p_texto text) returns json
language plpgsql security definer set search_path = public as $$
declare
  uid uuid := auth.uid();
  perfil public.perfis%rowtype;
  t text := btrim(p_texto);
  st text := 'publicado';
  mot text := null;
  novo_id bigint;
begin
  if uid is null then raise exception 'Entre para comentar.'; end if;
  select * into perfil from public.perfis where id = uid;
  if not found or perfil.apelido is null then raise exception 'Escolha um apelido antes de comentar.'; end if;
  if perfil.banido then raise exception 'Conta bloqueada para comentários.'; end if;
  if char_length(t) < 2 or char_length(t) > 1000 then raise exception 'O comentário precisa ter de 2 a 1000 caracteres.'; end if;
  if exists (select 1 from public.comentarios where user_id = uid and criado_em > now() - interval '30 seconds') then
    raise exception 'Espere um pouco antes de comentar de novo.'; end if;
  if (select count(*) from public.comentarios where user_id = uid and criado_em > now() - interval '1 day') >= 20 then
    raise exception 'Limite de comentários por dia atingido.'; end if;
  -- primeira vez, links ou e-mails/telefones vão para a sua aprovação
  if not exists (select 1 from public.comentarios where user_id = uid and status = 'publicado') then
    st := 'pendente'; mot := 'primeiro comentário';
  end if;
  if t ~* '(https?://|www\.|\.com\b|\.com\.br\b|@[a-z0-9-]+\.[a-z])' or t ~ '\d{4,}[ -]?\d{4}' then
    st := 'pendente'; mot := 'link ou contato';
  end if;
  insert into public.comentarios (pagina, user_id, texto, status, motivo) values (p_pagina, uid, t, st, mot)
  returning id into novo_id;
  return json_build_object('id', novo_id, 'status', st);
end $$;
revoke all on function public.comentar from public, anon;
grant execute on function public.comentar to authenticated;

create or replace view public.comentarios_publicos as
  select c.id, c.pagina, f.apelido, c.texto, c.criado_em, f.foto
    from public.comentarios c join public.perfis f on f.id = c.user_id
   where c.status = 'publicado' and not f.banido;
grant select on public.comentarios_publicos to anon, authenticated;

-- ---------- Denúncias: 3 escondem o comentário até você olhar ----------
create table if not exists public.denuncias (
  comentario_id bigint not null references public.comentarios (id) on delete cascade,
  user_id uuid not null default auth.uid() references public.perfis (id) on delete cascade,
  criado_em timestamptz not null default now(),
  primary key (comentario_id, user_id)
);
alter table public.denuncias enable row level security;
drop policy if exists "denuncias: denunciar" on public.denuncias;
create policy "denuncias: denunciar" on public.denuncias for insert to authenticated with check (user_id = auth.uid());
grant insert (comentario_id) on public.denuncias to authenticated;

create or replace function public.esconder_denunciado() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.denuncias where comentario_id = new.comentario_id) >= 3 then
    update public.comentarios set status = 'oculto', motivo = '3 denúncias' where id = new.comentario_id and status = 'publicado';
  end if;
  return new;
end $$;
drop trigger if exists denuncia_esconde on public.denuncias;
create trigger denuncia_esconde after insert on public.denuncias for each row execute function public.esconder_denunciado();

-- ---------- Notificações push (o envio é feito pela função enviar-aviso) ----------
create table if not exists public.push_inscricoes (
  endpoint text primary key check (endpoint ~ '^https://'),
  user_id uuid not null default auth.uid() references public.perfis (id) on delete cascade,
  p256dh text not null,
  auth_chave text not null,
  criado_em timestamptz not null default now()
);
alter table public.push_inscricoes enable row level security;
drop policy if exists "push: as suas" on public.push_inscricoes;
create policy "push: as suas" on public.push_inscricoes for all to authenticated
  using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert (endpoint, p256dh, auth_chave), delete on public.push_inscricoes to authenticated;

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

-- ---------- Para você, no painel do Supabase ----------
-- Virar moderador (troque pelo seu e-mail de login):
--   update public.perfis set moderador = true where id = (select id from auth.users where email = 'SEU_EMAIL');
-- Comentários esperando aprovação:
--   select c.id, c.pagina, f.apelido, c.texto, c.motivo from comentarios c join perfis f on f.id = c.user_id where status = 'pendente' order by c.criado_em;
-- Aprovar:  update comentarios set status = 'publicado' where id = 123;
-- Partidas marcadas como suspeitas:
--   select * from partidas where suspeita order by criado_em desc;
-- Quem quer aviso por e-mail (para exportar ao serviço de e-mail):
--   select u.email from perfis f join auth.users u on u.id = f.id where f.aviso_email;
