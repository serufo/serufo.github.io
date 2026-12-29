#!/usr/bin/env python3
"""Gera o guia "Prompts que acertam e gastam menos".

Página: novidades/prompts-que-acertam-e-gastam-menos.html (card em Guias de Novidades)
Imagem de prévia: assets/og/guia-prompts-que-acertam.jpg
Texto: textos/guia-prompts-que-acertam.md (exportado do Claude Doc do guia)

Mesmo visual dos guias de Novidades (gerar_guia_incidentes.py). O fluxo é desenho
próprio em SVG. Usa o pacote markdown ou, sem ele, o pandoc.

Uso:
    python3 gerar_guia_prompts.py
"""
import html, os, re, subprocess, sys, types


def _pandoc(texto, **_):
    return subprocess.run(["pandoc", "-f", "gfm", "-t", "html", "--wrap=none"], input=texto, text=True,
                          capture_output=True, check=True).stdout


try:
    import markdown
except ImportError:  # sem o pacote markdown, os geradores usam o pandoc
    markdown = types.ModuleType("markdown")
    markdown.markdown = _pandoc
    sys.modules["markdown"] = markdown


def md_html(texto):
    return markdown.markdown(texto, extensions=["tables", "fenced_code"])


from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga
import gerar_guia_completo as gc
import gerar_guia_plataforma as gp

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "prompts-que-acertam-e-gastam-menos"
GUIA = next(g for g in gn.GUIAS if g["slug"] == SLUG)
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
TITULO = GUIA["titulo"]
OG_SLUG = "guia-prompts-que-acertam"
OG_IMG = "https://serufo.github.io/assets/og/" + OG_SLUG + ".jpg"
OG_ALT = TITULO + ", guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-prompts-que-acertam.md")

# marca do diagrama exportado pelo Doc + as linhas de rótulos que vêm logo abaixo dela
MARCA = re.compile(r"^\*Diagram: Teste barato[^\n]*\*\n\n(?:[^\n]*\\\n)*[^\n]*\n", re.M)

# (chave da âncora, rótulo, ícone) na ordem das seções do texto
SECOES = {
    "Resumo": ("resumo", "Guia", "fa-list-check"),
    "Fluxo": ("fluxo", "Passo a passo", "fa-diagram-project"),
    "Estrutura": ("estrutura", "Acertar", "fa-layer-group"),
    "Acertar": ("acertar", "Acertar", "fa-bullseye"),
    "Gastar": ("gastar-menos", "Economizar", "fa-piggy-bank"),
    "Saúde": ("saude", "Prompts prontos", "fa-stethoscope"),
    "Empresas": ("empresas", "Prompts prontos", "fa-briefcase"),
    "Vídeo": ("video", "Vídeo", "fa-video"),
    "Fontes": ("fontes", "Guia", "fa-link"),
}

CSS_PROMPTS = """
  .parte pre{white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}
  .parte h2 + p strong:first-child{color:var(--ink)}
  .harness .losango{fill:var(--card);stroke:var(--border);stroke-width:1.5}
  .harness .fluxo-seta{fill:none;stroke:var(--muted);stroke-width:1.4}
"""


