# -*- coding: utf-8 -*-
"""Gera videos/index.html (aba Vídeos) a partir de videos/videos.json.

Uso: python3 gerar_videos.py
Cada série vira uma seção recolhida; ao abrir, aparecem as capas dos vídeos.
O player do YouTube (youtube-nocookie.com) só carrega quando a pessoa toca
na capa, então a página abre rápido mesmo com muitos vídeos.
O cabeçalho, os temas e o rodapé vêm da página inicial (via gerar_portfolio).
"""
import html
import json
import os

from gerar_portfolio import moldura, CSS_COMUM

RAIZ = os.path.dirname(os.path.abspath(__file__))
e = html.escape


def carregar():
    with open(os.path.join(RAIZ, "videos", "videos.json"), encoding="utf-8") as f:
        return json.load(f)


CSS = CSS_COMUM + r"""
.vd-lista{display:grid;gap:14px}
.vd-serie{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);box-shadow:var(--shadow);overflow:hidden}
.vd-serie>summary{list-style:none;display:flex;align-items:center;gap:14px;padding:18px 20px;cursor:pointer;min-height:64px}
.vd-serie>summary::-webkit-details-marker{display:none}
.vd-serie>summary:hover{background:rgba(var(--tint),.05)}
.vd-ic{flex:0 0 44px;height:44px;border-radius:12px;display:grid;place-items:center;font-size:1.1rem;color:var(--secondary);background:rgba(var(--tint),.1);border:1px solid rgba(var(--tint),.2)}
.vd-txt{flex:1;min-width:0}
.vd-nome{display:block;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.15rem;line-height:1.3;color:var(--text)}
.vd-desc{display:block;margin-top:2px;font-size:.9rem;color:var(--text-muted)}
.vd-qt{flex:0 0 auto;font-size:.8rem;font-weight:600;padding:4px 10px;border-radius:999px;background:rgba(var(--tint),.1);color:var(--badge-text);border:1px solid rgba(var(--tint),.2);white-space:nowrap}
.vd-seta{flex:0 0 auto;color:var(--text-muted);transition:transform .2s ease}
.vd-serie[open] .vd-seta{transform:rotate(180deg)}
.vd-corpo{padding:4px 20px 22px;border-top:1px solid var(--border)}
.vd-corpo .vd-mais{display:flex;flex-wrap:wrap;gap:8px 18px;margin:14px 0 16px;font-size:.92rem}
.vd-grade{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(170px,100%),1fr));gap:16px;margin:0;padding:0}
.vd-item{display:flex;flex-direction:column;gap:8px;min-width:0}
.vd-quadro{position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;background:#000}
.vd-play{all:unset;box-sizing:border-box;position:absolute;inset:0;cursor:pointer;display:block}
.vd-play img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .25s ease}
.vd-play:hover img{transform:scale(1.03)}
.vd-play .vd-bt{position:absolute;left:50%;top:50%;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(0,0,0,.62);color:#fff;display:grid;place-items:center;font-size:1.3rem;box-shadow:0 4px 14px rgba(0,0,0,.35)}
.vd-play .vd-bt i{margin-left:4px}
.vd-play:focus-visible{outline:3px solid #f59e0b;outline-offset:-3px}
.vd-quadro iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vd-item h3{font-size:.92rem;line-height:1.35;margin:0;color:var(--text);overflow-wrap:anywhere}
.vd-item .vd-num{display:block;font-size:.72rem;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin-bottom:2px}
.vd-item .vd-yt{font-size:.8rem;color:var(--text-muted)}
.vd-item .vd-yt:hover{color:var(--secondary)}
.vd-aviso{margin-top:28px;font-size:.88rem;color:var(--text-muted)}
[data-theme="terminal"] .vd-quadro{border-radius:6px}
@media (max-width:560px){.vd-serie>summary{padding:14px;gap:12px}.vd-ic{flex-basis:38px;height:38px;font-size:1rem}.vd-desc{display:none}.vd-corpo{padding:4px 14px 18px}.vd-grade{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.vd-item h3{font-size:.85rem}}
"""

