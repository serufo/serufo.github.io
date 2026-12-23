#!/usr/bin/env python3
"""Gera o guia "Da especificação à investigação de incidentes".

Página: novidades/da-especificacao-a-investigacao-de-incidentes.html (card em Guias de Novidades)
Imagem de prévia: assets/og/guia-especificacao-incidentes.jpg
Texto: textos/guia-especificacao-incidentes.md (exportado do Claude Doc do guia)

Mesmo visual dos guias de Novidades (gerar_guia_completo.py). O diagrama do fluxo é
desenho próprio em SVG. Precisa do pacote markdown (pip install markdown).

Uso:
    python3 gerar_guia_incidentes.py
"""
import html, os, re
import markdown
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga
import gerar_guia_completo as gc
import gerar_guia_plataforma as gp

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "da-especificacao-a-investigacao-de-incidentes"
GUIA = next(g for g in gn.GUIAS if g["slug"] == SLUG)
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
TITULO = GUIA["titulo"]
OG_SLUG = "guia-especificacao-incidentes"
OG_IMG = "https://serufo.github.io/assets/og/" + OG_SLUG + ".jpg"
OG_ALT = TITULO + ", guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-especificacao-incidentes.md")

# marca do diagrama exportado pelo Doc + as linhas de rótulos que vêm logo abaixo dela
MARCA = re.compile(r"^\*Diagram: O agente acelera[^\n]*\*\n\n(?:[^\n]*\\\n)*[^\n]*\n", re.M)

ICONES = {"visao": "fa-compass", "1": "fa-file-signature", "2": "fa-robot", "3": "fa-box", "4": "fa-cloud",
          "5": "fa-gears", "6": "fa-user-check", "7": "fa-rocket", "8": "fa-magnifying-glass-chart",
          "checklist": "fa-list-check", "fontes": "fa-link"}

CSS_INCIDENTES = """
  .parte blockquote{margin:18px 0 0;padding:16px 20px;border-radius:16px;border-left:4px solid var(--g2);
    background:rgb(16 185 129/.07)}
  .parte blockquote p{margin-top:0}
  .parte li.tarefa{list-style:none;margin-left:-22px}
  .parte .caixa-check{display:inline-block;width:14px;height:14px;border:2px solid var(--g2);border-radius:4px;
    margin-right:10px;vertical-align:-2px}
"""


def svg_fluxo():
    W, H, ya, yb = 150, 76, 72, 212

    def caixa(x, y, l1, l2, l3, destaque=False):
        cx = x + W / 2
        return (f'<rect class="{"destaque" if destaque else "caixa-h"}" x="{x}" y="{y}" width="{W}" height="{H}" rx="10"/>'
                f'<text class="nome meio" x="{cx}" y="{y + 24}">{html.escape(l1)}</text>'
                f'<text class="nome meio" x="{cx}" y="{y + 41}">{html.escape(l2)}</text>'
                f'<text class="desc meio" x="{cx}" y="{y + 61}">{html.escape(l3)}</text>')

    c = caixa(40, ya, "01 Especificação", "e arquitetura", "Critérios e ADRs")
    c += caixa(222, ya, "02 Agente de IA", "", "Código, testes e PR")
    c += caixa(404, ya, "03 Docker e", "Docker Hub", "Imagem verificada")
    c += caixa(586, ya, "04 Cloud, K8s", "e banco", "Infra em código")
    c += caixa(586, yb, "05 GitHub", "Actions e CI/CD", "Testes e varreduras")
    c += caixa(404, yb, "06 Revisão e", "aprovação humana", "Duas pessoas aprovam", destaque=True)
    c += caixa(222, yb, "07 Deploy em", "produção", "Canário e chave")
    c += caixa(40, yb, "08 Investigação", "de incidentes", "Hipóteses e lições")
    setas = "".join(f'<path class="seta" d="{d}" marker-end="url(#fluxoSeta)"/>' for d in (
        "M190 110H222", "M372 110H404", "M554 110H586", "M661 148V212", "M586 250H554",
        "M404 250H372", "M222 250H190", "M115 288V320H20V110H40"))
    return f'''<svg class="harness" viewBox="0 0 760 340" role="img" aria-labelledby="fluxoTit">
      <title id="fluxoTit">Fluxo de ponta a ponta em 8 etapas: especificação, agente de IA, Docker, cloud e banco, CI/CD, revisão e aprovação humana, deploy e investigação de incidentes, com as lições voltando para a especificação</title>
      <defs><marker id="fluxoSeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#10b981"/></marker></defs>
      <text class="titulo-h" x="24" y="32">O agente acelera, mas só uma pessoa libera a produção</text>
      {setas}{c}
      <text class="rotulo-h meio" x="570" y="204">tudo verde</text>
      <text class="rotulo-h meio" x="388" y="204">aprovado</text>
      <text class="rotulo-h" x="127" y="312">as lições do pós-incidente voltam para a etapa 01</text>
    </svg>
    <p class="legenda-fig">Desenho próprio. Nada chega à produção sem a aprovação da etapa 06.</p>'''