def svg_fluxo():
    W, H, ya, yb = 156, 64, 92, 222

    def caixa(cx, cy, l1, l2, destaque=False):
        x, y = cx - W / 2, cy - H / 2
        return (f'<rect class="{"destaque" if destaque else "caixa-h"}" x="{x}" y="{y}" width="{W}" height="{H}" rx="10"/>'
                f'<text class="nome meio" x="{cx}" y="{cy - 4}">{html.escape(l1)}</text>'
                f'<text class="desc meio" x="{cx}" y="{cy + 15}">{html.escape(l2)}</text>')

    c1, c2, cd, c3 = 102, 290, 456, 634
    c = caixa(c1, ya, "Escrever", "papel e formato")
    c += caixa(c2, ya, "Testar barato", "modelo menor, 360p")
    c += (f'<polygon class="losango" points="{cd - 66},{ya} {cd},{ya - 42} {cd + 66},{ya} {cd},{ya + 42}"/>'
          f'<text class="nome meio" x="{cd}" y="{ya + 5}">Acertou?</text>')
    c += caixa(c3, ya, "Fixar o modelo", "fixo no início")
    c += caixa(c3, yb, "Escalar", "cache e lote", destaque=True)
    c += caixa(cd, yb, "Ajustar", "exemplo ou contexto")
    setas = "".join(f'<path class="fluxo-seta" d="{d}" marker-end="url(#promptSeta)"/>' for d in (
        f"M{c1 + W / 2} {ya}H{c2 - W / 2}", f"M{c2 + W / 2} {ya}H{cd - 66}", f"M{cd + 66} {ya}H{c3 - W / 2}",
        f"M{cd} {ya + 42}V{yb - H / 2}", f"M{c3} {ya + H / 2}V{yb - H / 2}", f"M{cd - W / 2} {yb}H{c2}V{ya + H / 2}"))
    return f'''<svg class="harness" viewBox="0 0 760 276" role="img" aria-labelledby="fluxoTit">
      <title id="fluxoTit">Como criar e testar um prompt: escrever, testar barato, conferir se acertou; se não, ajustar uma coisa por vez e testar de novo; se sim, fixar o prompt-modelo e escalar com cache e lote</title>
      <defs><marker id="promptSeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#10b981"/></marker></defs>
      <text class="titulo-h" x="24" y="28">Teste barato, confira, mude uma coisa por vez e só então escale</text>
      {setas}{c}
      <text class="rotulo-h meio" x="{(c2 + W / 2 + cd - 66) / 2}" y="{ya - 10}">confira</text>
      <text class="rotulo-h meio" x="{(cd + 66 + c3 - W / 2) / 2}" y="{ya - 10}">sim</text>
      <text class="rotulo-h" x="{cd + 10}" y="{ya + 66}">não</text>
      <text class="rotulo-h" x="{c2 - 10}" y="{(ya + H / 2 + yb) / 2 + 4}" text-anchor="end">uma mudança por vez</text>
    </svg>
    <p class="legenda-fig">Desenho próprio. No texto, testar barato é usar um modelo menor; no vídeo, gerar em 360p.</p>'''


def info(titulo):
    for k, v in SECOES.items():
        if titulo.startswith(k):
            return v
    raise SystemExit("seção sem rótulo: " + titulo)


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    texto, n = MARCA.subn("@@FLUXO@@\n", texto)
    if n != 1:
        raise SystemExit("marca do diagrama não encontrada")
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        h = md_html(corpo)
        h = h.replace("<p>@@FLUXO@@</p>", svg_fluxo())
        if "@@" in h:
            raise SystemExit("marca de diagrama não substituída em: " + titulo)
        saida.append((titulo.strip(), gc.ajustar_html(h)))
    return saida


def bloco_parte(i, titulo, corpo):
    anc, rot, _ = info(titulo)
    return f'''  <section class="parte" id="{anc}">
    <span class="marca" aria-hidden="true">{i:02d}</span>
    <div class="rot">{rot}</div>
    <h2>{html.escape(titulo)}</h2>
{corpo}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>'''


def card_sumario(titulo):
    anc, rot, icone = info(titulo)
    return f'''    <a href="#{anc}"><i class="fas {icone}" aria-hidden="true"></i>
      <span><span>{rot}</span><strong>{html.escape(titulo)}</strong></span></a>'''


