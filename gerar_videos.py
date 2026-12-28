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
.vd-hero{padding-bottom:36px}
.vd-serie{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);box-shadow:var(--shadow);overflow:hidden}
.vd-serie>summary{list-style:none;display:flex;align-items:center;gap:14px;padding:18px 20px;cursor:pointer;min-height:64px}
.vd-serie>summary::-webkit-details-marker{display:none}
.vd-serie>summary:hover{background:rgba(var(--tint),.05)}
.vd-ic{flex:0 0 44px;height:44px;border-radius:12px;display:grid;place-items:center;font-size:1.1rem;color:var(--secondary);background:rgba(var(--tint),.1);border:1px solid rgba(var(--tint),.2)}
.vd-txt{flex:1;min-width:0}
.vd-nome{display:block;overflow-wrap:break-word;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.15rem;line-height:1.3;color:var(--text)}
.vd-desc{display:block;margin-top:2px;font-size:.9rem;color:var(--text-muted)}
.vd-qt{flex:0 0 auto;font-size:.8rem;font-weight:600;padding:4px 10px;border-radius:999px;background:rgba(var(--tint),.1);color:var(--badge-text);border:1px solid rgba(var(--tint),.2);white-space:nowrap}
.vd-qt-linha{display:none}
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
.vd-data{position:absolute;top:8px;left:8px;z-index:1;display:inline-flex;align-items:center;gap:5px;padding:3px 8px;border-radius:999px;background:rgba(0,0,0,.72);color:#fff;font-size:.72rem;font-weight:600;line-height:1.4;pointer-events:none;white-space:nowrap}
.vd-data i{font-size:.68rem}
.vd-quadro-prox{background:transparent;border:2px dashed rgba(var(--tint),.35);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:16px;text-align:center}
.vd-prox-ic{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;color:var(--secondary);background:rgba(var(--tint),.1);font-size:1.1rem}
.vd-prox-tit{font-weight:700;font-size:.95rem;color:var(--text);line-height:1.3}
.vd-prox-txt{font-size:.82rem;color:var(--text-muted);line-height:1.45;overflow-wrap:anywhere}
.vd-quadro iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vd-item h3{font-size:.92rem;line-height:1.35;margin:0;color:var(--text);overflow-wrap:anywhere}
.vd-item .vd-num{display:block;font-size:.72rem;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin-bottom:2px}
.vd-item .vd-yt{font-size:.8rem;color:var(--text-muted)}
.vd-item .vd-yt:hover{color:var(--secondary)}
.vd-secao{padding-top:8px}
.vd-modal{position:fixed;inset:0;z-index:2000;background:#000;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:52px 8px 12px}
.vd-modal[hidden]{display:none!important}
.vd-palco{height:100%;max-height:calc(100dvh - 64px);aspect-ratio:9/16;max-width:100%;position:relative}
.vd-palco iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#000}
.vd-topo{position:absolute;top:0;left:0;right:0;height:52px;display:flex;align-items:center;gap:12px;padding:0 10px 0 16px;color:#fff}
.vd-topo b{flex:1;min-width:0;font-size:.92rem;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-topo a{color:#cbd5e1;font-size:.82rem;white-space:nowrap}
.vd-fechar{all:unset;box-sizing:border-box;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;cursor:pointer;color:#fff;font-size:1.25rem;background:rgba(255,255,255,.12)}
.vd-fechar:hover{background:rgba(255,255,255,.22)}
.vd-fechar:focus-visible{outline:3px solid #f59e0b;outline-offset:2px}
html.vd-aberto,html.vd-aberto body{overflow:hidden}
html.vd-aberto .at-lancador{visibility:hidden}
.vd-aviso{margin-top:28px;font-size:.88rem;color:var(--text-muted)}
[data-theme="terminal"] .vd-quadro{border-radius:6px}
[data-theme="terminal"] .vd-nome{font-family:'JetBrains Mono','Fira Code',ui-monospace,monospace}
@media (max-width:560px){.vd-serie>summary{padding:14px;gap:12px}.vd-qt{display:none}.vd-qt-linha{display:block;margin-top:2px;font-size:.82rem;font-weight:600;color:var(--badge-text)}.vd-nome{font-size:1.05rem}.vd-ic{flex-basis:38px;height:38px;font-size:1rem}.vd-desc{display:none}.vd-corpo{padding:4px 14px 18px}.vd-grade{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.vd-item h3{font-size:.85rem}}
"""

JS = r"""
(function(){
  var NOCOOKIE='https://www.youtube-nocookie.com/embed/';
  try{ history.scrollRestoration='manual'; }catch(e){}
  var modal=document.getElementById('vdModal'), palco=document.getElementById('vdPalco'),
      titulo=document.getElementById('vdTitulo'), fechar=document.getElementById('vdFechar'),
      ytLink=document.getElementById('vdYt'), origem=null, comHistorico=false;
  function telaCheia(el){
    var f=el.requestFullscreen||el.webkitRequestFullscreen;
    if(f){ try{ var r=f.call(el); if(r&&r.catch) r.catch(function(){}); }catch(e){} }
  }
  function emTelaCheia(){ return document.fullscreenElement||document.webkitFullscreenElement; }
  function sairTelaCheia(){
    var f=document.exitFullscreen||document.webkitExitFullscreen;
    if(emTelaCheia()&&f){ try{ var r=f.call(document); if(r&&r.catch) r.catch(function(){}); }catch(e){} }
  }
  function abrir(b){
    var id=b.dataset.id, nome=b.dataset.titulo||'';
    var f=document.createElement('iframe');
    f.src=NOCOOKIE+id+'?playsinline=1&rel=0';
    f.title=nome;
    f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
    f.setAttribute('allowfullscreen','');
    palco.innerHTML=''; palco.appendChild(f);
    titulo.textContent=nome; ytLink.href='https://www.youtube.com/shorts/'+id;
    origem=b; modal.hidden=false; document.documentElement.classList.add('vd-aberto');
    telaCheia(modal);
    try{ history.pushState({vd:1},''); comHistorico=true; }catch(e){ comHistorico=false; }
    fechar.focus({preventScroll:true});
    try{ if(window.gtag) gtag('event','video_play',{video_id:id,serie:b.closest('details').id}); }catch(e){}
  }
  function fecharModal(deHistorico){
    if(modal.hidden) return;
    sairTelaCheia();
    palco.innerHTML=''; modal.hidden=true; document.documentElement.classList.remove('vd-aberto');
    if(comHistorico&&!deHistorico){ comHistorico=false; try{ history.back(); }catch(e){} }
    comHistorico=false;
    if(origem){ var o=origem; origem=null; o.focus({preventScroll:true});
      setTimeout(function(){ var r=o.getBoundingClientRect(); if(r.top<0||r.bottom>innerHeight) o.scrollIntoView({block:'center'}); },350); }
  }
  document.querySelectorAll('.vd-play').forEach(function(b){
    b.addEventListener('click',function(){ abrir(b); });
  });
  fechar.addEventListener('click',function(){ fecharModal(false); });
  modal.addEventListener('click',function(e){ if(e.target===modal) fecharModal(false); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') fecharModal(false); });
  window.addEventListener('popstate',function(){ if(!modal.hidden) fecharModal(true); });
  // saiu da tela cheia pelo botão do aparelho: fecha o vídeo também
  ['fullscreenchange','webkitfullscreenchange'].forEach(function(ev){
    document.addEventListener(ev,function(){ if(!emTelaCheia()&&!modal.hidden) fecharModal(false); });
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


def data_iso(d):
    """dd/mm/aaaa -> aaaa-mm-dd (vazio se não houver data)."""
    try:
        dia, mes, ano = d.split("/")
        return f"{ano}-{mes}-{dia}"
    except ValueError:
        return ""


def pagina():
    dados = carregar()
    series = dados["series"]
    total = sum(len(s["videos"]) for s in series)
    blocos = []
    for s in series:
        n = len(s["videos"])
        itens = []
        lista = list(enumerate(s["videos"], 1))
        if s.get("ordem") == "decrescente":
            # mais novo primeiro: pela data e, na mesma data, pela ordem do arquivo
            lista.sort(key=lambda iv: (data_iso(iv[1].get("data", "")), iv[0]), reverse=True)
        for i, v in lista:
            t = e(v["titulo"])
            num = f"Episódio {i}" if s["id"] not in ("avulsos", "video-diario") else ""
            num_html = f'<span class="vd-num">{num}</span>' if num else ""
            selo = ""
            if v.get("data"):
                iso = data_iso(v["data"])
                selo = (f'<time class="vd-data" datetime="{iso}" aria-label="Publicado em {e(v["data"])}"><i class="fas fa-calendar-day" aria-hidden="true"></i>{e(v["data"])}</time>')
            itens.append(
                f'<li class="vd-item"><div class="vd-quadro">'
                f'<button type="button" class="vd-play" data-id="{e(v["id"])}" data-titulo="{t}" aria-label="Assistir em tela cheia: {t}">'
                f'<img src="https://i.ytimg.com/vi/{e(v["id"])}/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="480" height="360">'
                f'<span class="vd-bt" aria-hidden="true"><i class="fas fa-play"></i></span></button>{selo}</div>'
                f'<h3>{num_html}{t}</h3>'
                f'<a class="vd-yt" href="https://www.youtube.com/shorts/{e(v["id"])}" target="_blank" rel="noopener">Ver no YouTube <i class="fas fa-external-link-alt" aria-hidden="true"></i></a></li>')
        if s["id"] not in ("avulsos", "video-diario"):
            onde = (f'<a class="link" href="{e(s["pagina"])}">página da série</a>' if s.get("pagina") else "site")
            itens.append(
                f'<li class="vd-item vd-proximo"><div class="vd-quadro vd-quadro-prox">'
                f'<span class="vd-prox-ic" aria-hidden="true"><i class="fas fa-hourglass-half"></i></span>'
                f'<span class="vd-prox-tit">Próximo episódio em breve</span>'
                f'<span class="vd-prox-txt">Novos vídeos entram aqui conforme os episódios saem na {onde}.</span>'
                f'</div></li>')
        mais = f'<a class="link" href="{e(s["pagina"])}">Página da série →</a>' if s.get("pagina") else ""
        blocos.append(
            f'<details class="vd-serie" id="{e(s["id"])}">'
            f'<summary><span class="vd-ic" aria-hidden="true"><i class="fas {e(s["icone"])}"></i></span>'
            f'<span class="vd-txt"><span class="vd-nome" role="heading" aria-level="2">{e(s["nome"])}</span><span class="vd-desc">{e(s["descricao"])}</span>'
            f'<span class="vd-qt-linha">{n} {"vídeo" if n == 1 else "vídeos"}</span></span>'
            f'<span class="vd-qt" aria-hidden="true">{n} {"vídeo" if n == 1 else "vídeos"}</span>'
            f'<i class="fas fa-chevron-down vd-seta" aria-hidden="true"></i></summary>'
            f'<div class="vd-corpo"><div class="vd-mais">{mais}</div>'
            f'<ul class="vd-grade">{"".join(itens)}</ul></div></details>')

    corpo = f"""
<section class="pg-hero vd-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-play-circle" aria-hidden="true"></i>Vídeos</span>
    <h1>Vídeos curtos de <span>IA na saúde e no trabalho</span></h1>
    <p class="lead">{total} vídeos de até um minuto, separados por série. Toque numa série para ver os episódios e toque na capa para assistir em tela cheia.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="{e(dados["canal"])}" target="_blank" rel="noopener"><i class="fab fa-youtube" aria-hidden="true"></i><span>Inscreva-se no YouTube</span></a>
      <a class="btn btn-outline" href="../series/"><i class="fas fa-layer-group" aria-hidden="true"></i><span>Ver os carrosséis das séries</span></a>
    </div>
  </div>
</section>
<section class="pg-secao vd-secao">
  <div class="container">
    <div class="vd-lista">
      {''.join(blocos)}
    </div>
    <p class="vd-aviso"><i class="fas fa-shield-alt" aria-hidden="true"></i> O vídeo só carrega quando você toca na capa, pelo modo de privacidade do YouTube. Os vídeos são em português.</p>
  </div>
</section>
<div class="vd-modal" id="vdModal" role="dialog" aria-modal="true" aria-labelledby="vdTitulo" hidden>
  <div class="vd-topo"><b id="vdTitulo"></b><a id="vdYt" href="#" target="_blank" rel="noopener">Abrir no YouTube</a><button type="button" class="vd-fechar" id="vdFechar" aria-label="Fechar vídeo"><i class="fas fa-times" aria-hidden="true"></i></button></div>
  <div class="vd-palco" id="vdPalco"></div>
</div>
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

    # páginas regeradas perdem o botão de conta e os comentários: põe de volta
    import aplicar_conta_menu, aplicar_interacoes
    _feitos = [a for a in aplicar_interacoes.paginas() if aplicar_interacoes.aplicar(a)]
    aplicar_conta_menu.rodar()
    import subprocess, sys as _sys  # e o link da política de privacidade no rodapé
    subprocess.run([_sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aplicar_privacidade.py')], check=False)
