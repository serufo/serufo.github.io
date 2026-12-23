"""Gera as páginas das aulas "Conceitos de IA".

Uso: python3 -I gerar.py <pasta_saida> <modo>
  modo "site":   caminhos relativos para aulas/conceitos-de-ia/ do repositório
  modo "previa": página privada de prévia, com links absolutos para o site
"""
import html
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aulas_conteudo import AULAS, MODULOS, PLANO  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
saida, modo = sys.argv[1], sys.argv[2]
PREVIA = modo == "previa"
os.makedirs(saida, exist_ok=True)

if PREVIA:
    CSS = ["styles.css", "conceitos.css"]
    AULAS_URL = "https://serufo.github.io/aulas/"
    SITE = "https://serufo.github.io/"
else:
    CSS = ["../styles.css?v=conceitos1", "conceitos.css?v=2"]
    AULAS_URL = "../"
    SITE = "../../"
SERIE_URL = SITE + "series/revisao-completa-em-ia.html"
CANON = "https://serufo.github.io/aulas/conceitos-de-ia/"
e = html.escape


def arq(n):
    return f"aula-{n:02d}.html"


def cabeca(titulo, descricao, canonical):
    links = "\n".join(f'  <link rel="stylesheet" href="{c}" />' for c in CSS)
    robots = '<meta name="robots" content="noindex" />' if PREVIA else ""
    busca = ('<meta name="claude:search" content="Prévia privada das aulas curtas de conceitos de IA '
             'para a seção Aulas do site do Prof. Serufo: plano de 18 aulas em 6 módulos e as primeiras '
             'aulas prontas, com testes rápidos e exemplos de saúde. Visual escuro com verde, como o site." />'
             if PREVIA else "")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(titulo)}</title>
  {busca}
  {robots}
  <meta name="description" content="{e(descricao)}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="article" />
  <meta property="og:locale" content="pt_BR" />
  <meta property="og:title" content="{e(titulo)}" />
  <meta property="og:description" content="{e(descricao)}" />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%230d9488'/%3E%3Ctext x='50%25' y='54%25' dominant-baseline='middle' text-anchor='middle' font-family='Inter,system-ui,sans-serif' font-size='32' font-weight='800' fill='white'%3ES%3C/text%3E%3C/svg%3E" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
{links}
</head>
<body>
  <header class="navbar" id="navbar">
    <div class="nav-container">
      <div class="nav-brand">
        <a href="{AULAS_URL}" class="logo">
          <span class="logo-badge" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg></span>
          <span>Prof. Serufo</span>
        </a>
        <a href="{SITE}" class="nav-portfolio-link" title="Voltar ao site principal">← Site principal</a>
      </div>
      <nav class="nav-links" id="navLinks" aria-label="Navegação principal">
        <a href="{AULAS_URL}" class="nav-link">Início das aulas</a>
        <a href="{AULAS_URL}#ia-saude" class="nav-link">IA e saúde</a>
        <a href="index.html" class="nav-link active">Conceitos de IA</a>
        <a href="{AULAS_URL}#outros" class="nav-link">Todos os materiais</a>
        <a href="{SITE}#captura" class="nav-link nav-cta">Resumo semanal</a>
      </nav>
      <button type="button" class="menu-toggle" id="menuToggle" aria-label="Abrir menu" aria-expanded="false" aria-controls="navLinks"><span></span><span></span><span></span></button>
    </div>
  </header>
{'<p class="aviso-previa">Prévia privada: estas aulas ainda não estão no site.</p>' if PREVIA else ''}
"""


RODAPE = """
  <footer class="footer">
    <div class="container">
      <p>© <span id="year"></span> Prof. José Carlos Serufo Filho · <a href="mailto:serufo@ufmg.br" class="footer-link">serufo@ufmg.br</a></p>
      <p class="footer-note"><a href="{site}" class="footer-link">Voltar ao site principal</a></p>
    </div>
  </footer>
  <script>
  {{
    const b = document.getElementById('menuToggle'), n = document.getElementById('navLinks');
    b.addEventListener('click', () => {{ const o = n.classList.toggle('open'); b.classList.toggle('active', o); b.setAttribute('aria-expanded', String(o)); }});
    document.getElementById('year').textContent = new Date().getFullYear();
  }}
  </script>
{extra}
</body>
</html>
"""

DEMO_JS = """<script>
{
  const L = 10, C = 18, grade = document.getElementById('grade'), saida = document.getElementById('saida');
  const ori = [4, 2], dst = [4, 15];
  const parede = (r, c) => c === 9 && r <= 7;
  const cel = [];
  for (let r = 0; r < L; r++) for (let c = 0; c < C; c++) { const i = document.createElement('i'); grade.appendChild(i); cel.push(i); }
  const at = (r, c) => cel[r * C + c];
  let timer = null;
  function limpar() {
    clearInterval(timer);
    for (let r = 0; r < L; r++) for (let c = 0; c < C; c++) at(r, c).className = parede(r, c) ? 'p' : '';
    at(...ori).className = 'o'; at(...dst).className = 'd';
  }
  function buscar(usaH) {
    const h = (r, c) => usaH ? Math.abs(r - dst[0]) + Math.abs(c - dst[1]) : 0;
    const g = {}, pai = {}, aberto = [[h(...ori), 0, ori]], ordem = [], fechado = new Set();
    g[ori] = 0;
    while (aberto.length) {
      aberto.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
      const [, gc, [r, c]] = aberto.shift();
      const k = r + ',' + c;
      if (fechado.has(k)) continue;
      fechado.add(k); ordem.push([r, c]);
      if (r === dst[0] && c === dst[1]) break;
      for (const [dr, dc] of [[1,0],[-1,0],[0,1],[0,-1]]) {
        const nr = r + dr, nc = c + dc;
        if (nr < 0 || nc < 0 || nr >= L || nc >= C || parede(nr, nc)) continue;
        const nk = nr + ',' + nc, ng = gc + 1;
        if (g[nk] === undefined || ng < g[nk]) { g[nk] = ng; pai[nk] = k; aberto.push([ng + h(nr, nc), ng, [nr, nc]]); }
      }
    }
    const cam = []; let k = dst.join(',');
    while (pai[k]) { cam.push(k.split(',').map(Number)); k = pai[k]; }
    return { ordem, cam, custo: g[dst.join(',')] };
  }
  function rodar(usaH) {
    limpar();
    const { ordem, cam, custo } = buscar(usaH), nome = usaH ? 'A*' : 'Dijkstra';
    const fim = () => {
      cam.forEach(([r, c]) => { if (!(r === dst[0] && c === dst[1])) at(r, c).className = 'c'; });
      saida.textContent = nome + ' explorou ' + ordem.length + ' casas e achou um caminho de ' + custo + ' passos.';
    };
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
      ordem.forEach(([r, c]) => { if (at(r, c).className === '') at(r, c).className = 'v'; }); fim(); return;
    }
    let i = 0; saida.textContent = nome + ' explorando…';
    timer = setInterval(() => {
      for (let j = 0; j < 4 && i < ordem.length; j++, i++) { const [r, c] = ordem[i]; if (at(r, c).className === '') at(r, c).className = 'v'; }
      if (i >= ordem.length) { clearInterval(timer); fim(); }
    }, 25);
  }
  limpar();
  document.getElementById('btnDij').addEventListener('click', () => rodar(false));
  document.getElementById('btnA').addEventListener('click', () => rodar(true));
}
</script>"""


def pagina_aula(n):
    num, mod, titulo, resumo, minutos = PLANO[n - 1]
    a = AULAS[n]
    prontas = sorted(AULAS)
    ant = n - 1 if n - 1 in AULAS else None
    prox = n + 1 if n + 1 in AULAS else None
    obj = "".join(f"<li>{e(o)}</li>" for o in a["objetivos"])
    quiz = "".join(f"<details><summary>{e(p)}</summary><p>{e(r)}</p></details>" for p, r in a["quiz"])
    serie = ""
    if a.get("serie"):
        ep, data = a["serie"]
        serie = (f'<div class="caixa"><h2>Na série de carrosséis</h2><p>Este tema também está no '
                 f'{e(ep)} da série Revisão Completa em IA, com estreia em {e(data)}.</p>'
                 f'<div class="action-buttons"><a class="btn btn-secondary" href="{SERIE_URL}">Ver a série</a></div></div>')
    nav = '<nav class="aula-nav" aria-label="Outras aulas">'
    nav += (f'<a href="{arq(ant)}"><small>← Aula anterior</small>{e(PLANO[ant-1][2])}</a>' if ant
            else '<a href="index.html"><small>← Voltar</small>Todas as aulas</a>')
    nav += (f'<a class="prox" href="{arq(prox)}"><small>Próxima aula →</small>{e(PLANO[prox-1][2])}</a>' if prox
            else '<a class="prox" href="index.html"><small>Ver o plano →</small>Todas as aulas</a>')
    nav += "</nav>"
    corpo = f"""
  <main class="page active estatica">
    <div class="hero hero-conceitos">
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <p class="hero-subtitle">Aula {num} · Módulo {mod}</p>
        <h1 class="hero-title hero-title-sm">{e(titulo)}</h1>
        <div class="hero-line"></div>
        <p class="hero-meta">{e(MODULOS[mod-1][0])} · leitura de cerca de {minutos} minutos</p>
      </div>
    </div>
    <div class="container section">
      <article class="aula">
        <p class="trilha"><a href="{AULAS_URL}">Aulas</a> › <a href="index.html">Conceitos de IA</a> › Aula {num}</p>
        <div class="caixa"><h2>Nesta aula você vai</h2><ul>{obj}</ul></div>
        {a['corpo']}
        <div class="caixa saude"><h2>Na saúde</h2>{a['saude']}</div>
        <div class="caixa frase"><h2>Em uma frase</h2><p>{e(a['frase'])}</p></div>
        <section class="quiz"><h2>Teste rápido</h2><p>Tente responder antes de abrir.</p>{quiz}</section>
        {serie}
        {nav}
      </article>
    </div>
  </main>
