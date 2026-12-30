# -*- coding: utf-8 -*-
"""Gera projetos/index.html (aba Projetos) a partir de projetos/projetos.json.

Uso: python3 gerar_projetos.py
Para publicar um projeto, preencha "url" no JSON e rode de novo: sem "url" o
card aparece como "Em breve", sem botão. "acesso" é opcional e é PÚBLICO:
use só contas de demonstração, nunca uma senha usada em outro lugar.
O cabeçalho, os temas e o rodapé vêm da página inicial (via gerar_portfolio).
"""
import html
import json
import os

import aplicar_conta_menu
from gerar_portfolio import moldura, CSS_COMUM

RAIZ = os.path.dirname(os.path.abspath(__file__))
e = html.escape

CSS = CSS_COMUM + r"""
.pj-grade{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(330px,100%),1fr));gap:26px;margin:0;padding:0}
.pj-card{display:flex;flex-direction:column;min-width:0;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);box-shadow:var(--shadow);overflow:hidden;transition:var(--transition)}
.pj-card:hover{transform:translateY(-4px);box-shadow:var(--shadow-lg)}
.pj-img{position:relative;display:block;aspect-ratio:8/5;overflow:hidden}
.pj-img img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .4s ease}
.pj-card:hover .pj-img img{transform:scale(1.03)}
.pj-status{position:absolute;bottom:14px;left:14px;display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:999px;font-size:.78rem;font-weight:700;color:#fff;background:rgba(15,23,42,.82)}
.pj-status::before{content:"";width:8px;height:8px;border-radius:50%;background:#fbbf24}
.pj-status.no-ar::before{background:#4ade80}
.pj-corpo{display:flex;flex-direction:column;flex:1;padding:22px}
.pj-area{font-size:.8rem;font-weight:600;color:var(--badge-text)}
.pj-corpo h2{font-size:1.4rem;margin:2px 0 8px;color:var(--text)}
.pj-corpo p{color:var(--text-muted);font-size:.96rem;line-height:1.6}
.pj-itens{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:7px;font-size:.92rem;color:var(--text)}
.pj-itens li{display:flex;gap:9px;align-items:baseline}
.pj-itens i{color:var(--secondary);font-size:.78rem}
.pj-tags{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0 18px}
.pj-acesso{border:1px dashed rgba(var(--tint),.45);background:rgba(var(--tint),.06);border-radius:12px;padding:12px 14px;margin-bottom:16px}
.pj-acesso b{display:block;font-size:.85rem;margin-bottom:4px;color:var(--text)}
.pj-linha{display:flex;align-items:center;gap:6px;font-size:.86rem;color:var(--text-muted)}
.pj-linha code{flex:1;min-width:0;overflow-wrap:anywhere;font:600 .84rem Inter,sans-serif;color:var(--text)}
.pj-copiar{all:unset;box-sizing:border-box;cursor:pointer;min-width:40px;min-height:40px;margin-right:-10px;display:grid;place-items:center;border-radius:8px;color:var(--secondary)}
.pj-copiar:hover{background:rgba(var(--tint),.12)}
.pj-copiar:focus-visible{outline:2px solid var(--secondary)}
.pj-corpo .btn{margin-top:auto;justify-content:center;text-align:center}
.pj-corpo .pj-extra{margin-top:10px}
.pj-breve{margin-top:auto;text-align:center;padding:12px;border-radius:12px;border:1px solid var(--border);color:var(--text-muted);font-weight:600;font-size:.92rem}
@media (prefers-reduced-motion:reduce){.pj-card,.pj-img img{transition:none}.pj-card:hover,.pj-card:hover .pj-img img{transform:none}}
"""

JS = r"""
document.querySelectorAll('.pj-copiar').forEach(function(b){
  b.addEventListener('click',function(){
    var i=b.querySelector('i');
    navigator.clipboard.writeText(b.dataset.copiar).then(function(){
      i.className='fas fa-check'; b.setAttribute('aria-label','Copiado');
      setTimeout(function(){ i.className='far fa-copy'; b.setAttribute('aria-label',b.dataset.rotulo); },1600);
    }).catch(function(){});
  });
});
"""


