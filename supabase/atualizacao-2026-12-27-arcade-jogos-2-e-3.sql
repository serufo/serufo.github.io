-- Atualização de 27/12/2026: mural do modo arcade também nos jogos 2 e 3.
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- Não mexe em dados: só acrescenta as regras de conferência do placar dos jogos 2 e 3.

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

create or replace function public.registrar_partida(
  p_jogo text, p_semana int, p_pontos int, p_duracao int,
  p_focos int default 0, p_mosquitos int default 0, p_versao text default null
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
begin
  if uid is null then raise exception 'Entre para gravar no mural.'; end if;
  select * into perfil from public.perfis where id = uid;
  if not found or perfil.apelido is null then raise exception 'Escolha um apelido antes de gravar.'; end if;
  if perfil.banido then raise exception 'Conta bloqueada no mural.'; end if;
  if p_jogo not in ('patrulha-antidengue', 'patrulha-antidengue-2', 'patrulha-antidengue-3') then raise exception 'Jogo desconhecido.'; end if;
  if p_semana < 1 or p_semana > 2000 or p_pontos < 0 or p_duracao < 1 then raise exception 'Partida inválida.'; end if;

  select max(criado_em) into ultima from public.partidas where user_id = uid;
  if ultima is not null and ultima > now() - interval '20 seconds' then raise exception 'Espere alguns segundos para gravar outra partida.'; end if;
  select count(*) into hoje from public.partidas where user_id = uid and criado_em > now() - interval '1 day';
  if hoje >= 150 then raise exception 'Limite de partidas por dia atingido.'; end if;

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

  insert into public.partidas (user_id, jogo, semana, pontos, duracao_s, focos, mosquitos, versao, suspeita, motivo)
  values (uid, p_jogo, p_semana, p_pontos, p_duracao, p_focos, p_mosquitos, left(p_versao, 20), motivo is not null, motivo);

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
