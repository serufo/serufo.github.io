-- Atualização de 28/12/2026: foto do login ao lado do apelido, só para quem ligar em Minha conta.
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- Rode ANTES de publicar o site novo.

-- ---------- Foto no perfil ----------
-- Fica vazia até a pessoa marcar "Mostrar a foto do meu login". Só aceita fotos do Google e do GitHub.
alter table public.perfis add column if not exists foto text;
alter table public.perfis drop constraint if exists perfis_foto_check;
alter table public.perfis add constraint perfis_foto_check check (
  foto is null or (char_length(foto) <= 600
    and foto ~ '^https://(lh3\.googleusercontent\.com|avatars\.githubusercontent\.com)/[A-Za-z0-9/_=.?&%:+~-]+$'));
grant insert (foto), update (foto) on public.perfis to authenticated;

-- ---------- Mural e comentários passam a trazer a foto (vazia para quem não ligou) ----------
create or replace view public.mural_arcade as
  select jogo, apelido, semana, pontos, criado_em, foto from (
    select distinct on (p.jogo, p.user_id)
           p.jogo, f.apelido, p.semana, p.pontos, p.criado_em, f.foto
      from public.partidas p join public.perfis f on f.id = p.user_id
     where not p.suspeita and not f.banido and f.apelido is not null
     order by p.jogo, p.user_id, p.semana desc, p.pontos desc, p.criado_em) melhores;
grant select on public.mural_arcade to anon, authenticated;

create or replace view public.comentarios_publicos as
  select c.id, c.pagina, f.apelido, c.texto, c.criado_em, f.foto
    from public.comentarios c join public.perfis f on f.id = c.user_id
   where c.status = 'publicado' and not f.banido;
grant select on public.comentarios_publicos to anon, authenticated;