def linha(rotulo, valor):
    r = f"Copiar {rotulo.lower()}"
    return (f'<div class="pj-linha"><span>{rotulo}:</span><code>{e(valor)}</code>'
            f'<button type="button" class="pj-copiar" data-copiar="{e(valor)}" data-rotulo="{r}" aria-label="{r}">'
            '<i class="far fa-copy" aria-hidden="true"></i></button></div>')


def card(p, n):
    url = p.get("url")
    img = (f'<img src="{e(p["imagem"])}" alt="{e(p["alt"])}" width="1200" height="750"'
           f'{"" if n == 0 else " loading=" + chr(34) + "lazy" + chr(34)}>')
    status = f'<span class="pj-status{" no-ar" if url else ""}">{"No ar" if url else "Em breve"}</span>'
    if url:
        topo = f'<a class="pj-img" href="{e(url)}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">{img}{status}</a>'
        fim = (f'<a class="btn btn-primary" href="{e(url)}" target="_blank" rel="noopener">'
               f'<i class="fas fa-external-link-alt" aria-hidden="true"></i><span>Acessar o {e(p["nome"])}</span></a>')
    else:
        topo = f'<div class="pj-img">{img}{status}</div>'
        fim = '<div class="pj-breve">Demonstração em preparação</div>'
    ac = p.get("acesso")
    acesso = ""
    if url and ac:
        acesso = (f'<div class="pj-acesso"><b>Acesso de demonstração</b>{linha("Usuário", ac["usuario"])}'
                  f'{linha("Senha", ac["senha"])}</div>')
    itens = "".join(f'<li><i class="fas fa-check" aria-hidden="true"></i><span>{e(i)}</span></li>' for i in p["itens"])
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in p["tecnologias"])
    ex = p.get("exemplos")  # opcional: {"rotulo": ..., "url": ...} (página do próprio site)
    extra = ""
    if ex:
        extra = (f'<a class="btn btn-outline pj-extra" href="{e(ex["url"])}">'
                 f'<i class="fas fa-camera-retro" aria-hidden="true"></i><span>{e(ex["rotulo"])}</span></a>')
    return (f'<li class="pj-card" id="{e(p["id"])}">{topo}<div class="pj-corpo"><span class="pj-area">{e(p["area"])}</span>'
            f'<h2>{e(p["nome"])}</h2><p>{e(p["descricao"])}</p><ul class="pj-itens">{itens}</ul>'
            f'<div class="pj-tags">{tags}</div>{acesso}{fim}{extra}</div></li>')


def pagina():
    with open(os.path.join(RAIZ, "projetos", "projetos.json"), encoding="utf-8") as f:
        projetos = json.load(f)
    cards = "\n".join(card(p, n) for n, p in enumerate(projetos))
    corpo = f"""
<section class="pg-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-laptop-code" aria-hidden="true"></i>Projetos</span>
    <h1>Sistemas que construí, <span>para você testar</span></h1>
    <p class="lead">Aplicações web de demonstração para setores diferentes. Entre, clique e explore: os dados são fictícios.</p>
  </div>
</section>
<section class="pg-secao" aria-label="Lista de projetos">
  <div class="container">
    <ul class="pj-grade">
{cards}
    </ul>
    <p class="sub" style="margin:28px 0 0">São ambientes de demonstração. Não cadastre dados pessoais nem informações reais.</p>
  </div>
</section>
"""
    nomes = ", ".join(p["nome"] for p in projetos[:-1]) + " e " + projetos[-1]["nome"]
    pg = moldura("Projetos | Serufo",
                 f"Sistemas web de demonstração criados por José Carlos Serufo Filho: {nomes}.",
                 "projetos/", "projetos", corpo, CSS, JS)
    pg = pg.replace("/assets/og/principal.jpg", "/assets/og/projetos.jpg")
    pg = aplicar_conta_menu.aplicar(pg, "projetos/index.html")
    with open(os.path.join(RAIZ, "projetos", "index.html"), "w", encoding="utf-8") as f:
        f.write(pg)
    return len(projetos)


if __name__ == "__main__":
    print(f"projetos/index.html: {pagina()} projetos")
