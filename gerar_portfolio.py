# -*- coding: utf-8 -*-
"""Gera portfolio/index.html e certificados/index.html.

Uso: python3 gerar_portfolio.py
Os dados ficam em dados_portfolio.py. O cabeçalho, as cores dos três temas
(claro, escuro e terminal), o rodapé e os scripts vêm da página inicial
(index.html), então as páginas novas acompanham o visual do site.
Depois de rodar, rode também `python3 i18n/construir.py gerar` se a página
inicial mudou.
"""
import html
import json
import os
import re
from collections import Counter, defaultdict

from dados_portfolio import (CERTIFICADOS, TIPOS, LINHA_DO_TEMPO, CATEGORIAS, PUBLICACOES,
                             LINHAS_PESQUISA, TIPOS_PUB, ESTUDOS_DE_CASO)

RAIZ = os.path.dirname(os.path.abspath(__file__))
SITE = "https://serufo.github.io"
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

e = html.escape


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as f:
        return f.read()


def contar_conteudo():
    series = [n for n in os.listdir(os.path.join(RAIZ, "series"))
              if n.endswith(".html") and n != "index.html" and not re.search(r"-ep\d+\.html$", n)]
    guias = [n for n in os.listdir(os.path.join(RAIZ, "novidades"))
             if n.endswith(".html") and n not in ("index.html", "video-diario.html")]
    return len(series), len(guias)