def chave(titulo):
    m = re.match(r"0?(\d) ", titulo)
    if m:
        return m.group(1)
    return "visao" if titulo.startswith("Visão") else ("checklist" if titulo.startswith("Checklist") else "fontes")


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    texto = MARCA.sub("@@FLUXO@@\n", texto)
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        h = markdown.markdown(corpo, extensions=["tables", "fenced_code"])
        h = h.replace("<p>@@FLUXO@@</p>", svg_fluxo())
        h = h.replace("<li>[ ] ", '<li class="tarefa"><span class="caixa-check" aria-hidden="true"></span>')
        if "@@" in h:
            raise SystemExit("marca de diagrama não substituída em: " + titulo)
        saida.append((titulo.strip(), gc.ajustar_html(h)))
    return saida


def rotulos(titulo):
    k = chave(titulo)
    if k.isdigit():
        return f"etapa-{k}", f"Etapa {int(k):02d}", re.sub(r"^\d+ ", "", titulo), f"{int(k):02d}"
    return {"visao": "visao-geral", "checklist": "checklist", "fontes": "fontes"}[k], "Guia", titulo, ""


def bloco_parte(titulo, corpo):
    anc, rot, nome, marca = rotulos(titulo)
    return f'''  <section class="parte" id="{anc}">
    <span class="marca" aria-hidden="true">{marca}</span>
    <div class="rot">{rot}</div>
    <h2>{html.escape(nome)}</h2>
{corpo}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>'''


def card_sumario(titulo):
    anc, rot, nome, _ = rotulos(titulo)
    return f'''    <a href="#{anc}"><i class="fas {ICONES[chave(titulo)]}" aria-hidden="true"></i>
      <span><span>{rot}</span><strong>{html.escape(nome)}</strong></span></a>'''


def pagina():
    og_titulo = f"{TITULO} | Serufo"
    lista = secoes()
    palavras = len(re.sub(r"<[^>]+>", " ", " ".join(c for _, c in lista)).split())
    minutos = max(5, round(palavras / 200 / 5) * 5)
    sumario = "\n".join(card_sumario(t) for t, _ in lista)
    corpo_partes = "\n".join(bloco_parte(t, c) for t, c in lista)
    corpo = f"""<div class="barra-leitura" aria-hidden="true"></div>
<main class="guia" style="--cor:#10b981">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-route" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>Da especificação à <span class="grad">investigação de incidentes</span></h1>
    <p class="sub">As 8 etapas para levar o código escrito por um agente de IA até a produção com segurança, e para
    investigar com ajuda da IA quando algo dá errado. Um exemplo de clínica atravessa todas as etapas, do primeiro
    critério de aceite ao incidente de uma segunda-feira de manhã.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-layer-group" aria-hidden="true"></i> 8 etapas</span>
      <span class="chip"><i class="fas fa-diagram-project" aria-hidden="true"></i> 1 diagrama</span>
      <span class="chip"><i class="fas fa-hospital" aria-hidden="true"></i> Exemplo de ponta a ponta</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {GUIA['publicada']}</span>
    </div>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio, escrito a partir de documentação oficial e relatórios citados
    ao longo do guia e reunidos no fim, todos consultados em 23/12/2026. A Clínica Horizonte, seus números e seu
    incidente são fictícios, criados para ilustrar o fluxo.</p>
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
                        css_extra=ga.CSS_GUIA + gc.CSS_COMPLETO + gp.CSS_PLATAFORMA + CSS_INCIDENTES) + corpo + gn.RODAPE


def gerar_og():
    """Imagem de prévia 1200x630 no estilo dos outros guias, com as 8 etapas à direita."""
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
    d.text((x, 118), "Da especificação", font=ImageFont.truetype(fb, 62), fill=(255, 255, 255))
    d.text((x, 196), "à investigação", font=ImageFont.truetype(fb, 62), fill=(255, 255, 255))
    d.text((x, 274), "de incidentes", font=ImageFont.truetype(fb, 62), fill=(52, 211, 153))
    y = 380
    for linha in ["8 etapas para levar o código de um", "agente de IA à produção com segurança."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(110, 231, 183))
    fn = ImageFont.truetype(fb, 26)
    x0, y0 = 860, 92
    for i in range(8):
        col, lin = i % 2, i // 2
        bx, by = x0 + col * 150, y0 + lin * 112
        cor = (16, 185, 129) if i == 5 else (71, 85, 105)
        d.rounded_rectangle([bx, by, bx + 128, by + 84], radius=14, fill=cor)
        d.text((bx + 64, by + 42), f"{i + 1:02d}", font=fn, fill=(255, 255, 255), anchor="mm")
    p = os.path.join(BASE, "assets", "og", OG_SLUG + ".jpg")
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
