#!/usr/bin/env python3
"""Gera o "Guia completo: como construir agentes de IA, do zero à produção".

Página: novidades/guia-completo-agentes-de-ia.html
Imagem de prévia: assets/og/guia-completo-agentes.jpg
Texto: textos/guia-completo-agentes.md (exportado do Claude Doc do guia)

Reaproveita cabeçalho, rodapé e inscrição de gerar_novidades.py e o visual de
guia de gerar_guia_agentes.py. Precisa do pacote markdown (pip install markdown).

Uso:
    python3 gerar_guia_completo.py
"""
import html, os, re
import markdown
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "guia-completo-agentes-de-ia"
GUIA = next(g for g in gn.GUIAS if g["slug"] == SLUG)
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
OG_IMG = "https://serufo.github.io/assets/og/guia-completo-agentes.jpg"
OG_ALT = "Guia completo: como construir agentes de IA, do zero à produção, guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-completo-agentes.md")
MARCA_DIAGRAMA = re.compile(r"^\*Diagram:.*\*$", re.M)

ICONES = {
    "Como usar este guia": "fa-compass",
    "Parte 1": "fa-circle-question", "Parte 2": "fa-diagram-project", "Parte 3": "fa-code",
    "Parte 4": "fa-shuffle", "Parte 5": "fa-brain", "Parte 6": "fa-sitemap",
    "Parte 7": "fa-shield-halved", "Parte 8": "fa-building", "Parte 9": "fa-toolbox",
    "Parte 10": "fa-route", "Glossário": "fa-book", "Fontes": "fa-link",
}

CSS_COMPLETO = """
  .sumario{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(230px,100%),1fr));gap:12px;margin-top:18px}
  .sumario a{display:flex;gap:12px;align-items:flex-start;padding:14px 16px;border-radius:16px;background:var(--card);
    border:1px solid var(--border);color:var(--ink);box-shadow:var(--shadow);transition:transform .2s ease,border-color .2s ease}
  .sumario a:hover{text-decoration:none;transform:translateY(-3px);border-color:var(--g2)}
  .sumario i{flex:0 0 auto;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;color:#fff;
    background:linear-gradient(135deg,var(--g1),var(--g2))}
  .sumario strong{display:block;font-family:'Space Grotesk',sans-serif;font-size:.98rem;line-height:1.25}
  .sumario span{font-size:.82rem;color:var(--muted)}
  .parte{position:relative;margin-top:32px;padding:32px 30px;border-radius:24px;background:var(--card);
    border:1px solid var(--border);box-shadow:var(--shadow);overflow:hidden}
  .parte::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:linear-gradient(90deg,var(--g1),var(--g2),var(--g3))}
  .parte .marca{position:absolute;right:20px;top:8px;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:6rem;line-height:1;
    color:transparent;-webkit-text-stroke:1.5px var(--border);pointer-events:none;user-select:none}
  .parte .rot{font-size:.8rem;font-weight:800;letter-spacing:.08em;color:var(--g2);text-transform:uppercase}
  .parte h2{font-size:clamp(1.4rem,3vw,1.9rem);margin:4px 0 14px;padding-right:80px}
  .parte h3{font-size:1.15rem;margin:26px 0 8px}
  .parte p{margin-top:10px;color:var(--ink);max-width:780px}
  .parte ul,.parte ol{margin:10px 0 0 22px;max-width:780px}
  .parte li{margin-top:6px;color:var(--ink)}
  .parte code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86em;background:var(--code-bg);padding:1px 6px;border-radius:6px}
  .parte pre{margin-top:14px;padding:18px 20px;border-radius:16px;background:#0b1120;color:#e2e8f0;overflow-x:auto;
    font-size:.86rem;line-height:1.55;border:1px solid rgb(139 92 246/.35)}
  .parte pre code{background:none;padding:0;color:inherit;font-size:inherit}
  .tabela{margin-top:14px;overflow-x:auto;border-radius:14px;border:1px solid var(--border)}
  .tabela table{width:100%;border-collapse:collapse;font-size:.93rem;min-width:520px}
  .tabela th{text-align:left;padding:10px 12px;background:linear-gradient(135deg,rgb(59 130 246/.12),rgb(139 92 246/.12));
    color:var(--ink);font-weight:700;border-bottom:1px solid var(--border)}
  .tabela td{padding:10px 12px;border-top:1px solid var(--border);color:var(--ink);vertical-align:top}
  .tabela tr:nth-child(even) td{background:rgb(139 92 246/.04)}
  .harness{display:block;width:100%;height:auto;margin:18px 0 4px}
  .harness .caixa-h{fill:var(--card);stroke:var(--border);stroke-width:1.5}
  .harness .nome{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:14px;fill:var(--ink)}
  .harness .desc{font-size:12px;fill:var(--muted)}
  .harness .seta{fill:none;stroke:var(--muted);stroke-width:1.4}
  .harness .titulo-h{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:16px;fill:var(--ink)}
  .harness .rotulo-h{font-size:12px;fill:var(--muted)}
  .harness .faixa{fill:rgb(139 92 246/.08);stroke:var(--border);stroke-width:1.5}
  .legenda-fig{font-size:.88rem;color:var(--muted);text-align:center}
  @media(max-width:760px){.parte{padding:24px 18px}.parte .marca{font-size:4.2rem}.parte h2{padding-right:52px}}
"""