# ---------------------------------------------------------------- moldura
def moldura(titulo, descricao, caminho, ativo, corpo, css, js):
    home = ler("index.html")
    cabeca = home[:home.index("<!--i18n:inicio-->")]  # head sem hreflang da home
    url = f"{SITE}/{caminho}"
    og = f"{SITE}/assets/og/principal.jpg"
    subs = [
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(descricao)}">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(titulo)}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(descricao)}">'),
        (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{e(titulo)}">'),
        (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{e(descricao)}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{og}">'),
        (r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{og}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
        (r'<title>[^<]*</title>', f'<title>{e(titulo)}</title>'),
    ]
    for padrao, novo in subs:
        cabeca, n = re.subn(padrao, lambda m, novo=novo: novo, cabeca, count=1)
    cabeca += ('<script>try{var t=localStorage.getItem("theme");if(t==="dark"||t==="terminal")'
               'document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>\n')
    cabeca += f"<style id=\"pagina-css\">\n{css}\n</style>\n</head>\n<body>\n"

    # cabeçalho da home, com links relativos à subpasta e sem seletor de idioma
    ini = home.index('<header id="header">')
    fim = home.index("</header>", ini) + len("</header>")
    cab = home[ini:fim]
    cab = re.sub(r"<!--i18n:inicio-->.*?<!--i18n:fim-->", "", cab, flags=re.S)
    cab = cab.replace('href="#home"', 'href="../"')
    cab = re.sub(r'href="\./', 'href="../', cab)
    cab = re.sub(r'href="#(about|contact|captura)"', r'href="../#\1"', cab)
    cab = cab.replace(f'href="../{ativo}/"', f'href="../{ativo}/" class="active" aria-current="page"')

    ini = home.index("<footer>")
    fim = home.index("</footer>", ini) + len("</footer>")
    rod = home[ini:fim]
    rod = re.sub(r'href="\./', 'href="../', rod)
    rod = rod.replace('href="privacidade/"', 'href="../privacidade/"')  # link da home é relativo à raiz
    rod = re.sub(r'href="#(about|contact|captura)"', r'href="../#\1"', rod)

    # script de tema, menu e copiar e-mail da home (o último <script> antes do atendimento)
    m = re.search(r"<script>\n\{\n  const CONTACT_EMAIL.*?</script>", home, flags=re.S)
    scr = m.group(0)
    atend = re.search(r"<!--atendimento-->.*?\n", home).group(0)

    return (cabeca + cab + "\n<main id=\"conteudo\">\n" + corpo + "\n</main>\n" + rod + "\n"
            + scr + "\n<script>\n" + js + "\n</script>\n" + atend)


# ---------------------------------------------------------------- utilidades
def fmt_data(d, fim=None):
    def um(x):
        p = x.split("-")
        if len(p) == 3:
            return f"{int(p[2])} {MESES[int(p[1]) - 1]} {p[0]}"
        if len(p) == 2:
            return f"{MESES[int(p[1]) - 1]} {p[0]}"
        return p[0]
    if fim:
        a, b = d.split("-"), fim.split("-")
        if a[0] == b[0] and a[1] == b[1] and len(a) == 3 and len(b) == 3:
            return f"{int(a[2])} a {int(b[2])} {MESES[int(a[1]) - 1]} {a[0]}"
        return f"{um(d)} a {um(fim)}"
    return um(d)


def fmt_h(h):
    if h is None:
        return ""
    if float(h).is_integer():
        return f"{int(h)} h"
    return f"{str(h).replace('.', ',')} h"


CSS_COMUM = r"""
.pg-hero{padding:calc(var(--header-height) + 56px) 0 48px;background:radial-gradient(ellipse at 15% 20%,rgba(var(--tint),.12) 0%,transparent 55%),radial-gradient(ellipse at 85% 10%,rgba(var(--tint2),.10) 0%,transparent 50%),var(--bg)}
.pg-hero .badge{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;font-size:.8rem;font-weight:600;color:var(--badge-text);background:rgba(var(--tint),.1);border:1px solid rgba(var(--tint),.25);margin-bottom:16px}
.pg-hero h1{font-size:clamp(2rem,5vw,3.2rem);line-height:1.15;margin-bottom:16px;color:var(--text)}
.pg-hero h1 span{background:linear-gradient(135deg,var(--grad-a),var(--grad-b));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.pg-hero .lead{font-size:1.1rem;color:var(--text-muted);max-width:720px}
.pg-acoes{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.numeros{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:14px;margin-top:36px}
.numero{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:18px 18px 16px;box-shadow:var(--shadow)}
.numero b{display:block;font-family:'Space Grotesk',sans-serif;font-size:2rem;line-height:1.1;color:var(--secondary)}
.numero span{font-size:.88rem;color:var(--text-muted)}
.pg-secao{padding:64px 0}
.pg-secao.alt{background:var(--bg-card);border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
.pg-secao h2{font-size:clamp(1.5rem,3.4vw,2.1rem);margin-bottom:8px;color:var(--text)}
.pg-secao .sub{color:var(--text-muted);margin-bottom:28px;max-width:720px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px}
.chip{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:8px 14px;border-radius:999px;border:1px solid var(--border);background:var(--bg-card);color:var(--text);font:inherit;font-size:.9rem;font-weight:600;cursor:pointer;transition:var(--transition)}
.chip:hover{border-color:var(--secondary)}
.chip[aria-pressed="true"]{background:var(--secondary);border-color:var(--secondary);color:#fff}
.chip .qt{font-size:.75rem;opacity:.8;font-weight:500}
[data-theme="terminal"] .chip[aria-pressed="true"]{background:#00ff41;border-color:#00ff41;color:#031a07}
[data-theme="dark"] .chip[aria-pressed="true"]{background:#2563eb;border-color:#2563eb}
.tag{display:inline-flex;align-items:center;gap:6px;font-size:.75rem;font-weight:600;padding:3px 10px;border-radius:999px;background:rgba(var(--tint),.1);color:var(--badge-text);border:1px solid rgba(var(--tint),.2);white-space:nowrap}
.cta-final{text-align:center;padding:56px 0}
.cta-final h2{margin-bottom:10px}
.cta-final p{color:var(--text-muted);margin:0 auto 20px;max-width:620px}
.cta-final .pg-acoes{justify-content:center}
main a.link{color:var(--secondary);font-weight:600}
@media (max-width:560px){.pg-hero{padding-top:calc(var(--header-height) + 32px)}.numero b{font-size:1.6rem}.pg-secao{padding:48px 0}}
"""


# ---------------------------------------------------------------- certificados
def pagina_certificados():
    itens = sorted(CERTIFICADOS, key=lambda c: c["data"], reverse=True)
    cont = Counter(c["tipo"] for c in itens)
    horas = sum(c.get("ch") or 0 for c in itens if c["tipo"] in ("curso", "evento", "formacao"))
    anos = sorted({c["data"][:4] for c in itens})
    por_ano = defaultdict(list)
    for c in itens:
        por_ano[c["data"][:4]].append(c)

    chips = [f'<button type="button" class="chip" data-filtro="todos" aria-pressed="true">Todos <span class="qt">{len(itens)}</span></button>']
    for t, (nome, ic) in TIPOS.items():
        if cont[t]:
            chips.append(f'<button type="button" class="chip" data-filtro="{t}" aria-pressed="false"><i class="fas {ic}" aria-hidden="true"></i>{nome} <span class="qt">{cont[t]}</span></button>')

    blocos = []
    for ano in sorted(por_ano, reverse=True):
        cards = []
        for c in por_ano[ano]:
            nome, ic = TIPOS[c["tipo"]]
            busca = " ".join([c["titulo"], c["inst"], c.get("nota", ""), nome, ano]).lower()
            meta = [f'<span><i class="far fa-calendar" aria-hidden="true"></i>{fmt_data(c["data"], c.get("fim"))}</span>']
            if c.get("ch"):
                meta.append(f'<span><i class="far fa-clock" aria-hidden="true"></i>{fmt_h(c["ch"])}</span>')
            nota = f'<p class="cert-nota">{e(c["nota"])}</p>' if c.get("nota") else ""
            cards.append(
                f'<li class="cert" data-tipo="{c["tipo"]}" data-busca="{e(busca)}">'
                f'<div class="cert-icone t-{c["tipo"]}" aria-hidden="true"><i class="fas {ic}"></i></div>'
                f'<div class="cert-corpo"><span class="tag">{nome[:-1] if nome.endswith("s") else nome}</span>'
                f'<h3>{e(c["titulo"])}</h3><p class="cert-inst">{e(c["inst"])}</p>{nota}'
                f'<div class="cert-meta">{"".join(meta)}</div></div></li>')
        blocos.append(f'<section class="cert-ano" data-ano="{ano}" aria-labelledby="ano-{ano}">'
                      f'<h2 id="ano-{ano}"><span>{ano}</span><small>{len(por_ano[ano])} {"item" if len(por_ano[ano]) == 1 else "itens"}</small></h2>'
                      f'<ol class="cert-lista">{"".join(cards)}</ol></section>')

    anos_nav = "".join(f'<a href="#ano-{a}">{a}</a>' for a in sorted(por_ano, reverse=True))

    corpo = f"""
<section class="pg-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-award" aria-hidden="true"></i>Certificados</span>
    <h1>Formação contínua em <span>IA, dados e saúde</span></h1>
    <p class="lead">Cursos, eventos, trabalhos apresentados, palestras, bancas e docência, do mais recente ao mais antigo. Aqui aparecem título, instituição, data e carga horária; os documentos originais eu envio quando alguém precisar comprovar.</p>
    <div class="numeros">
      <div class="numero"><b>{len(itens)}</b><span>registros desde {anos[0]}</span></div>
      <div class="numero"><b>{int(horas)} h</b><span>de cursos, eventos e especialização</span></div>
      <div class="numero"><b>{cont['curso']}</b><span>cursos concluídos</span></div>
      <div class="numero"><b>{cont['banca']}</b><span>bancas na UFMG</span></div>
    </div>
  </div>
</section>
<section class="pg-secao cert-secao">
  <div class="container">
    <div class="cert-ferramentas">
      <div class="chips" role="group" aria-label="Filtrar por tipo">{''.join(chips)}</div>
      <label class="busca"><i class="fas fa-search" aria-hidden="true"></i><span class="sr">Buscar certificado</span>
        <input type="search" id="certBusca" placeholder="Buscar por tema ou instituição" autocomplete="off"></label>
    </div>
    <div class="anos-nav" role="navigation" aria-label="Ir para o ano">{anos_nav}</div>
    <p class="cert-contagem" id="certContagem" role="status" aria-live="polite">{len(itens)} registros</p>
    {''.join(blocos)}
    <p class="cert-vazio" id="certVazio" hidden>Nenhum registro com esse filtro. <button type="button" class="link-btn" id="certLimpar">Ver todos</button></p>
    <p class="cert-rodape"><i class="fas fa-shield-halved" aria-hidden="true"></i>Os PDFs dos certificados não ficam no site, porque trazem dados pessoais. Para comprovar algum item, escreva para <a class="link" href="mailto:serufo@ufmg.br?subject=Comprova%C3%A7%C3%A3o%20de%20certificado">serufo@ufmg.br</a>. O currículo completo está no <a class="link" href="https://lattes.cnpq.br/6493186083666611" target="_blank" rel="noopener">Lattes</a>.</p>
  </div>
</section>
<section class="cta-final">
  <div class="container">
    <h2>Quer ver a trajetória completa?</h2>
    <p>O portfólio junta formação, carreira, pesquisa, docência e o conteúdo aberto numa linha do tempo.</p>
    <div class="pg-acoes"><a class="btn btn-primary" href="../portfolio/"><i class="fas fa-route" aria-hidden="true"></i><span>Ver portfólio</span></a><a class="btn btn-outline" href="../consultoria/"><span>Consultoria em IA</span></a></div>
  </div>
</section>"""

    css = CSS_COMUM + r"""
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.cert-ferramentas{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:flex-start;justify-content:space-between}
.cert-ferramentas .chips{margin-bottom:0;flex:1 1 520px}
.busca{position:relative;flex:0 1 300px;min-width:min(260px,100%)}
.busca i{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--text-muted);font-size:.9rem}
.busca input{width:100%;min-height:44px;padding:10px 14px 10px 38px;border-radius:999px;border:1px solid var(--border);background:var(--bg-card);color:var(--text);font:inherit;font-size:.95rem}
.busca input:focus{outline:2px solid var(--secondary);outline-offset:1px}
.anos-nav{display:flex;flex-wrap:wrap;gap:6px;margin:18px 0 6px}
.anos-nav a{font-size:.82rem;font-weight:600;padding:4px 10px;border-radius:8px;border:1px solid var(--border);color:var(--text-muted)}
.anos-nav a:hover{border-color:var(--secondary);color:var(--secondary)}
.cert-contagem{font-size:.85rem;color:var(--text-muted);margin:6px 0 10px}
.cert-ano{position:relative;padding-left:28px;margin-top:22px}
.cert-ano::before{content:"";position:absolute;left:8px;top:14px;bottom:0;width:2px;background:linear-gradient(var(--secondary),transparent)}
.cert-ano h2{position:relative;display:flex;align-items:baseline;gap:10px;font-size:1.5rem;margin-bottom:12px;scroll-margin-top:calc(var(--header-height) + 16px)}
.cert-ano h2::before{content:"";position:absolute;left:-26px;top:.45em;width:14px;height:14px;border-radius:50%;background:var(--secondary);box-shadow:0 0 0 4px rgba(var(--tint),.18)}
.cert-ano h2 small{font-size:.8rem;font-weight:500;color:var(--text-muted);font-family:Inter,system-ui,sans-serif}
.cert-lista{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:12px}
.cert{display:flex;gap:14px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:16px;box-shadow:var(--shadow);transition:var(--transition);min-width:0}
.cert:hover{transform:translateY(-2px);box-shadow:var(--shadow-lg);border-color:rgba(var(--tint),.4)}
.cert-icone{flex:0 0 42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:rgba(var(--tint),.12);color:var(--secondary);font-size:1.05rem}
.cert-icone.t-banca,.cert-icone.t-palestra,.cert-icone.t-trabalho{background:rgba(var(--tint2),.14);color:var(--accent)}
.cert-icone.t-formacao,.cert-icone.t-docencia{background:rgba(245,158,11,.14);color:#b45309}
[data-theme="dark"] .cert-icone.t-formacao,[data-theme="dark"] .cert-icone.t-docencia{color:#fbbf24}
[data-theme="terminal"] .cert-icone{background:rgba(0,255,65,.1)!important;color:#00ff41!important}
.cert-corpo{min-width:0}
.cert h3{font-size:1rem;line-height:1.35;margin:6px 0 4px;color:var(--text);overflow-wrap:anywhere}
.cert-inst{font-size:.88rem;color:var(--text-muted);line-height:1.45}
.cert-nota{font-size:.84rem;color:var(--text);opacity:.85;margin-top:4px;line-height:1.45}
.cert-meta{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:8px;font-size:.8rem;color:var(--text-muted)}
.cert-meta i{margin-right:5px}
.cert-vazio{padding:24px 0;color:var(--text-muted)}
.link-btn{background:none;border:0;color:var(--secondary);font:inherit;font-weight:600;cursor:pointer;text-decoration:underline}
.cert-rodape{margin-top:36px;padding:16px 18px;border-radius:var(--radius);border:1px dashed var(--border);color:var(--text-muted);font-size:.9rem}
.cert-rodape i{color:var(--secondary);margin-right:8px}
[hidden]{display:none!important}
@media (max-width:560px){.cert-ano{padding-left:20px}.cert-ano::before{left:4px}.cert-ano h2::before{left:-21px;width:12px;height:12px}.cert{padding:14px;gap:12px}.cert-icone{flex-basis:36px;height:36px;font-size:.95rem}}
"""
    js = r"""
(function(){
  var chips=[].slice.call(document.querySelectorAll('.chip[data-filtro]'));
  var itens=[].slice.call(document.querySelectorAll('.cert'));
  var anos=[].slice.call(document.querySelectorAll('.cert-ano'));
  var busca=document.getElementById('certBusca'), cont=document.getElementById('certContagem'), vazio=document.getElementById('certVazio');
  var filtro='todos';
  function sem(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
  function aplicar(){
    var q=sem(busca.value.trim()), n=0;
    itens.forEach(function(li){
      var ok=(filtro==='todos'||li.dataset.tipo===filtro)&&(!q||sem(li.dataset.busca).indexOf(q)!==-1);
      li.hidden=!ok; if(ok) n++;
    });
    anos.forEach(function(s){
      var vis=s.querySelectorAll('.cert:not([hidden])').length; s.hidden=!vis;
      var sm=s.querySelector('h2 small'); if(sm) sm.textContent=vis+(vis===1?' item':' itens');
    });
    document.querySelectorAll('.anos-nav a').forEach(function(a){
      var s=document.querySelector('.cert-ano[data-ano="'+a.textContent+'"]'); a.hidden=!!(s&&s.hidden);
    });
    cont.textContent=n+(n===1?' registro':' registros'); vazio.hidden=n>0;
  }
  chips.forEach(function(c){c.addEventListener('click',function(){
    filtro=c.dataset.filtro; chips.forEach(function(x){x.setAttribute('aria-pressed',String(x===c));}); aplicar();
  });});
  busca.addEventListener('input',aplicar);
  document.getElementById('certLimpar').addEventListener('click',function(){busca.value='';chips[0].click();});
  var h=(location.hash||'').replace('#','');
  if(h&&document.querySelector('.chip[data-filtro="'+h+'"]')) document.querySelector('.chip[data-filtro="'+h+'"]').click();
})();
"""
    pagina = moldura("Certificados | Serufo",
                     "Cursos, eventos, trabalhos, palestras, bancas e docência de José Carlos Serufo Filho em IA, dados e saúde.",
                     "certificados/", "certificados", corpo, css, js)
    os.makedirs(os.path.join(RAIZ, "certificados"), exist_ok=True)
    with open(os.path.join(RAIZ, "certificados", "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina)
    return len(itens), cont, horas


def autores_html(lista):
    """Autores em ordem, com o nome do Serufo em destaque."""
    partes = []
    for a in lista:
        partes.append(f"<strong>{e(a)}</strong>" if a == "José Carlos Serufo Filho" else e(a))
    return ", ".join(partes)


def blocos_publicacoes():
    """Mapa das linhas (anos e quantidade) e um bloco por linha, do mais novo ao mais antigo."""
    mapa, blocos = [], []
    for ln in LINHAS_PESQUISA:
        itens = sorted((p for p in PUBLICACOES if p["linha"] == ln["id"]), key=lambda p: p["ano"], reverse=True)
        if not itens:
            continue
        anos = sorted({p["ano"] for p in itens})
        periodo = anos[0] if len(anos) == 1 else f"{anos[0]}–{anos[-1]}"
        mapa.append(f'<a class="pub-mapa-item" href="#linha-{ln["id"]}"><i class="fas {ln["ic"]}" aria-hidden="true"></i>'
                    f'<span><b>{e(ln["nome"])}</b><small>{periodo} · {len(itens)} {"trabalho" if len(itens) == 1 else "trabalhos"}</small></span></a>')
        lis = []
        for p in itens:
            aut = f'<p class="pub-autores">{autores_html(p["autores"])}</p>' if p.get("autores") else ""
            res = f'<p class="pub-resumo">{e(p["resumo"])}</p>' if p.get("resumo") else ""
            botoes = [f'<a class="pub-btn" href="{e(u)}" target="_blank" rel="noopener">{e(r)} <i class="fas fa-arrow-up-right-from-square" aria-hidden="true"></i></a>'
                      for r, u in p.get("links", [])]
            caso = ESTUDOS_DE_CASO.get(p.get("caso") or "")
            if caso and caso[1]:
                botoes.insert(0, f'<a class="pub-btn pub-btn-caso" href="{e(caso[1])}">{e(caso[0])} <i class="fas fa-arrow-right" aria-hidden="true"></i></a>')
            bt = f'<div class="pub-acoes">{"".join(botoes)}</div>' if botoes else ""
            lis.append(f'<li class="pub"><div class="pub-topo"><span class="mini-ano">{p["ano"]}</span>'
                       f'<span class="pub-tipo t-{p["tipo"]}">{e(TIPOS_PUB[p["tipo"]])}</span></div>'
                       f'<h4>{e(p["titulo"])}</h4>{aut}<p class="pub-onde">{e(p["onde"])}</p>{res}{bt}</li>')
        blocos.append(f'<article class="pub-linha" id="linha-{ln["id"]}"><div class="pub-linha-topo"><div class="pilar-ic"><i class="fas {ln["ic"]}" aria-hidden="true"></i></div>'
                      f'<div><h3>{e(ln["nome"])}</h3><p>{e(ln["texto"])}</p></div></div><ol class="pub-lista">{"".join(lis)}</ol></article>')
    return "".join(blocos), "".join(mapa)


# ---------------------------------------------------------------- portfólio
def pagina_portfolio(n_cert, cont, horas):
    n_series, n_guias = contar_conteudo()
    anos_carreira = 2026 - 2003

    pilares = [
        ("fa-flask", "Pesquisa", "IA para predição de desfechos clínicos, qualidade e imputação de dados clínicos, registro eletrônico de saúde.",
         "#publicacoes", "Publicações e projetos"),
        ("fa-chalkboard-user", "Docência", "Professor voluntário na pós da Medicina UFMG, aulas e materiais abertos, bancas de mestrado e doutorado.",
         "../aulas/", "Aulas e materiais"),
        ("fa-diagram-project", "Produtos de dados", "Diretor de tecnologia em saúde: BI, modelos preditivos e governança, da arquitetura ao uso no dia a dia.",
         "../consultoria/", "Consultoria"),
        ("fa-bullhorn", "Conteúdo aberto", f"{n_series} séries diárias e {n_guias} guias gratuitos sobre IA responsável para a saúde e o trabalho.",
         "../series/", "Ver séries"),
    ]
    pil_html = "".join(
        f'<article class="pilar"><div class="pilar-ic"><i class="fas {ic}" aria-hidden="true"></i></div>'
        f'<h3>{t}</h3><p>{e(tx)}</p><a class="link" href="{href}">{lk} <i class="fas fa-arrow-right" aria-hidden="true"></i></a></article>'
        for ic, t, tx, href, lk in pilares)

    destaques = [
        ("fa-microphone", "Palestra · nov 2026", "O que a IA aprende com os dados, e o que ela aprende errado?",
         "XI Encontro de Pesquisa do PPG em Infectologia e Medicina Tropical, UFMG"),
        ("fa-scale-balanced", "Banca · jul 2026", "Defesa de doutorado em Bioinformática",
         "Língua franca para laboratórios com projeto conceitual, UFMG"),
        ("fa-file-lines", "Artigo · 2025", "kNN na imputação de dados clínicos",
         "40º Simpósio Brasileiro de Banco de Dados (SBBD)"),
        ("fa-graduation-cap", "Atualização · dez 2026", "IA aplicada à saúde, 45 h, desempenho de 100%",
         "Fiocruz, Campus Virtual"),
    ]
    dst_html = "".join(
        f'<article class="destaque"><span class="tag"><i class="fas {ic}" aria-hidden="true"></i>{e(k)}</span>'
        f'<h3>{e(t)}</h3><p>{e(s)}</p></article>' for ic, k, t, s in destaques)

    cont_cat = Counter(x["cat"] for x in LINHA_DO_TEMPO)
    chips = [f'<button type="button" class="chip" data-cat="todos" aria-pressed="true">Tudo <span class="qt">{len(LINHA_DO_TEMPO)}</span></button>']
    for k, (nome, ic) in CATEGORIAS.items():
        chips.append(f'<button type="button" class="chip" data-cat="{k}" aria-pressed="false"><i class="fas {ic}" aria-hidden="true"></i>{nome} <span class="qt">{cont_cat[k]}</span></button>')

    por_ano = defaultdict(list)
    for x in LINHA_DO_TEMPO:
        por_ano[x["ano"]].append(x)
    lt = []
    for ano in sorted(por_ano, reverse=True):
        evs = "".join(
            f'<li class="ev c-{x["cat"]}" data-cat="{x["cat"]}"><span class="ev-cat"><i class="fas {CATEGORIAS[x["cat"]][1]}" aria-hidden="true"></i>{CATEGORIAS[x["cat"]][0]}</span>'
            f'<h4>{e(x["titulo"])}</h4><p>{e(x["texto"].format(series=n_series, guias=n_guias))}</p></li>'
            for x in por_ano[ano])
        lt.append(f'<li class="lt-ano" data-ano="{ano}"><div class="lt-marca"><span>{ano}</span></div><ol class="lt-eventos">{evs}</ol></li>')

    palestras = [c for c in CERTIFICADOS if c["tipo"] in ("palestra", "trabalho")]
    bancas = [c for c in CERTIFICADOS if c["tipo"] == "banca"]

    def mini(c):
        nota = f' · {e(c["nota"])}' if c.get("nota") else ""
        return (f'<li><span class="mini-ano">{c["data"][:4]}</span><div><b>{e(c["titulo"])}</b>'
                f'<small>{e(c["inst"])}{nota}</small></div></li>')

    pubs_html, mapa_html = blocos_publicacoes()

    corpo = f"""
<section class="pg-hero">
  <div class="container hero-grid">
    <div>
      <span class="badge"><i class="fas fa-route" aria-hidden="true"></i>Portfólio</span>
      <h1>Da ciência da computação <span>à IA na saúde</span></h1>
      <p class="lead">Sou José Carlos Serufo Filho, professor e pesquisador em IA e Informática em Saúde, doutor pela UFMG. Uno pesquisa, gestão de tecnologia em saúde e ensino aberto para levar IA útil e responsável à prática.</p>
      <div class="pg-acoes">
        <a class="btn btn-primary" href="../certificados/"><i class="fas fa-award" aria-hidden="true"></i><span>Ver certificados</span></a>
        <a class="btn btn-outline" href="../consultoria/"><span>Conversar sobre um projeto</span></a>
        <a class="btn btn-outline" href="https://lattes.cnpq.br/6493186083666611" target="_blank" rel="noopener"><i class="fas fa-graduation-cap" aria-hidden="true"></i><span>Lattes</span></a>
      </div>
    </div>
    <aside class="cartao-id" aria-label="Resumo">
      <div class="cartao-topo"><i class="fas fa-brain" aria-hidden="true"></i><div><b>Serufo</b><span>IA e Informática em Saúde</span></div></div>
      <ul>
        <li><i class="fas fa-graduation-cap" aria-hidden="true"></i>Doutor em Infectologia e Medicina Tropical, UFMG</li>
        <li><i class="fas fa-laptop-code" aria-hidden="true"></i>Bacharel em Ciência da Computação, UFMG</li>
        <li><i class="fas fa-notes-medical" aria-hidden="true"></i>Especialista em Informática em Saúde, UNIFESP</li>
        <li><i class="fas fa-location-dot" aria-hidden="true"></i>Belo Horizonte, atendimento remoto</li>
      </ul>
    </aside>
  </div>
  <div class="container">
    <div class="numeros">
      <div class="numero"><b>{anos_carreira}+</b><span>anos com tecnologia</span></div>
      <div class="numero"><b>{n_series}</b><span>séries publicadas</span></div>
      <div class="numero"><b>{n_guias}</b><span>guias abertos</span></div>
      <div class="numero"><b>{n_cert}</b><span>certificados e registros</span></div>
      <div class="numero"><b>{cont['banca']}</b><span>bancas na UFMG</span></div>
    </div>
  </div>
</section>

<section class="pg-secao" id="atuacao">
  <div class="container">
    <h2>O que eu faço</h2>
    <p class="sub">Quatro frentes que se alimentam: a pesquisa vira aula, a aula vira série, e a prática em gestão de saúde dá os exemplos.</p>
    <div class="pilares">{pil_html}</div>
  </div>
</section>

<section class="pg-secao alt" id="destaques">
  <div class="container">
    <h2>Destaques recentes</h2>
    <p class="sub">O que aconteceu de mais importante em 2025 e 2026.</p>
    <div class="destaques">{dst_html}</div>
    <a class="caso-card" href="../globin/">
      <img src="../globin/img/tela-inicial.webp" alt="" width="540" height="960" loading="lazy">
      <div><span class="tag"><i class="fas fa-gamepad" aria-hidden="true"></i>Estudo de caso · 2017–2018</span>
      <h3>GLOBIN: app em forma de jogo para jovens com doença falciforme</h3>
      <p>Codesign com 21 jovens, as telas reais do app e uma demonstração de como ele funcionava.</p>
      <span class="link">Ver o estudo de caso <i class="fas fa-arrow-right" aria-hidden="true"></i></span></div>
    </a>
    <a class="caso-card" href="../avatares-inteligentes/">
      <img src="../avatares-inteligentes/img/avatar-poster.webp" alt="" width="848" height="480" loading="lazy">
      <div><span class="tag"><i class="fas fa-user-doctor" aria-hidden="true"></i>Jornada de Saúde Digital da SBIS · 2025</span>
      <h3>Avatares inteligentes para engajar pacientes no tratamento</h3>
      <p>Um avatar que só responde com informação clínica válida: LLM, RAG e checagem da validade de cada documento, com vídeo.</p>
      <span class="link">Ver o resumo e o vídeo <i class="fas fa-arrow-right" aria-hidden="true"></i></span></div>
    </a>
  </div>
</section>

<section class="pg-secao" id="trajetoria">
  <div class="container">
    <h2>Linha do tempo</h2>
    <p class="sub">De 2003 até hoje. Filtre pelo que interessa.</p>
    <div class="chips" role="group" aria-label="Filtrar a linha do tempo">{''.join(chips)}</div>
    <ol class="lt">{''.join(lt)}</ol>
  </div>
</section>

<section class="pg-secao alt" id="academico">
  <div class="container">
    <div class="duas">
      <div>
        <h2>Palestras e trabalhos</h2>
        <ul class="mini">{''.join(mini(c) for c in palestras)}</ul>
      </div>
      <div>
        <h2>Bancas</h2>
        <ul class="mini">{''.join(mini(c) for c in bancas)}</ul>
      </div>
    </div>
  </div>
</section>

<section class="pg-secao" id="publicacoes">
  <div class="container">
    <h2>Publicações e projetos</h2>
    <p class="sub">{len(PUBLICACOES)} trabalhos em {len(LINHAS_PESQUISA)} linhas de pesquisa, do mestrado ao pós-doutorado. Toque numa linha para ir direto a ela.</p>
    <div class="pub-mapa" role="navigation" aria-label="Linhas de pesquisa">{mapa_html}</div>
    <div class="pub-linhas">{pubs_html}</div>
    <p class="pub-mais"><a class="link" href="https://orcid.org/0000-0002-5758-687X" target="_blank" rel="noopener">Ver a lista completa no ORCID <i class="fas fa-arrow-right" aria-hidden="true"></i></a> <a class="link" href="https://lattes.cnpq.br/6493186083666611" target="_blank" rel="noopener">Currículo Lattes <i class="fas fa-arrow-right" aria-hidden="true"></i></a></p>
  </div>
</section>

<section class="cta-final">
  <div class="container">
    <h2>Vamos trabalhar juntos?</h2>
    <p>Consultoria em IA para saúde, aulas, palestras e bancas. A primeira conversa é gratuita.</p>
    <div class="pg-acoes"><a class="btn btn-primary" href="../consultoria/"><i class="fas fa-calendar-check" aria-hidden="true"></i><span>Pedir uma conversa</span></a><a class="btn btn-outline" href="mailto:serufo@ufmg.br"><i class="fas fa-envelope" aria-hidden="true"></i><span>serufo@ufmg.br</span></a></div>
  </div>
</section>"""

    css = CSS_COMUM + r"""
.hero-grid{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:36px;align-items:center}
.cartao-id{background:var(--bg-card);border:1px solid var(--border);border-radius:calc(var(--radius) + 4px);padding:22px;box-shadow:var(--shadow-lg);position:relative;overflow:hidden}
.cartao-id::before{content:"";position:absolute;inset:0 0 auto 0;height:5px;background:linear-gradient(90deg,var(--grad-a),var(--grad-b))}
.cartao-topo{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.cartao-topo>i{width:48px;height:48px;border-radius:14px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,var(--grad-a),var(--grad-b));color:#fff;font-size:1.3rem}
[data-theme="terminal"] .cartao-topo>i{color:#031a07}
.cartao-topo b{display:block;font-family:'Space Grotesk',sans-serif;font-size:1.2rem;color:var(--text)}
.cartao-topo span{font-size:.85rem;color:var(--text-muted)}
.cartao-id ul{list-style:none;display:grid;gap:10px}
.cartao-id li{display:flex;gap:10px;font-size:.9rem;color:var(--text);line-height:1.45}
.cartao-id li i{color:var(--secondary);margin-top:3px;width:16px;text-align:center}
.pilares{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:16px}
.pilar{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow);display:flex;flex-direction:column;gap:10px;transition:var(--transition)}
.pilar:hover{transform:translateY(-3px);box-shadow:var(--shadow-lg)}
.pilar-ic{width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:rgba(var(--tint),.12);color:var(--secondary);font-size:1.15rem}
.pilar h3{font-size:1.15rem;color:var(--text)}
.pilar p{color:var(--text-muted);font-size:.93rem;flex:1}
.caso-card{display:grid;grid-template-columns:120px minmax(0,1fr);gap:20px;align-items:center;margin-top:16px;padding:16px 20px;border:1px solid var(--border);border-radius:var(--radius);background:var(--bg);color:var(--text);text-decoration:none;transition:var(--transition)}
.caso-card:hover{border-color:var(--secondary);box-shadow:var(--shadow)}
.caso-card img{width:120px;height:160px;object-fit:cover;object-position:top;border-radius:12px}
.caso-card h3{font-size:1.15rem;margin:8px 0 4px}
.caso-card p{color:var(--text-muted);font-size:.93rem;margin-bottom:6px}
.caso-card .link{color:var(--secondary);font-weight:600}
@media (max-width:480px){.caso-card{grid-template-columns:80px minmax(0,1fr);gap:14px;padding:14px}.caso-card .tag{white-space:normal}.caso-card img{width:80px;height:110px}}
.destaques{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:14px}
.destaque{border:1px solid var(--border);border-radius:var(--radius);padding:20px;background:var(--bg);position:relative}
.destaque h3{font-size:1.05rem;margin:12px 0 6px;color:var(--text);line-height:1.35}
.destaque p{font-size:.88rem;color:var(--text-muted);line-height:1.5}
.lt{list-style:none;position:relative;margin-top:8px}
.lt::before{content:"";position:absolute;left:44px;top:6px;bottom:6px;width:2px;background:linear-gradient(var(--secondary),rgba(var(--tint),.15))}
.lt-ano{display:grid;grid-template-columns:90px minmax(0,1fr);gap:0 18px;padding:6px 0 14px}
.lt-marca{position:relative;z-index:1}
.lt-marca span{display:inline-block;min-width:90px;text-align:center;padding:6px 0;border-radius:999px;font-family:'Space Grotesk',sans-serif;font-weight:700;background:var(--bg-card);border:2px solid var(--secondary);color:var(--secondary)}
.lt-eventos{list-style:none;display:grid;gap:10px}
.ev{background:var(--bg-card);border:1px solid var(--border);border-left:4px solid var(--secondary);border-radius:12px;padding:14px 16px;box-shadow:var(--shadow)}
.ev h4{font-size:1rem;margin:6px 0 4px;color:var(--text);line-height:1.35}
.ev p{font-size:.88rem;color:var(--text-muted);line-height:1.5}
.ev-cat{display:inline-flex;align-items:center;gap:6px;font-size:.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--text-muted)}
.ev.c-pesquisa{border-left-color:var(--accent)}
.ev.c-formacao{border-left-color:#d97706}
.ev.c-docencia{border-left-color:#0891b2}
.ev.c-conteudo{border-left-color:#db2777}
[data-theme="terminal"] .ev{border-left-color:#00ff41!important}
.duas{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:28px 40px}
.duas h2,.pubs h2{font-size:1.4rem;margin-bottom:14px}
.pubs{margin-top:36px}
.mini{list-style:none;display:grid;gap:10px}
.mini li{display:flex;gap:14px;align-items:flex-start;padding:12px 14px;border:1px solid var(--border);border-radius:12px;background:var(--bg)}
.mini-ano{flex:0 0 auto;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:.85rem;padding:3px 9px;border-radius:8px;background:rgba(var(--tint),.12);color:var(--badge-text)}
.mini b{display:block;font-size:.95rem;line-height:1.4;color:var(--text);overflow-wrap:anywhere}
.mini small{display:block;font-size:.83rem;color:var(--text-muted);line-height:1.45;margin-top:2px}
.pubs p{margin-top:12px}
.pub-mapa{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:10px;margin:6px 0 26px}
.pub-mapa-item{display:flex;gap:12px;align-items:center;padding:12px 14px;border:1px solid var(--border);border-radius:12px;background:var(--bg-card);text-decoration:none;color:var(--text);transition:var(--transition)}
.pub-mapa-item:hover{border-color:var(--secondary);transform:translateY(-2px)}
.pub-mapa-item>i{color:var(--secondary);font-size:1.1rem;width:22px;text-align:center}
.pub-mapa-item b{display:block;font-size:.92rem;line-height:1.3}
.pub-mapa-item small{display:block;font-size:.8rem;color:var(--text-muted)}
.pub-linhas{display:grid;gap:22px}
.pub-linha{border:1px solid var(--border);border-radius:calc(var(--radius) + 2px);background:var(--bg-card);padding:20px;box-shadow:var(--shadow);scroll-margin-top:90px}
.pub-linha-topo{display:flex;gap:14px;align-items:flex-start;margin-bottom:14px}
.pub-linha-topo .pilar-ic{flex:0 0 auto}
.pub-linha h3{font-size:1.15rem;color:var(--text);line-height:1.3}
.pub-linha-topo p{font-size:.9rem;color:var(--text-muted);margin-top:3px}
.pub-lista{list-style:none;display:grid;gap:12px;position:relative;padding-left:18px;border-left:2px solid rgba(var(--tint),.25);margin-left:22px}
.pub{position:relative;padding:14px 16px;border:1px solid var(--border);border-radius:12px;background:var(--bg)}
.pub::before{content:"";position:absolute;left:-26px;top:20px;width:12px;height:12px;border-radius:50%;background:var(--secondary);border:2px solid var(--bg-card)}
.pub-topo{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.pub-tipo{font-size:.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--text-muted)}
.pub h4{font-size:1rem;line-height:1.4;margin:8px 0 4px;color:var(--text);overflow-wrap:anywhere}
.pub-autores,.pub-onde{font-size:.85rem;color:var(--text-muted);line-height:1.45;overflow-wrap:anywhere}
.pub-autores strong{color:var(--text)}
.pub-onde{font-style:italic}
.pub-resumo{font-size:.9rem;color:var(--text);line-height:1.55;margin-top:8px}
.pub-acoes{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.pub-btn{display:inline-flex;align-items:center;gap:6px;font-size:.84rem;font-weight:600;padding:6px 12px;border-radius:999px;border:1px solid var(--border);color:var(--secondary);text-decoration:none;background:var(--bg-card)}
.pub-btn:hover{border-color:var(--secondary)}
.pub-btn-caso{background:linear-gradient(135deg,var(--grad-a),var(--grad-b));color:#fff;border:0}
[data-theme="terminal"] .pub-btn-caso{color:#031a07}
.pub-btn i{font-size:.75rem}
.pub-mais{margin-top:18px;display:flex;flex-wrap:wrap;gap:8px 22px}
[hidden]{display:none!important}
@media (max-width:860px){.hero-grid{grid-template-columns:1fr}}
@media (max-width:560px){.pub-linha{padding:16px}.pub-lista{margin-left:6px;padding-left:14px}.pub::before{left:-22px}.lt::before{left:6px}.lt-ano{grid-template-columns:1fr;padding-left:22px}.lt-marca{margin:0 0 8px -22px}.lt-marca span{min-width:0;padding:4px 14px}.cartao-id{padding:18px}}
"""
    js = r"""
(function(){
  var chips=[].slice.call(document.querySelectorAll('.chip[data-cat]'));
  var evs=[].slice.call(document.querySelectorAll('.ev')), anos=[].slice.call(document.querySelectorAll('.lt-ano'));
  chips.forEach(function(c){c.addEventListener('click',function(){
    var f=c.dataset.cat; chips.forEach(function(x){x.setAttribute('aria-pressed',String(x===c));});
    evs.forEach(function(ev){ev.hidden=!(f==='todos'||ev.dataset.cat===f);});
    anos.forEach(function(a){a.hidden=!a.querySelector('.ev:not([hidden])');});
  });});
})();
"""
    pagina = moldura("Portfólio | Serufo",
                     "Trajetória, pesquisa, docência, bancas, palestras e conteúdo aberto de José Carlos Serufo Filho, professor e pesquisador em IA e Informática em Saúde.",
                     "portfolio/", "portfolio", corpo, css, js)
    os.makedirs(os.path.join(RAIZ, "portfolio"), exist_ok=True)
    with open(os.path.join(RAIZ, "portfolio", "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina)


if __name__ == "__main__":
    n, cont, horas = pagina_certificados()
    pagina_portfolio(n, cont, horas)
    print(f"certificados/index.html: {n} registros, {int(horas)} h; portfolio/index.html ok")