JS = r"""
(function(){
  var NOCOOKIE='https://www.youtube-nocookie.com/embed/';
  function restaurar(q){
    if(!q||!q._capa) return;
    q.innerHTML=''; q.appendChild(q._capa); q._capa=null;
  }
  var atual=null;
  document.querySelectorAll('.vd-play').forEach(function(b){
    b.addEventListener('click',function(){
      var q=b.parentNode, id=b.dataset.id;
      if(atual&&atual!==q) restaurar(atual);
      var f=document.createElement('iframe');
      f.src=NOCOOKIE+id+'?autoplay=1&playsinline=1&rel=0';
      f.title=b.getAttribute('aria-label');
      f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      f.setAttribute('allowfullscreen','');
      q._capa=b; q.innerHTML=''; q.appendChild(f); atual=q;
      try{ if(window.gtag) gtag('event','video_play',{video_id:id,serie:q.closest('details').id}); }catch(e){}
    });
  });
  // ao fechar uma série, o vídeo que estava tocando para
  document.querySelectorAll('.vd-serie').forEach(function(d){
    d.addEventListener('toggle',function(){
      if(!d.open&&atual&&d.contains(atual)){ restaurar(atual); atual=null; }
    });
  });
  // link direto para uma série: /videos/#antes-de-assinar abre a seção
  function abrirHash(){
    var h=decodeURIComponent((location.hash||'').slice(1));
    var d=h&&document.getElementById(h);
    if(d&&d.tagName==='DETAILS'){ d.open=true; d.scrollIntoView({block:'start'}); }
  }
  abrirHash(); window.addEventListener('hashchange',abrirHash);
})();
"""


def pagina():
    dados = carregar()
    series = dados["series"]
    total = sum(len(s["videos"]) for s in series)
    blocos = []
    for s in series:
        n = len(s["videos"])
        itens = []
        for i, v in enumerate(s["videos"], 1):
            t = e(v["titulo"])
            num = f"Episódio {i}" if s["id"] not in ("avulsos", "video-diario") else ""
            num_html = f'<span class="vd-num">{num}</span>' if num else ""
            itens.append(
                f'<li class="vd-item"><div class="vd-quadro">'
                f'<button type="button" class="vd-play" data-id="{e(v["id"])}" aria-label="Assistir: {t}">'
                f'<img src="https://i.ytimg.com/vi/{e(v["id"])}/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="480" height="360">'
                f'<span class="vd-bt" aria-hidden="true"><i class="fas fa-play"></i></span></button></div>'
                f'<h3>{num_html}{t}</h3>'
                f'<a class="vd-yt" href="https://www.youtube.com/shorts/{e(v["id"])}" target="_blank" rel="noopener">Ver no YouTube <i class="fas fa-external-link-alt" aria-hidden="true"></i></a></li>')
        mais = f'<a class="link" href="{e(s["pagina"])}">Página da série →</a>' if s.get("pagina") else ""
        blocos.append(
            f'<details class="vd-serie" id="{e(s["id"])}">'
            f'<summary><span class="vd-ic" aria-hidden="true"><i class="fas {e(s["icone"])}"></i></span>'
            f'<span class="vd-txt"><span class="vd-nome" role="heading" aria-level="2">{e(s["nome"])}</span><span class="vd-desc">{e(s["descricao"])}</span></span>'
            f'<span class="vd-qt">{n} {"vídeo" if n == 1 else "vídeos"}</span>'
            f'<i class="fas fa-chevron-down vd-seta" aria-hidden="true"></i></summary>'
            f'<div class="vd-corpo"><div class="vd-mais">{mais}</div>'
            f'<ul class="vd-grade">{"".join(itens)}</ul></div></details>')

    corpo = f"""
<section class="pg-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-play-circle" aria-hidden="true"></i>Vídeos</span>
    <h1>Vídeos curtos de <span>IA sem complicação</span></h1>
    <p class="lead">Os vídeos das séries, em menos de um minuto cada. Toque numa série para ver os episódios e toque na capa para assistir aqui mesmo.</p>
    <div class="numeros">
      <div class="numero"><b>{total}</b><span>vídeos curtos</span></div>
      <div class="numero"><b>{len([s for s in series if s["id"] != "avulsos"])}</b><span>séries, mais os avulsos</span></div>
    </div>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="{e(dados["canal"])}" target="_blank" rel="noopener"><i class="fab fa-youtube" aria-hidden="true"></i><span>Inscreva-se no YouTube</span></a>
      <a class="btn btn-outline" href="../series/"><i class="fas fa-layer-group" aria-hidden="true"></i><span>Ver os carrosséis das séries</span></a>
    </div>
  </div>
</section>
<section class="pg-secao">
  <div class="container">
    <div class="vd-lista">
      {''.join(blocos)}
    </div>
    <p class="vd-aviso"><i class="fas fa-shield-alt" aria-hidden="true"></i> O vídeo só carrega quando você toca na capa, pelo modo de privacidade do YouTube. Os vídeos são em português.</p>
  </div>
</section>
"""
    html_pg = moldura("Vídeos | Serufo",
                      f"{total} vídeos curtos de IA para saúde e trabalho, organizados por série: IA sem complicação, Antes de assinar, Engenharia em profundidade e outras.",
                      "videos/", "videos", corpo, CSS, JS)
    with open(os.path.join(RAIZ, "videos", "index.html"), "w", encoding="utf-8") as f:
        f.write(html_pg)
    return total, len(series)


if __name__ == "__main__":
    t, n = pagina()
    print(f"videos/index.html: {t} vídeos em {n} grupos")
