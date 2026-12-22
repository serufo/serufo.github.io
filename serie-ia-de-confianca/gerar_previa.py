#!/usr/bin/env python3
"""Gera a prévia dos carrosséis da série IA de confiança (10 episódios, 7 slides cada).

Uso: python3 gerar_previa.py  -> previa/index.html
Lê o texto de episodios.py (mesma pasta).
"""
import html, importlib.util, os

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("episodios", os.path.join(AQUI, "episodios.py"))
ep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ep)
E = html.escape
spec2 = importlib.util.spec_from_file_location("ilustracoes", os.path.join(AQUI, "ilustracoes.py"))
il = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(il)

PEPITA = ('<svg class="pepita" viewBox="0 0 120 120" aria-hidden="true">'
          '<circle cx="60" cy="60" r="54" fill="#fbbf24" stroke="#b45309" stroke-width="6"/>'
          '<path d="M38 62l14-16 20 4 10 18-12 18-22 2z" fill="#fde68a"/></svg>')
FUNIL = ''.join(f'<span style="width:{w}%"></span>' for w in (100, 84, 68, 54, 40, 28))


def slide(e, i, titulo, texto):
    n = f"{i:02d}/07"
    rodape = f'<footer><span>{E(ep.SERIE)}</span><span>Serufo</span></footer>'
    if i == 1:
        return (f'<article class="s capa"><div class="topo"><span>{E(ep.SERIE)}</span><span>Ep. {e["n"]} de 10</span></div>'
                f'{il.I[e["n"], 1]}'
                f'<h3>{E(titulo)}</h3><p>{E(texto)}</p>'
                f'<div class="arraste">Arraste para o lado</div>{rodape}</article>')
    if i == 7:
        return (f'<article class="s fim"><div class="topo"><span>{n}</span></div>{PEPITA}'
                f'<h3>{E(titulo)}</h3><p>{E(texto)}</p>'
                f'<div class="cta">Resumo semanal das séries por e-mail: link na bio</div>{rodape}</article>')
    return (f'<article class="s"><div class="topo"><span>{n}</span><span>{E(e["titulo"])}</span></div>'
            f'{il.I[e["n"], i]}<h3>{E(titulo)}</h3><p>{E(texto)}</p>{rodape}</article>')


def episodio(e):
    slides = "".join(slide(e, i, t, x) for i, (t, x) in enumerate(e["slides"], 1))
    nota = f'<p class="nota">Antes de publicar: {E(e["nota"])}</p>' if e.get("nota") else ""
    return f"""<section class="ep" id="ep-{e['n']}">
  <div class="cab"><div><span class="data">Episódio {e['n']} · {e['data'][:5]} às {ep.HORARIO}</span>
  <h2>{E(e['titulo'])}</h2></div>
  <div class="nav"><button type="button" data-d="-1" aria-label="Slide anterior">‹</button><button type="button" data-d="1" aria-label="Próximo slide">›</button></div></div>
  <div class="trilho" tabindex="0" aria-label="Slides do episódio {e['n']}">{slides}</div>
  <div class="legenda"><strong>Legenda</strong><p>{E(e['legenda'])} {E(ep.CONVITE)}</p><p class="fonte">Fonte: {E(e['fonte'])}</p>{nota}</div>
</section>"""


def pagina():
    eps = "\n".join(episodio(e) for e in ep.EPISODIOS)
    indice = "".join(f'<a href="#ep-{e["n"]}">{e["n"]}</a>' for e in ep.EPISODIOS)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Prévia: série IA de confiança</title>