def svg_harness():
    caixa = lambda x, y, nome, desc: (
        f'<rect class="caixa-h" x="{x}" y="{y}" width="226" height="56" rx="10"/>'
        f'<text class="nome" x="{x + 14}" y="{y + 24}">{nome}</text>'
        f'<text class="desc" x="{x + 14}" y="{y + 43}">{desc}</text>')
    esq = [(110, "Contexto", "o que o modelo vê agora"), (182, "Instruções", "prompt de sistema e regras"),
           (254, "Memória", "notas e arquivos entre sessões")]
    dir_ = [(110, "Ferramentas", "arquivos, código, APIs, MCP"), (182, "Barreiras", "permissões, sandbox, aprovação"),
            (254, "Verificação", "testes, juízes, checagens")]
    caixas = "".join(caixa(24, y, n, d) for y, n, d in esq) + "".join(caixa(510, y, n, d) for y, n, d in dir_)
    return f'''<svg class="harness" viewBox="0 0 760 390" role="img" aria-labelledby="harnessTit">
      <title id="harnessTit">Anatomia do harness: contexto, instruções e memória entram antes da chamada ao modelo; ferramentas, barreiras e verificação agem depois da decisão; a observabilidade registra tudo</title>
      <defs>
        <marker id="hSeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8b5cf6"/></marker>
        <linearGradient id="hGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient>
      </defs>
      <text class="titulo-h" x="24" y="30">O harness envolve o modelo antes e depois de cada decisão</text>
      <path class="seta" d="M250 210H300" marker-end="url(#hSeta)"/>
      <path class="seta" d="M458 210H508" marker-end="url(#hSeta)"/>
      <path class="seta" d="M623 108V72H137V108" marker-end="url(#hSeta)"/>
      <path class="seta" d="M380 246V326"/>
      <text class="rotulo-h" x="380" y="64" text-anchor="middle">o resultado de cada ação volta ao contexto</text>
      <text class="rotulo-h" x="24" y="98">Antes da chamada</text>
      <text class="rotulo-h" x="510" y="98">Depois da decisão</text>
      {caixas}
      <rect x="302" y="174" width="156" height="72" rx="12" fill="url(#hGrad)"/>
      <text x="380" y="206" text-anchor="middle" style="font:700 16px 'Space Grotesk',sans-serif;fill:#fff">Modelo</text>
      <text x="380" y="226" text-anchor="middle" style="font-size:12px;fill:#e0e7ff">decide o próximo passo</text>
      <rect class="faixa" x="24" y="326" width="712" height="40" rx="10"/>
      <text class="nome" x="380" y="351" text-anchor="middle" style="font-weight:600">Observabilidade: registra cada chamada, ferramenta, custo e erro</text>
    </svg>
    <p class="legenda-fig">Desenho próprio, inspirado na anatomia de harness descrita no artigo da Towards AI citado acima.</p>'''


def ajustar_html(h):
    h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', h)
    h = re.sub(r"<table>", '<div class="tabela"><table>', h)
    h = h.replace("</table>", "</table></div>")
    return h


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    texto = MARCA_DIAGRAMA.sub("@@HARNESS@@", texto)
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        corpo_html = markdown.markdown(corpo, extensions=["tables", "fenced_code"])
        corpo_html = corpo_html.replace("<p>@@HARNESS@@</p>", svg_harness())
        saida.append((titulo.strip(), ajustar_html(corpo_html)))
    return saida


def ancora(titulo):
    m = re.match(r"Parte (\d+)", titulo)
    if m:
        return f"parte-{m.group(1)}"
    return re.sub(r"[^a-z0-9]+", "-", titulo.lower().replace("á", "a").replace("ó", "o")).strip("-")


def chave_icone(titulo):
    m = re.match(r"(Parte \d+)", titulo)
    return ICONES.get(m.group(1) if m else titulo, "fa-file-lines")


