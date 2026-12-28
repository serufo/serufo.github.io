-- Atualização de 28/12/2026: o arcade grava no mural ao fim de cada semana.
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- Rode ANTES de publicar o site novo.

-- Cada partida do arcade ganha um identificador (rodada). Ao fim de cada semana o jogo grava de novo
-- a mesma rodada, e o banco atualiza a linha dela em vez de criar outra. Assim, quem fecha o navegador
-- no meio da partida fica no mural com a última semana completa.
alter table public.partidas add column if not exists rodada uuid;
alter table public.partidas add column if not exists atualizada_em timestamptz not null default now();
create unique index if not exists partidas_rodada_unica on public.partidas (user_id, rodada) where rodada is not null;

-- a função muda de assinatura (ganha p_rodada): apaga a antiga para não ficarem duas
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