<meta name="claude:search" content="Prévia dos carrosséis de uma série de 10 episódios sobre IA, dados e confiança, com 7 slides por episódio em fundo escuro e destaque âmbar, e a legenda de cada episódio. Deslize os slides de cada episódio na horizontal.">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6f5f2,#0d1117);--ink:light-dark(#14171c,#e9edf2);--muted:light-dark(#5b6470,#9aa4b1);--card:light-dark(#fff,#161b22);--line:light-dark(#e3e0da,#2a313b);--ouro:#f59e0b}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
header.pag{{max-width:1240px;margin:0 auto;padding:40px 20px 8px}}
header.pag h1{{font:700 clamp(32px,5vw,48px)/1.05 'Space Grotesk',sans-serif;margin:0 0 10px}}
header.pag p{{color:var(--muted);max-width:70ch;margin:0 0 14px}}
.indice{{display:flex;flex-wrap:wrap;gap:8px;position:sticky;top:0;background:var(--bg);padding:10px 0;z-index:2}}
.indice a{{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:12px;border:1px solid var(--line);color:var(--ink);text-decoration:none;font-weight:600}}
.indice a:hover,.indice a:focus-visible{{border-color:var(--ouro);outline:none}}
.ep{{max-width:1240px;margin:0 auto;padding:28px 20px;border-top:1px solid var(--line)}}
.cab{{display:flex;justify-content:space-between;align-items:end;gap:16px;margin-bottom:14px}}
.cab .data{{color:var(--ouro);font-weight:600;font-size:14px}}
.cab h2{{font:700 clamp(22px,3vw,30px)/1.15 'Space Grotesk',sans-serif;margin:4px 0 0}}
.nav{{display:flex;gap:8px;flex:none}}
.nav button{{width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:24px;cursor:pointer}}
.nav button:focus-visible{{outline:3px solid var(--ouro)}}
.trilho{{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px}}
.trilho:focus-visible{{outline:3px solid var(--ouro);outline-offset:4px}}
.s{{flex:0 0 min(330px,82vw);aspect-ratio:4/5;scroll-snap-align:start;position:relative;border-radius:18px;overflow:hidden;
  background:radial-gradient(120% 80% at 100% 0%,#3a2a0a 0%,#141821 55%,#0b0e14 100%);color:#f4f1ea;
  padding:9% 8% 14%;display:flex;flex-direction:column;container-type:inline-size}}
.s .topo{{display:flex;justify-content:space-between;gap:10px;font-size:3.6cqi;color:#fbbf24;font-weight:600}}
.s .topo span:last-child{{color:#a3a9b3;text-align:right;max-width:70%;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}}
.s h3{{font:700 7.4cqi/1.08 'Space Grotesk',sans-serif;margin:5cqi 0 3.5cqi;color:#fff}}
.ilus{{display:block;width:100%;flex:1 1 0;min-height:16cqi;max-height:46cqi;margin:5cqi 0 0}}
.s h3,.s p,.s .topo,.cta,.arraste{{flex:none}}
.s p{{font-size:4.7cqi;line-height:1.4;margin:0;color:#d7dbe2}}
.s footer{{position:absolute;left:8%;right:8%;bottom:5.5%;display:flex;justify-content:space-between;font-size:3.4cqi;color:#8b93a0}}
.capa h3{{font-size:9cqi;margin-top:6cqi}}
.capa .funil{{display:grid;justify-items:center;gap:1.6cqi;margin:9cqi 0 0}}
.capa .funil span{{display:block;height:3.4cqi;border-radius:2cqi;background:linear-gradient(90deg,#f59e0b,#fbbf24)}}
.capa .funil span:nth-child(n+3){{background:linear-gradient(90deg,#fbbf24,#fde68a)}}
.arraste{{font-size:3.6cqi;color:#fbbf24;margin-top:4cqi}}
.fim .pepita{{width:24cqi;height:24cqi;margin:10cqi 0 0}}
.fim h3{{margin-top:6cqi}}
.cta{{margin-top:5cqi;border:1px solid #fbbf24;color:#fde68a;border-radius:3cqi;padding:3cqi 4cqi;font-size:4cqi}}
.legenda{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin-top:10px;max-width:820px}}
.legenda p{{margin:6px 0 0}}
.legenda .fonte{{color:var(--muted);font-size:14px}}
.legenda .nota{{color:#b45309;font-size:14px;font-weight:600}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
<header class="pag">
<h1>{E(ep.SERIE)}: {E(ep.SUBTITULO)}</h1>
<p>Prévia dos 10 episódios, com 7 slides cada e a legenda. Um episódio por dia às {ep.HORARIO}, de 16/01 a 25/01/2027. Nada foi publicado no site nem nas redes.</p>
<nav class="indice" aria-label="Episódios">{indice}</nav>
</header>
{eps}
<script>
{{
  for (const sec of document.querySelectorAll('.ep')) {{
    const tr = sec.querySelector('.trilho');
    const passo = d => {{
      const s = tr.querySelector('.s');
      const w = s.getBoundingClientRect().width + 14;
      tr.scrollBy({{left: d * w, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}});
    }};
    sec.querySelectorAll('.nav button').forEach(b => b.addEventListener('click', () => passo(+b.dataset.d)));
    tr.addEventListener('keydown', e => {{
      if (e.key === 'ArrowRight') {{ e.preventDefault(); passo(1); }}
      if (e.key === 'ArrowLeft') {{ e.preventDefault(); passo(-1); }}
    }});
  }}
}}
</script>
</body>
</html>
"""


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "previa"), exist_ok=True)
    caminho = os.path.join(AQUI, "previa", "index.html")
    open(caminho, "w", encoding="utf-8").write(pagina())
    print("ok", caminho)