def bloco_parte(titulo, corpo):
    m = re.match(r"Parte (\d+)\. (.*)", titulo)
    if m:
        rot, nome, marca = f"Parte {m.group(1)}", m.group(2), f"{int(m.group(1)):02d}"
    else:
        rot, nome, marca = "Guia", titulo, ""
    return f'''  <section class="parte" id="{ancora(titulo)}">
    <span class="marca" aria-hidden="true">{marca}</span>
    <div class="rot">{rot}</div>
    <h2>{html.escape(nome)}</h2>
{corpo}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>'''


def card_sumario(titulo):
    m = re.match(r"Parte (\d+)\. (.*)", titulo)
    rot, nome = (f"Parte {m.group(1)}", m.group(2)) if m else ("Guia", titulo)
    return f'''    <a href="#{ancora(titulo)}"><i class="fas {chave_icone(titulo)}" aria-hidden="true"></i>
      <span><span>{rot}</span><strong>{html.escape(nome)}</strong></span></a>'''


def pagina():
    g = GUIA
    titulo = g["titulo"]
    og_titulo = f"{titulo} | Serufo"
    lista = secoes()
    palavras = len(re.sub(r"<[^>]+>", " ", " ".join(c for _, c in lista)).split())
    minutos = round(palavras / 200 / 5) * 5
    sumario = "\n".join(card_sumario(t) for t, _ in lista)
    corpo_partes = "\n".join(bloco_parte(t, c) for t, c in lista)
    corpo = f"""<div class="barra-leitura" aria-hidden="true"></div>
<main class="guia" style="--cor:#8b5cf6">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-robot" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>Guia completo: como construir <span class="grad">agentes de IA</span>, do zero à produção</h1>
    <p class="sub">Do que é um agente, afinal, até orquestração multiagente e compactação de contexto, com casos
    reais e os frameworks disponíveis hoje. Não é preciso ter construído um agente antes.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-layer-group" aria-hidden="true"></i> 10 partes</span>
      <span class="chip"><i class="fas fa-building" aria-hidden="true"></i> 6 casos reais</span>
      <span class="chip"><i class="fas fa-toolbox" aria-hidden="true"></i> 12 frameworks comparados</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {g['publicada']}</span>
    </div>
    <p class="credito">Acompanha a série Além do prompt, de 08/01 a 22/01/2027.</p>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio, escrito a partir de fontes públicas citadas ao longo do guia e
    reunidas no fim. Versões e datas dos frameworks foram conferidas nos registros oficiais (PyPI e npm) em 20/12/2026.
    Números marcados como da própria empresa não têm verificação externa.</p>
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
                        css_extra=ga.CSS_GUIA + CSS_COMPLETO) + corpo + gn.RODAPE


def gerar_og():
    """Imagem de prévia 1200x630 no mesmo estilo do guia dos 15 agentes."""
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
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
    d.text((x, 64), "GUIA COMPLETO  •  NOVIDADES", font=ImageFont.truetype(fb, 28), fill=(196, 181, 253))
    d.text((x, 118), "Como construir", font=ImageFont.truetype(fb, 76), fill=(255, 255, 255))
    d.text((x, 206), "agentes de IA", font=ImageFont.truetype(fb, 76), fill=(249, 168, 212))
    d.text((x, 300), "do zero à produção", font=ImageFont.truetype(fb, 48), fill=(255, 255, 255))
    y = 390
    for linha in ["Multiagente, compactação de contexto,", "casos reais e frameworks de 2026."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 32), fill=(203, 213, 225))
        y += 44
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(196, 181, 253))
    # modelo no centro com seis peças em volta
    import math
    cx, cy = 960, 330
    for i in range(6):
        a = -math.pi / 2 + i * math.pi / 3
        bx, by = cx + 150 * math.cos(a), cy + 150 * math.sin(a)
        d.line([(cx, cy), (bx, by)], fill=(99, 102, 241), width=3)
        t = i / 5
        cor = (int(59 + (236 - 59) * t), int(130 + (72 - 130) * t), int(246 + (153 - 246) * t))
        d.rounded_rectangle([bx - 30, by - 30, bx + 30, by + 30], radius=14, fill=cor)
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(139, 92, 246))
    f = ImageFont.truetype(fb, 24)
    w = d.textlength("Modelo", font=f)
    d.text((cx - w / 2, cy - 14), "Modelo", font=f, fill=(255, 255, 255))
    p = os.path.join(BASE, "assets", "og", "guia-completo-agentes.jpg")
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