def pagina():
    og_titulo = f"{TITULO} | Serufo"
    lista = secoes()
    palavras = len(re.sub(r"<[^>]+>", " ", " ".join(c for _, c in lista)).split())
    minutos = max(5, round(palavras / 200 / 5) * 5)
    sumario = "\n".join(card_sumario(t) for t, _ in lista)
    corpo_partes = "\n".join(bloco_parte(i, t, c) for i, (t, c) in enumerate(lista, 1))
    corpo = f"""<div class="barra-leitura" aria-hidden="true"></div>
<main class="guia" style="--cor:#10b981">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-wand-magic-sparkles" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>Prompts que acertam <span class="grad">e gastam menos</span></h1>
    <p class="sub">O que os guias oficiais da Anthropic, da OpenAI e do Google ensinam para acertar de primeira e pagar
    menos: estrutura do prompt, como reduzir invenções, cache, lote e modelo menor. Com 8 prompts prontos para saúde e
    empresas e dicas de vídeo para Veo, Flow e Kling.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-building" aria-hidden="true"></i> 3 fornecedores</span>
      <span class="chip"><i class="fas fa-code" aria-hidden="true"></i> 8 prompts prontos</span>
      <span class="chip"><i class="fas fa-diagram-project" aria-hidden="true"></i> 1 fluxo</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {GUIA['publicada']}</span>
    </div>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio, escrito a partir da documentação oficial da Anthropic, da
    OpenAI, do Google e da Kling, reunida no fim e consultada em 25/12/2026. Preços e créditos mudam com frequência:
    confira na página oficial antes de fazer um orçamento. Os cuidados com a LGPD são acréscimo do autor.</p>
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
    return gn.cabecalho(TITULO, GUIA["resumo"], PAGINA, og_titulo, GUIA["resumo"], og_img=OG_IMG, og_alt=OG_ALT,
                        css_extra=ga.CSS_GUIA + gc.CSS_COMPLETO + gp.CSS_PLATAFORMA + CSS_PROMPTS) + corpo + gn.RODAPE


def gerar_og():
    """Imagem de prévia 1200x630 no estilo dos outros guias."""
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (11, 17, 32))
    px = img.load()
    for yy in range(H):
        for xx in range(W):
            t = xx / W
            r = int(11 + 10 * (1 - t) * (1 - yy / H) + 20 * t * (yy / H))
            g = int(17 + 50 * (1 - t) * (1 - yy / H))
            b = int(32 + 50 * (1 - t) * (1 - yy / H) + 50 * t * (yy / H))
            px[xx, yy] = (min(r, 255), min(g, 255), min(b, 255))
    d = ImageDraw.Draw(img)
    for i in range(W):
        t = i / W
        cor = (int(16 + (59 - 16) * t), int(185 + (130 - 185) * t), int(129 + (246 - 129) * t))
        d.line([(i, 0), (i, 12)], fill=cor)
        d.line([(i, H - 12), (i, H)], fill=cor)
    x = 64
    d.text((x, 64), "GUIA  •  NOVIDADES", font=ImageFont.truetype(fb, 28), fill=(110, 231, 183))
    d.text((x, 118), "Prompts que", font=ImageFont.truetype(fb, 66), fill=(255, 255, 255))
    d.text((x, 200), "acertam e", font=ImageFont.truetype(fb, 66), fill=(255, 255, 255))
    d.text((x, 282), "gastam menos", font=ImageFont.truetype(fb, 66), fill=(52, 211, 153))
    y = 390
    for linha in ["O que os guias da Anthropic, OpenAI e", "Google ensinam, com prompts prontos."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(110, 231, 183))
    fn = ImageFont.truetype(fb, 24)
    for i, (rot, destaque) in enumerate([("Contexto", False), ("Exemplos", False), ("Citações", False),
                                          ("Cache", True), ("Lote −50%", True)]):
        by = 96 + i * 92
        cor = (16, 185, 129) if destaque else (71, 85, 105)
        d.rounded_rectangle([880, by, 1136, by + 72], radius=14, fill=cor)
        d.text((1008, by + 36), rot, font=fn, fill=(255, 255, 255), anchor="mm")
    p = os.path.join(BASE, "assets", "og", OG_SLUG + ".jpg")
    img.save(p, quality=84, optimize=True)
    return p


MENU_AULAS = '<li><a href="../aulas/">Aulas</a></li>'


def pagina_final():
    """Página com o tema verde e o menu atual do site (com Práticas), como as outras de Novidades."""
    h = gn._tema(pagina())
    if h.count(MENU_AULAS) != 1:
        raise SystemExit("menu inesperado")
    return h.replace(MENU_AULAS, MENU_AULAS + '<li><a href="../praticas/">Práticas</a></li><li><a href="../projetos/">Projetos</a></li>')


def main():
    caminho = os.path.join(BASE, "novidades", PAGINA)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(pagina_final())
    for c in (caminho, gerar_og()):
        print(f"{os.path.getsize(c) / 1024:8.0f} KB  {os.path.relpath(c, BASE)}")


if __name__ == "__main__":
    main()
