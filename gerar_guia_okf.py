#!/usr/bin/env python3
"""Gera o guia "OKF: para que serve o Open Knowledge Format e como ele pode ajudar".

Página: novidades/okf-open-knowledge-format.html
Imagem de prévia: assets/og/guia-okf.jpg
Texto: textos/guia-okf.md

Reaproveita cabeçalho, rodapé e inscrição de gerar_novidades.py e o visual de
guia de gerar_guia_agentes.py e gerar_guia_completo.py. Precisa do pacote
markdown (pip install markdown).

Uso:
    python3 gerar_guia_okf.py
"""
import html, os, re
import markdown
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga
import gerar_guia_completo as gc

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "okf-open-knowledge-format"
GUIA = next(g for g in gn.GUIAS if g["slug"] == SLUG)
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
OG_IMG = "https://serufo.github.io/assets/og/guia-okf.jpg"
OG_ALT = "OKF, o Open Knowledge Format: para que serve e como pode ajudar, guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-okf.md")

ICONES = {1: "fa-lightbulb", 2: "fa-puzzle-piece", 3: "fa-folder-tree", 4: "fa-code-branch",
          5: "fa-screwdriver-wrench", 6: "fa-hands-helping", 7: "fa-triangle-exclamation",
          8: "fa-person-walking", 9: "fa-link"}

CSS_OKF = """
  .pacote .pasta{fill:var(--card);stroke:var(--border);stroke-width:1.5}
  .pacote .arq{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px;fill:var(--ink)}
  .pacote .arq-d{font-size:11.5px;fill:var(--muted)}
  .pacote .selo{font-size:11px;font-weight:700;fill:#fff}
"""


def svg_pacote():
    linhas = [
        (0, "estudo-coorte/", "o pacote é só uma pasta"),
        (1, "index.md", "por onde o agente começa"),
        (1, "log.md", "histórico de mudanças"),
        (1, "variaveis/", ""),
        (2, "hba1c-inclusao.md", "type: Variável do estudo"),
        (2, "idade.md", "type: Variável do estudo"),
        (1, "criterios/", ""),
        (2, "diabetes.md", "type: Critério"),
        (1, "indicadores/", ""),
        (2, "taxa-retencao.md", "type: Indicador"),
    ]
    itens = []
    y = 96
    for nivel, nome, desc in linhas:
        x = 40 + nivel * 26
        icone = "#8b5cf6" if nome.endswith("/") else "#3b82f6"
        itens.append(f'<rect x="{x}" y="{y - 12}" width="12" height="14" rx="3" fill="{icone}"/>'
                     f'<text class="arq" x="{x + 20}" y="{y}">{html.escape(nome)}</text>')
        if desc:
            itens.append(f'<text class="arq-d" x="250" y="{y}">{html.escape(desc)}</text>')
        y += 27
    selos = [("Revisado por humano", "#10b981", 128), ("Confirmado por máquina", "#3b82f6", 176),
             ("Não verificado", "#64748b", 224)]
    caixas_selo = "".join(
        f'<rect x="560" y="{yy}" width="176" height="34" rx="17" fill="{cor}"/>'
        f'<text class="selo" x="648" y="{yy + 22}" text-anchor="middle">{t}</text>' for t, cor, yy in selos)
    return f'''<svg class="harness pacote" viewBox="0 0 760 380" role="img" aria-labelledby="pacoteTit">
      <title id="pacoteTit">Exemplo de pacote OKF: uma pasta com index.md, log.md e um arquivo por conceito; o agente lê o índice, abre só o conceito de que precisa e vê o nível de confiança de cada um</title>
      <defs><marker id="pSeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8b5cf6"/></marker></defs>
      <text class="titulo-h" x="24" y="34">Um pacote OKF de um estudo clínico (exemplo inventado)</text>
      <rect class="pasta" x="24" y="62" width="500" height="290" rx="14"/>
      {"".join(itens)}
      <text class="rotulo-h" x="560" y="96">Cada conceito mostra quem conferiu</text>
      {caixas_selo}
      <path class="seta" d="M524 204H556" marker-end="url(#pSeta)"/>
      <rect x="560" y="276" width="176" height="62" rx="12" fill="url(#hGradO)"/>
      <defs><linearGradient id="hGradO" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient></defs>
      <text x="648" y="302" text-anchor="middle" style="font:700 15px 'Space Grotesk',sans-serif;fill:#fff">Agente</text>
      <text x="648" y="322" text-anchor="middle" style="font-size:11.5px;fill:#e0e7ff">lê o índice e abre só o necessário</text>
    </svg>
    <p class="legenda-fig">Desenho próprio. Nomes de pastas e tipos são livres: o OKF só exige o campo type em cada conceito.</p>'''


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        corpo_html = markdown.markdown(corpo, extensions=["tables", "fenced_code", "footnotes"])
        corpo_html = corpo_html.replace("<p>@@DIAGRAMA@@</p>", svg_pacote())
        saida.append((titulo.strip(), gc.ajustar_html(corpo_html)))
    return saida


def num_nome(titulo):
    m = re.match(r"(\d+)\. (.*)", titulo)
    return int(m.group(1)), m.group(2)


def bloco_parte(titulo, corpo):
    n, nome = num_nome(titulo)
    return f'''  <section class="parte" id="parte-{n}">
    <span class="marca" aria-hidden="true">{n:02d}</span>
    <div class="rot">Parte {n}</div>
    <h2>{html.escape(nome)}</h2>
{corpo}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>'''


