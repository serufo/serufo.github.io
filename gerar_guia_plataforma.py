#!/usr/bin/env python3
"""Gera o "Guia da plataforma corporativa de agentes de IA".

Página: novidades/plataforma-corporativa-de-agentes-de-ia.html (card em Aulas)
Imagem de prévia: assets/og/guia-plataforma-agentes.jpg
Texto: textos/guia-plataforma-agentes.md (exportado do Claude Doc do guia)

Mesmo visual dos guias de Novidades (gerar_guia_completo.py). Os dois diagramas
são desenhos próprios em SVG. Precisa do pacote markdown (pip install markdown).

Uso:
    python3 gerar_guia_plataforma.py
"""
import html, os, re
import markdown
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga
import gerar_guia_completo as gc

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "plataforma-corporativa-de-agentes-de-ia"
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
TITULO = "Guia da plataforma corporativa de agentes de IA"
RESUMO = ("Como desenhar e construir, com o time interno, uma plataforma de agentes de IA sem depender de um único "
          "fornecedor: arquitetura, ambientes, templates, identidade, SAP, custos, aprovação, LGPD e plano de estudo.")
PUBLICADO = os.environ.get("PUBLICADO", "23/12/2026")
OG_SLUG = "guia-plataforma-agentes"
OG_IMG = "https://serufo.github.io/assets/og/" + OG_SLUG + ".jpg"
OG_ALT = TITULO + ", guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-plataforma-agentes.md")

# marca do diagrama exportado pelo Doc + as linhas de rótulos que vêm logo abaixo dela
MARCA = re.compile(r"^\*Diagram: (Agentes|Só)[^\n]*\*\n\n(?:[^\n]*\\\n)*[^\n]*\n", re.M)

ICONES = ["fa-route", "fa-sitemap", "fa-server", "fa-cubes", "fa-plug", "fa-chart-line",
          "fa-clipboard-check", "fa-chalkboard-user", "fa-list-check", "fa-link"]

CSS_PLATAFORMA = """
  .harness .destaque{fill:rgb(59 130 246/.12);stroke:#3b82f6;stroke-width:2}
  .harness .transv{fill:rgb(139 92 246/.07);stroke:var(--border);stroke-width:1.5}
  .harness .item{font-size:12.5px;fill:var(--ink)}
  .harness .lig{stroke:var(--muted);stroke-width:1;stroke-dasharray:3 3}
  .harness .meio{text-anchor:middle}
"""


def svg_arquitetura():
    def caixa(x, y, w, h, nome, linhas, destaque=False):
        cx = x + w / 2
        s = f'<rect class="{"destaque" if destaque else "caixa-h"}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
        s += f'<text class="nome meio" x="{cx}" y="{y + 24}">{html.escape(nome)}</text>'
        for i, l in enumerate(linhas):
            s += f'<text class="desc meio" x="{cx}" y="{y + 42 + 16 * i}">{html.escape(l)}</text>'
        return s

    c = caixa(24, 56, 528, 56, "Canais", ["Teams · portal · app de campo · Copilot Studio"])
    c += caixa(24, 136, 528, 56, "Borda e identidade", ["API Gateway com autorizador JWT do Entra ID"])
    c += caixa(24, 216, 528, 56, "Agentes e orquestração",
               ["Python (LangGraph ou Strands) em ECS ou AgentCore Runtime"], destaque=True)
    c += caixa(24, 296, 252, 56, "Gateway de modelos", ["nomes lógicos, cotas e fallback"])
    c += caixa(300, 296, 252, 56, "Gateway de ferramentas", ["MCP com o token do usuário"])
    c += caixa(24, 376, 252, 88, "Provedores de modelos",
               ["Amazon Bedrock", "Azure OpenAI (Foundry)", "Modelos abertos em EKS"])
    c += caixa(300, 376, 252, 88, "Ferramentas e dados",
               ["Busca RAG (OpenSearch)", "mcp-manutencao-sap → SAP", "Consultas ao data lake"])
    setas = "".join(f'<path class="seta" d="{d}" marker-end="url(#arqSeta)"/>' for d in (
        "M288 112V136", "M288 192V216", "M150 272V296", "M426 272V296", "M150 352V376", "M426 352V376"))
    ligs = "".join(f'<line class="lig" x1="552" y1="{y}" x2="576" y2="{y}"/>' for y in (84, 164, 244, 324, 420))
    itens = ["Entra ID", "Segredos e KMS", "Guardrails", "OpenTelemetry", "Langfuse e painéis",
             "Trilha de auditoria", "Cotas e custos", "Catálogo de agentes", "Fluxo de aprovação"]
    transv = ('<rect class="transv" x="576" y="56" width="160" height="408" rx="10"/>'
              '<text class="nome meio" x="656" y="80">Plataforma</text>'
              '<text class="nome meio" x="656" y="98">transversal</text>'
              '<text class="desc meio" x="656" y="116">para todas as camadas</text>'
              + "".join(f'<text class="item" x="592" y="{148 + 24 * i}">{html.escape(t)}</text>'
                        for i, t in enumerate(itens)))
    return f'''<svg class="harness" viewBox="0 0 760 488" role="img" aria-labelledby="arqTit">
      <title id="arqTit">Arquitetura de referência: canais, borda e identidade, agentes, gateway de modelos e gateway de ferramentas, provedores de modelos e ferramentas de dados, com uma plataforma transversal de segurança, observabilidade, custos e aprovação</title>
      <defs><marker id="arqSeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#3b82f6"/></marker></defs>
      <text class="titulo-h" x="24" y="30">Agentes só falam com dois gateways, e é aí que se troca fornecedor</text>
      {setas}{ligs}{c}{transv}
    </svg>
    <p class="legenda-fig">Desenho próprio. A Agro Vale é uma empresa fictícia usada como exemplo ao longo do guia.</p>'''