"""
    desc = f"Aula {num} de Conceitos de IA, do Prof. Serufo: {resumo}"
    extra = DEMO_JS if a.get("demo") else ""
    return (cabeca(f"Aula {num}: {titulo} | Conceitos de IA | Serufo", desc, CANON + arq(n))
            + corpo + RODAPE.format(site=SITE, extra=extra))


def pagina_indice():
    blocos = []
    for m, (nome, desc) in enumerate(MODULOS, 1):
        itens = []
        for num, mod, titulo, resumo, minutos in PLANO:
            if mod != m:
                continue
            miolo = (f'<span class="num">{num}</span><span><strong>{e(titulo)}</strong><small>{e(resumo)}</small></span>'
                     f'<span class="tempo">{minutos} min</span>')
            if num in AULAS:
                itens.append(f'<li><a href="{arq(num)}">{miolo}</a></li>')
            else:
                itens.append(f'<li><div class="em-breve" aria-label="Em breve">{miolo.replace(f"{minutos} min", "em breve")}</div></li>')
        blocos.append(f'<section class="modulo"><h2>Módulo {m}: {e(nome)}</h2><p>{e(desc)}</p><ol>{"".join(itens)}</ol></section>')
    total = sum(p[4] for p in PLANO)
    corpo = f"""
  <main class="page active estatica">
    <div class="hero hero-conceitos">
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <p class="hero-subtitle">Curso aberto em aulas curtas</p>
        <h1 class="hero-title hero-title-sm">Conceitos de IA, da história à IA explicável</h1>
        <div class="hero-line"></div>
        <p class="hero-meta">{len(PLANO)} aulas em {len(MODULOS)} módulos · cerca de {total // 60} horas e {total % 60} minutos de leitura no total</p>
      </div>
    </div>
    <div class="container section">
      <div class="curso-intro">
        <p class="trilha"><a href="{AULAS_URL}">Aulas</a> › Conceitos de IA</p>
        <p>Um percurso pelos conceitos centrais da inteligência artificial, em aulas de 6 a 8 minutos. Ele parte das origens do campo, passa pela IA simbólica, pelo aprendizado de máquina e pelas redes neurais, e chega à IA generativa e à IA explicável.</p>
        <p>As aulas foram escritas a partir do compêndio "Revisão Completa de Conceitos de IA", do Prof. Serufo, com exemplos de saúde em cada uma.</p>
        <div class="roteiro">
          <div><b>O que é</b><span>A ideia central, em linguagem direta.</span></div>
          <div><b>Como se usa</b><span>Como o método funciona, passo a passo.</span></div>
          <div><b>Como validar</b><span>Como saber se o resultado merece confiança.</span></div>
          <div><b>Teste rápido</b><span>Três perguntas para fixar, com respostas.</span></div>
        </div>
      </div>
      <div class="modulos">{"".join(blocos)}</div>
      <div class="aviso-turmas" style="max-width:900px;margin:2rem auto 0">
        <p>Prefere revisar em carrosséis? A série Revisão Completa em IA estreia em 27/12/2026, às 8h.</p>
        <a href="{SERIE_URL}" class="btn btn-secondary">Ver a série</a>
      </div>
    </div>
  </main>
"""
    desc = "Curso aberto de conceitos de IA em aulas curtas, do Prof. Serufo (UFMG): história, IA simbólica, aprendizado de máquina, deep learning, IA generativa e IA explicável."
    return (cabeca("Conceitos de IA em aulas curtas | Aulas | Serufo", desc, CANON)
            + corpo + RODAPE.format(site=SITE, extra=""))


with open(os.path.join(saida, "index.html"), "w", encoding="utf-8") as f:
    f.write(pagina_indice())
for n in AULAS:
    with open(os.path.join(saida, arq(n)), "w", encoding="utf-8") as f:
        f.write(pagina_aula(n))
shutil.copy(os.path.join(AQUI, "conceitos.css"), os.path.join(saida, "conceitos.css"))
print("ok", saida, modo, sorted(AULAS))