def card_sumario(titulo):
    n, nome = num_nome(titulo)
    return f'''    <a href="#parte-{n}"><i class="fas {ICONES.get(n, 'fa-file-lines')}" aria-hidden="true"></i>
      <span><span>Parte {n}</span><strong>{html.escape(nome)}</strong></span></a>'''


def pagina():
    g = GUIA
    titulo = g["titulo"]
    og_titulo = f"{titulo} | Serufo"
    lista = secoes()
    palavras = len(re.sub(r"<[^>]+>", " ", " ".join(c for _, c in lista)).split())
    minutos = max(5, round(palavras / 200))
    sumario = "\n".join(card_sumario(t) for t, _ in lista)
    corpo_partes = "\n".join(bloco_parte(t, c) for t, c in lista)
    corpo = f"""<div class="barra-leitura" aria-hidden="true"></div>
<main class="guia" style="--cor:#8b5cf6">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-folder-tree" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>OKF: para que serve o <span class="grad">Open Knowledge Format</span> e como ele pode ajudar</h1>
    <p class="sub">O formato aberto do Google Cloud para guardar o conhecimento de uma equipe em arquivos Markdown
    que pessoas e agentes de IA leem, com marcas de quem gerou e de quem conferiu cada coisa.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-code-branch" aria-hidden="true"></i> Versão 0.3, de 18/11/2026</span>
      <span class="chip"><i class="fas fa-file-lines" aria-hidden="true"></i> Só Markdown e YAML</span>
      <span class="chip"><i class="fas fa-user-check" aria-hidden="true"></i> Revisão humana explícita</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {g['publicada']}</span>
    </div>
    <p class="credito">Complementa o <a href="guia-completo-agentes-de-ia.html">Guia completo de agentes de IA</a>.</p>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio, escrito a partir dos anúncios oficiais do Google Cloud
    (junho, julho e novembro de 2026) e dos repositórios públicos do projeto, conferidos em 20/12/2026. O exemplo
    de estudo clínico é inventado, só para mostrar o formato.</p>
  </div>

  <section id="sumario">
    <div class="sec-titulo"><span class="tag">Sumário</span></div>
    <h2>O caminho do guia</h2>
    <div class="sumario">
{sumario}
    </div>
  </section>

{corpo_partes}

  <a class="voltar" href="./">← Voltar para Novidades</a>
{gn.bloco_acompanhe()}
{gs.barra_compartilhar(og_titulo, URL)}
</main>
{ga.JS_GUIA}"""
    return gn.cabecalho(titulo, g["resumo"], PAGINA, og_titulo, g["resumo"], og_img=OG_IMG, og_alt=OG_ALT,
                        css_extra=ga.CSS_GUIA + gc.CSS_COMPLETO + CSS_OKF) + corpo + gn.RODAPE


def gerar_og():
    """Imagem de prévia 1200x630 no estilo dos outros guias."""
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    fm = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (11, 17, 32))
    px = img.load()
    for yy in range(H):
        for xx in range(W):
            t = xx / W
            r = int(11 + 40 * (1 - t) * (1 - yy / H) + 60 * t * (yy / H))
            g = int(17 + 20 * (1 - t) * (1 - yy / H))
            b = int(32 + 90 * (1 - t) * (1 - yy / H) + 80 * t * (yy / H))
            px[xx, yy] = (min(r, 255), min(g, 255), min(b, 255))
    d = ImageDraw.Draw(img)
    for i in range(W):
        t = i / W
        cor = (int(59 + (236 - 59) * t), int(130 + (72 - 130) * t), int(246 + (153 - 246) * t))
        d.line([(i, 0), (i, 12)], fill=cor)
        d.line([(i, H - 12), (i, H)], fill=cor)
    x = 64
    d.text((x, 64), "GUIA  •  NOVIDADES", font=ImageFont.truetype(fb, 28), fill=(196, 181, 253))
    d.text((x, 118), "OKF", font=ImageFont.truetype(fb, 110), fill=(255, 255, 255))
    d.text((x, 250), "Open Knowledge Format", font=ImageFont.truetype(fb, 50), fill=(249, 168, 212))
    y = 340
    for linha in ["Para que serve e como pode ajudar:", "conhecimento em Markdown que pessoas", "e agentes de IA leem."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(196, 181, 253))
    # cartão de arquivo à direita
    cx, cy = 800, 140
    d.rounded_rectangle([cx, cy, cx + 340, cy + 340], radius=22, fill=(17, 24, 39), outline=(139, 92, 246), width=3)
    f = ImageFont.truetype(fm, 22)
    linhas = [("---", (148, 163, 184)), ("type: Indicador", (147, 197, 253)), ("title: Retenção", (226, 232, 240)),
              ("verified:", (226, 232, 240)), ("  - by: human:ana", (110, 231, 183)), ("status: stable", (226, 232, 240)),
              ("---", (148, 163, 184)), ("# Definição", (249, 168, 212))]
    yy = cy + 28
    for txt, c in linhas:
        d.text((cx + 26, yy), txt, font=f, fill=c)
        yy += 36
    p = os.path.join(BASE, "assets", "og", "guia-okf.jpg")
    img.save(p, quality=84, optimize=True)
    return p


def main():
    caminho = os.path.join(BASE, "novidades", PAGINA)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(pagina())
    for c in (caminho, gerar_og()):
        print(f"{os.path.getsize(c) / 1024:8.0f} KB  {os.path.relpath(c, BASE)}")


if __name__ == "__main__":
    main()