def svg_aprovacao():
    W, H = 156, 72

    def caixa(cx, cy, nome, l1, l2, destaque=False):
        x, y = cx - W / 2, cy - H / 2
        return (f'<rect class="{"destaque" if destaque else "caixa-h"}" x="{x}" y="{y}" width="{W}" height="{H}" rx="10"/>'
                f'<text class="nome meio" x="{cx}" y="{cy - 10}">{html.escape(nome)}</text>'
                f'<text class="desc meio" x="{cx}" y="{cy + 8}">{html.escape(l1)}</text>'
                f'<text class="desc meio" x="{cx}" y="{cy + 24}">{html.escape(l2)}</text>')

    c = caixa(102, 140, "Pedido", "PR com a ficha", "agente.yaml")
    c += caixa(282, 140, "Checagens", "avaliação, segurança,", "modelos e orçamento")
    c += caixa(462, 140, "Revisões", "por nível de risco:", "negócio, SI, DPO")
    c += caixa(644, 280, "Publicação", "canário de 10%", "pelo pipeline", destaque=True)
    c += caixa(462, 280, "Catálogo", "versão e dono", "revisão semestral")
    setas = "".join(f'<path class="seta" d="{d}" marker-end="url(#aprSeta)"/>' for d in (
        "M180 140H204", "M360 140H384", "M540 140H580", "M644 180V244", "M566 280H540", "M644 100V76H102V104"))
    return f'''<svg class="harness" viewBox="0 0 760 340" role="img" aria-labelledby="aprTit">
      <title id="aprTit">Fluxo de aprovação: pedido, checagens automáticas, revisões por nível de risco e decisão; aprovado vai para publicação com canário e entra no catálogo; reprovado volta ao time</title>
      <defs><marker id="aprSeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#3b82f6"/></marker></defs>
      <text class="titulo-h" x="24" y="30">Só chega à produção o agente aprovado em todas as revisões</text>
      {setas}{c}
      <polygon class="caixa-h" points="580,140 644,100 708,140 644,180"/>
      <text class="nome meio" x="644" y="145" style="font-weight:600">Aprovado?</text>
      <text class="rotulo-h meio" x="373" y="68">não: o time corrige e reenvia</text>
      <text class="rotulo-h" x="654" y="216">sim</text>
    </svg>
    <p class="legenda-fig">Desenho próprio. A intensidade das revisões depende do nível de risco do agente.</p>'''


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    texto = MARCA.sub(lambda m: "@@ARQ@@\n" if m.group(1) == "Agentes" else "@@APR@@\n", texto)
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        h = markdown.markdown(corpo, extensions=["tables", "fenced_code"])
        h = h.replace("<p>@@ARQ@@</p>", svg_arquitetura()).replace("<p>@@APR@@</p>", svg_aprovacao())
        if "@@" in h:
            raise SystemExit("marca de diagrama não substituída em: " + titulo)
        saida.append((titulo.strip(), gc.ajustar_html(h)))
    return saida


def bloco_parte(i, titulo, corpo):
    return f'''  <section class="parte" id="parte-{i}">
    <span class="marca" aria-hidden="true">{i:02d}</span>
    <div class="rot">Parte {i}</div>
    <h2>{html.escape(titulo)}</h2>
{corpo}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>'''


def card_sumario(i, titulo):
    ic = ICONES[i - 1] if i <= len(ICONES) else "fa-file-lines"
    return f'''    <a href="#parte-{i}"><i class="fas {ic}" aria-hidden="true"></i>
      <span><span>Parte {i}</span><strong>{html.escape(titulo)}</strong></span></a>'''


def pagina():
    og_titulo = f"{TITULO} | Serufo"
    lista = secoes()
    palavras = len(re.sub(r"<[^>]+>", " ", " ".join(c for _, c in lista)).split())
    minutos = max(5, round(palavras / 200 / 5) * 5)
    sumario = "\n".join(card_sumario(i, t) for i, (t, _) in enumerate(lista, 1))
    corpo_partes = "\n".join(bloco_parte(i, t, c) for i, (t, c) in enumerate(lista, 1))
    corpo = f"""<div class="barra-leitura" aria-hidden="true"></div>
<main class="guia" style="--cor:#3b82f6">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-building" aria-hidden="true"></i> Guia · Aulas</span>
    <h1>Plataforma corporativa de <span class="grad">agentes de IA</span>, sem depender de um fornecedor</h1>
    <p class="sub">Como desenhar e construir, junto com o time interno, uma base comum para criar e publicar agentes:
    arquitetura de referência, ambientes, templates, identidade, SAP, custos, aprovação e LGPD. Termina com um
    exercício por requisito e um plano de estudo de 8 semanas.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-layer-group" aria-hidden="true"></i> {len(lista)} partes</span>
      <span class="chip"><i class="fas fa-diagram-project" aria-hidden="true"></i> 2 diagramas</span>
      <span class="chip"><i class="fas fa-dumbbell" aria-hidden="true"></i> 16 exercícios práticos</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {PUBLICADO}</span>
    </div>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio. Nomes de serviços, versões e datas foram conferidos nas
    páginas oficiais em 23/12/2026 e estão reunidos na última parte. A Agro Vale e o Assistente de Manutenção são
    exemplos fictícios.</p>
  </div>

  <section id="sumario">
    <div class="sec-titulo"><span class="tag">Sumário</span></div>
    <h2>O caminho do guia</h2>
    <div class="sumario">
{sumario}
    </div>
  </section>

{corpo_partes}

  <a class="voltar" href="../aulas/">← Voltar para Aulas</a>
{gn.bloco_acompanhe()}
{gs.barra_compartilhar(og_titulo, URL)}
</main>
{ga.JS_GUIA}"""
    cab = gn.cabecalho(TITULO, RESUMO, PAGINA, og_titulo, RESUMO, og_img=OG_IMG, og_alt=OG_ALT,
                       css_extra=ga.CSS_GUIA + gc.CSS_COMPLETO + CSS_PLATAFORMA)
    # o card do guia fica em Aulas, então o menu marca Aulas, e não Novidades
    cab = cab.replace('<a href="../novidades/" class="active">', '<a href="../novidades/">')
    cab = cab.replace('<a href="../aulas/">Aulas</a>', '<a href="../aulas/" class="active">Aulas</a>', 1)
    return cab + corpo + gn.RODAPE


def gerar_og():
    """Imagem de prévia 1200x630 no estilo dos outros guias, com as camadas da arquitetura à direita."""
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (11, 17, 32))
    px = img.load()
    for yy in range(H):
        for xx in range(W):
            t = xx / W
            r = int(11 + 20 * (1 - t) * (1 - yy / H) + 30 * t * (yy / H))
            g = int(17 + 30 * (1 - t) * (1 - yy / H))
            b = int(32 + 90 * (1 - t) * (1 - yy / H) + 60 * t * (yy / H))
            px[xx, yy] = (min(r, 255), min(g, 255), min(b, 255))
    d = ImageDraw.Draw(img)
    for i in range(W):
        t = i / W
        cor = (int(59 + (16 - 59) * t), int(130 + (185 - 130) * t), int(246 + (129 - 246) * t))
        d.line([(i, 0), (i, 12)], fill=cor)
        d.line([(i, H - 12), (i, H)], fill=cor)
    x = 64
    d.text((x, 64), "GUIA  •  AULAS", font=ImageFont.truetype(fb, 28), fill=(147, 197, 253))
    d.text((x, 118), "Plataforma", font=ImageFont.truetype(fb, 70), fill=(255, 255, 255))
    d.text((x, 200), "corporativa de", font=ImageFont.truetype(fb, 70), fill=(255, 255, 255))
    d.text((x, 282), "agentes de IA", font=ImageFont.truetype(fb, 70), fill=(96, 165, 250))
    y = 386
    for linha in ["Arquitetura, ambientes, SAP, custos", "e LGPD, sem depender de um fornecedor."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(147, 197, 253))
    cx, by = 960, 96
    for i, (w, cor) in enumerate([(330, (71, 85, 105)), (330, (71, 85, 105)), (330, (59, 130, 246)),
                                  (None, (100, 116, 139)), (None, (100, 116, 139))]):
        if w:
            d.rounded_rectangle([cx - w / 2, by, cx + w / 2, by + 62], radius=14, fill=cor)
        else:
            d.rounded_rectangle([cx - 165, by, cx - 8, by + 62], radius=14, fill=cor)
            d.rounded_rectangle([cx + 8, by, cx + 165, by + 62], radius=14, fill=cor)
        by += 84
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
