#!/usr/bin/env python3
"""Gera o guia "Como construir projetos de IA do zero: um fluxo em 10 passos".

Página: novidades/construir-projetos-de-ia-do-zero.html
Imagem de prévia: assets/og/guia-projetos-ia.jpg
Texto: textos/guia-projetos-ia.md

Texto próprio, inspirado no post de Marina Wyss "How I Build AI Projects From
Scratch" (22/09/2026), com crédito e link. Os diagramas são desenhos próprios em
SVG. Reaproveita o visual dos outros guias. Precisa do pacote markdown.

Uso:
    python3 gerar_guia_projetos.py
"""
import html, os, re
import markdown
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga
import gerar_guia_completo as gc

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "construir-projetos-de-ia-do-zero"
GUIA = next(g for g in gn.GUIAS if g["slug"] == SLUG)
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
OG_IMG = "https://serufo.github.io/assets/og/guia-projetos-ia.jpg"
OG_ALT = "Como construir projetos de IA do zero: um fluxo em 10 passos, guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-projetos-ia.md")
URL_ORIGINAL = "https://www.marinawyss.com/blog/how-i-build-ai-projects-from-scratch"

ICONES = {1: "fa-compass", 2: "fa-bullseye", 3: "fa-magnifying-glass", 4: "fa-ruler-combined",
          5: "fa-file-signature", 6: "fa-database", 7: "fa-flask", 8: "fa-scissors",
          9: "fa-layer-group", 10: "fa-vial-circle-check", 11: "fa-chart-line", 12: "fa-rocket",
          13: "fa-list-check"}

AZUL, ROXO, ROSA, VERDE, AMBAR, CINZA = "#3b82f6", "#8b5cf6", "#ec4899", "#10b981", "#f59e0b", "#64748b"

CSS_PROJ = """
  .harness .num{font:700 13px 'Space Grotesk',sans-serif;fill:#fff}
  .harness .peq{font-size:11px;fill:var(--muted)}
  .harness .sim{font-size:12px;font-weight:700;fill:#10b981}
  .harness .nao{font-size:12px;font-weight:700;fill:#f43f5e}
  .harness .branco{font:700 14px 'Space Grotesk',sans-serif;fill:#fff}
  .harness .branco-d{font-size:11.5px;fill:#e0e7ff}
"""


def esc(t):
    return html.escape(t)


def defs(id_):
    return (f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8b5cf6"/></marker>'
            f'<linearGradient id="{id_}G" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/>'
            f'<stop offset="1" stop-color="#8b5cf6"/></linearGradient></defs>')


def caixa(x, y, w, h, nome, linhas=(), cor=None, rx=10):
    s = f'<rect class="caixa-h" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'
    if cor:
        s += f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{cor}"/>'
    s += f'<text class="nome" x="{x + 14}" y="{y + 22}">{esc(nome)}</text>'
    for i, l in enumerate(linhas):
        s += f'<text class="desc" x="{x + 14}" y="{y + 40 + i * 15}">{esc(l)}</text>'
    return s


def svg(id_, vb_h, titulo_acess, titulo, corpo, legenda):
    return f'''<svg class="harness" viewBox="0 0 760 {vb_h}" role="img" aria-labelledby="{id_}Tit">
      <title id="{id_}Tit">{esc(titulo_acess)}</title>
      {defs(id_)}
      <text class="titulo-h" x="24" y="30">{esc(titulo)}</text>
      {corpo}
    </svg>
    <p class="legenda-fig">{legenda}</p>'''


def svg_fluxo():
    passos = [
        ("Por quê", ["aprender, mostrar", "ou ter usuários"], AZUL),
        ("Problema", ["algo que você", "conhece de perto"], AZUL),
        ("Escopo", ["e: precisa", "mesmo de IA?"], AZUL),
        ("Decisões", ["suas, guardadas", "em arquivos"], ROXO),
        ("Base", ["dados, chaves", "e ambientes"], ROXO),
        ("MVP", ["teste que pode", "matar a ideia"], ROSA),
        ("Fases", ["o mais arriscado", "primeiro"], ROSA),
        ("Avaliação", ["testes e conjunto", "de avaliação"], VERDE),
        ("Monitorar", ["cada falha vira", "caso de teste"], VERDE),
        ("Publicar", ["explicar e buscar", "usuários reais"], VERDE),
    ]
    c = []
    for i, (nome, linhas, cor) in enumerate(passos):
        col, lin = i % 5, i // 5
        x, y = 22 + col * 146, 62 + lin * 130
        c.append(caixa(x, y, 132, 78, nome, linhas, cor))
        c.append(f'<circle cx="{x + 116}" cy="{y + 18}" r="11" fill="{cor}"/>'
                 f'<text class="num" x="{x + 116}" y="{y + 22.5}" text-anchor="middle">{i + 1}</text>')
        if col < 4:
            c.append(f'<path class="seta" d="M{x + 132} {y + 39}H{x + 145}" marker-end="url(#fluxo)"/>')
    c.append('<path class="seta" d="M672 140V166H88V188" marker-end="url(#fluxo)"/>')
    leg = [("Preparar", AZUL), ("Organizar", ROXO), ("Experimentar", ROSA), ("Operar", VERDE)]
    x = 24
    for nome, cor in leg:
        c.append(f'<rect x="{x}" y="302" width="14" height="14" rx="4" fill="{cor}"/>'
                 f'<text class="rotulo-h" x="{x + 22}" y="314">{nome}</text>')
        x += 130
    c.append('<path class="seta" d="M560 309H600" style="stroke-dasharray:4 4"/>'
             '<text class="rotulo-h" x="610" y="314">volta ao escopo</text>')
    return svg("fluxo", 334, "Os 10 passos do fluxo: por quê, problema, escopo, decisões, base, MVP, fases, avaliação, "
               "monitoramento e publicação, agrupados em preparar, organizar, experimentar e operar",
               "O fluxo em 10 passos", "".join(c),
               "Desenho próprio, a partir das etapas do post de Marina Wyss. Na prática o caminho tem voltas: "
               "o MVP e o monitoramento mandam você de volta ao escopo.")


def svg_decisao():
    c = []
    qs = [(56, "Há regra clara e dados estruturados?", "ex.: nota fiscal eletrônica com XML"),
          (156, "O problema envolve texto, imagem ou fala?", "algo que só um modelo interpreta"),
          (256, "Um fluxo fixo de passos resolve?", "ler, conferir, organizar")]
    res = [(56, "Software comum", ["ler o XML é mais barato", "e mais confiável"], CINZA, "sim"),
           (156, "Reveja o escopo", ["talvez o problema seja", "outro"], AMBAR, "nao"),
           (256, "Fluxo fixo com IA", ["os dois exemplos", "deste guia param aqui"], VERDE, "sim")]
    for y, q, d in qs:
        c.append(f'<rect x="24" y="{y}" width="390" height="62" rx="12" fill="url(#decisaoG)"/>'
                 f'<text class="branco" x="42" y="{y + 26}">{esc(q)}</text>'
                 f'<text class="branco-d" x="42" y="{y + 46}">{esc(d)}</text>')
    for y, nome, linhas, cor, tipo in res:
        c.append(caixa(474, y, 262, 62, nome, linhas, cor))
        c.append(f'<path class="seta" d="M414 {y + 31}H470" marker-end="url(#decisao)"/>'
                 f'<text class="{tipo}" x="424" y="{y + 25}">{"Sim" if tipo == "sim" else "Não"}</text>')
    for y in (118, 218):
        lab = "Não" if y == 118 else "Sim"
        cls = "nao" if lab == "Não" else "sim"
        c.append(f'<path class="seta" d="M219 {y}V{y + 34}" marker-end="url(#decisao)"/>'
                 f'<text class="{cls}" x="230" y="{y + 22}">{lab}</text>')
    c.append('<path class="seta" d="M219 318V352" marker-end="url(#decisao)"/><text class="nao" x="230" y="340">Não</text>')
    c.append(caixa(24, 356, 712, 50, "Só então teste busca (RAG), agente ou ajuste fino",
                   ["e mantenha só o que melhorar o conjunto de avaliação"], ROSA))
    return svg("decisao", 424, "Árvore de decisão: se há regra clara e dados estruturados, use software comum; se o problema "
               "não envolve texto, imagem ou fala, reveja o escopo; se um fluxo fixo resolve, use um fluxo com IA; "
               "só depois considere busca, agente ou ajuste fino",
               "Precisa mesmo de IA?", "".join(c),
               "Desenho próprio. A pergunta central é do post original; os exemplos são deste guia.")


def svg_spec():
    c = []
    nos = [("Você", "Especificação", ["o que fazer", "e por quê"], AZUL),
           ("Assistente", "Proposta", ["mudanças e", "suposições"], ROXO),
           ("Você", "Revisão", ["pergunta o que", "não entendeu"], AZUL),
           ("Assistente", "Código", ["implementação", "e testes"], ROXO),
           ("Repositório", "Registro", ["commit ligado", "à tarefa"], VERDE)]
    for i, (quem, nome, linhas, cor) in enumerate(nos):
        x = 22 + i * 146
        c.append(f'<rect x="{x}" y="62" width="132" height="22" rx="11" fill="{cor}"/>'
                 f'<text x="{x + 66}" y="77" text-anchor="middle" style="font-size:11.5px;font-weight:700;fill:#fff">{quem}</text>')
        c.append(caixa(x, 94, 132, 78, nome, linhas))
        if i < 4:
            c.append(f'<path class="seta" d="M{x + 132} 133H{x + 145}" marker-end="url(#spec)"/>')
    c.append('<path class="seta" d="M380 172V206H234V176" marker-end="url(#spec)"/>'
             '<text class="rotulo-h" x="248" y="224">discordou ou não entendeu: volta para a proposta</text>')
    c.append(caixa(22, 244, 716, 56, "decisoes.md", ["\"Lemos o XML da NF-e e só usamos visão para cupons: mais barato e mais confiável.\""], VERDE))
    return svg("spec", 318, "Ciclo de desenvolvimento guiado por especificação: você escreve a especificação, o assistente "
               "propõe, você revisa, o assistente implementa e o commit fica ligado à tarefa; se você discorda, volta "
               "para a proposta; as decisões ficam num arquivo",
               "Cada funcionalidade passa por este ciclo", "".join(c),
               "Desenho próprio do fluxo descrito no post. As decisões ficam em arquivo, não no histórico do chat.")


def svg_mvp():
    c = []
    nos = [("Foto", ["da caixa do", "remédio"], CINZA, None),
           ("1. Ler", ["modelo de visão", "nome e dose"], ROSA, "IA"),
           ("Conferir", ["na lista oficial", "de medicamentos"], CINZA, "software"),
           ("2. Organizar", ["modelo de", "linguagem"], ROSA, "IA"),
           ("Lista", ["rascunho para", "o médico revisar"], VERDE, None)]
    for i, (nome, linhas, cor, tag) in enumerate(nos):
        x = 22 + i * 146
        c.append(caixa(x, 62, 132, 78, nome, linhas, cor))
        if tag:
            c.append(f'<text class="peq" x="{x + 66}" y="160" text-anchor="middle">{"avaliada e trocada sozinha" if tag == "IA" else "sem IA"}</text>')
        if i < 4:
            c.append(f'<path class="seta" d="M{x + 132} 101H{x + 145}" marker-end="url(#mvp)"/>')
    for x in (234, 526):
        c.append(f'<path class="seta" d="M{x} 166V196" style="stroke-dasharray:4 4"/>')
    c.append('<rect class="faixa" x="22" y="198" width="716" height="62" rx="10"/>'
             '<text class="nome" x="40" y="222">Registro de cada chamada ao modelo</text>'
             '<text class="desc" x="40" y="242">modelo · prompt e versão · resposta · tempo · custo aproximado · falha</text>')
    c.append('<text class="rotulo-h" x="24" y="288">No Lançador de despesas, o mesmo desenho: foto do cupom → ler valor, data e</text>'
             '<text class="rotulo-h" x="24" y="306">fornecedor → conferir o CNPJ → sugerir a categoria → lançamento para alguém conferir</text>')
    return svg("mvp", 322, "O MVP do exemplo da saúde: foto, leitura com modelo de visão, conferência em lista oficial sem IA, "
               "organização com modelo de linguagem e lista para o médico revisar; as etapas de IA ficam separadas e cada "
               "chamada é registrada",
               "O MVP: duas etapas de IA separadas, tudo registrado", "".join(c),
               "Desenho próprio. Exemplo inventado; no post, as etapas eram ler a estante e sugerir livros.")


def svg_escada():
    c = []
    degraus = [(["Software", "comum"], ["regra clara"], CINZA), (["Uma", "chamada"], ["um modelo,", "um prompt"], AZUL),
               (["Fluxo", "fixo"], ["várias chamadas", "em ordem"], AZUL), (["Busca", "(RAG)"], ["falta", "conhecimento"], ROXO),
               (["Agente"], ["passos", "imprevisíveis"], ROSA), (["Ajuste", "fino"], ["nada mais", "resolveu"], ROSA)]
    for i, (nome, desc, cor) in enumerate(degraus):
        x, h = 24 + i * 120, 86 + i * 34
        y = 352 - h
        c.append(f'<rect x="{x}" y="{y}" width="112" height="{h}" rx="10" fill="{cor}" opacity=".92"/>')
        for k, l in enumerate(nome):
            c.append(f'<text class="branco" x="{x + 10}" y="{y + 22 + k * 17}" style="font-size:13px">{esc(l)}</text>')
        y0 = y + 26 + len(nome) * 17
        for k, l in enumerate(desc):
            c.append(f'<text class="branco-d" x="{x + 10}" y="{y0 + k * 15}" style="font-size:11px">{esc(l)}</text>')
    c.append('<path class="seta" d="M24 64H730" marker-end="url(#escada)"/>'
             '<text class="rotulo-h" x="24" y="56">mais custo, mais tempo de resposta, mais imprevisibilidade</text>')
    c.append('<text class="rotulo-h" x="24" y="110">Os dois exemplos param no fluxo fixo.</text>'
             '<text class="rotulo-h" x="24" y="127">Suba só com evidência do conjunto</text>'
             '<text class="rotulo-h" x="24" y="144">de avaliação.</text>'
             '<path class="seta" d="M120 152V164H320V188" style="stroke-dasharray:4 4" marker-end="url(#escada)"/>')
    return svg("escada", 368, "Escada de complexidade: software comum, uma chamada ao modelo, fluxo fixo, busca (RAG), agente e "
               "ajuste fino; cada degrau traz mais custo e imprevisibilidade",
               "Suba um degrau só quando o de baixo não resolver", "".join(c),
               "Desenho próprio, que resume o aviso do post: técnica que o problema não pede não ganha ponto.")


def svg_fases():
    c = []
    fases = [("Fase 0", "MVP em script", ["lê caixas de", "teste?"]),
             ("Fase 1", "Trocar modelos", ["roteador e", "avaliação"]),
             ("Fase 2", "Menor app útil", ["envia a foto,", "vê a lista"]),
             ("Fase 3", "Conferência", ["lista oficial e", "correções"]),
             ("Fase 4", "Produto", ["login, painel,", "monitoramento"])]
    c.append('<defs><linearGradient id="risco" x1="0" x2="1"><stop offset="0" stop-color="#f43f5e"/>'
             '<stop offset=".5" stop-color="#f59e0b"/><stop offset="1" stop-color="#10b981"/></linearGradient></defs>'
             '<rect x="22" y="54" width="716" height="12" rx="6" fill="url(#risco)"/>'
             '<text class="rotulo-h" x="24" y="88">risco alto: pode mudar o desenho</text>'
             '<text class="rotulo-h" x="736" y="88" text-anchor="end">risco baixo: acabamento</text>')
    for i, (f, nome, linhas) in enumerate(fases):
        x = 22 + i * 146
        c.append(f'<text class="peq" x="{x}" y="116" style="font-weight:700">{f}</text>')
        c.append(caixa(x, 124, 132, 78, nome, linhas))
        if i < 4:
            c.append(f'<path class="seta" d="M{x + 132} 163H{x + 145}" marker-end="url(#fases)"/>')
    c.append('<text class="rotulo-h" x="24" y="236">Cada fase termina com um sistema que funciona de ponta a ponta e tem um prazo aproximado.</text>')
    return svg("fases", 252, "Fases do exemplo Minha lista de remédios, do mais arriscado ao acabamento: MVP em script, troca de "
               "modelos, menor app útil, conferência e produto",
               "Fases do Minha lista de remédios", "".join(c),
               "Desenho próprio. No ShelfScanner, as três primeiras fases foram roteador de modelos com checagem "
               "automática, o menor app útil e as preferências de leitura.")


def svg_avaliacao():
    c = []
    cols = [(22, "Testes de software", AZUL, ["Resposta certa conhecida", "A foto perde o GPS no envio?",
                                              "A lista de um paciente nunca aparece", "para outro?",
                                              "Rodam a cada envio de código"], "passa ou falha"),
            (392, "Conjunto de avaliação da IA", ROSA, ["Exemplos rotulados e fotos pioradas", "Uma mudança no prompt perdeu",
                                                        "remédios? Inventou algum?", "",
                                                        "Roda a cada mudança de modelo ou prompt"], "comparado à versão confiável")]
    for x, nome, cor, linhas, saida in cols:
        c.append(f'<rect class="caixa-h" x="{x}" y="50" width="346" height="186" rx="14"/>'
                 f'<rect x="{x}" y="50" width="346" height="40" rx="14" fill="{cor}"/>'
                 f'<rect x="{x}" y="76" width="346" height="14" fill="{cor}"/>'
                 f'<text class="branco" x="{x + 18}" y="76">{esc(nome)}</text>')
        for i, l in enumerate(linhas):
            cls = "nome" if i == 0 else "desc"
            c.append(f'<text class="{cls}" x="{x + 18}" y="{116 + i * 22}" style="font-weight:{700 if i == 0 else 400}">{esc(l)}</text>')
        c.append(f'<text class="rotulo-h" x="{x + 18}" y="226" style="font-weight:700;fill:{cor}">Resultado: {esc(saida)}</text>')
    chips = ["sei para que serve", "testes passam", "avaliação não piorou", "documentação em dia"]
    c.append('<text class="nome" x="24" y="272">Uma mudança só está pronta quando:</text>')
    for i, t in enumerate(chips):
        x = 22 + i * 180
        c.append(f'<rect x="{x}" y="286" width="174" height="34" rx="17" fill="{VERDE}"/>'
                 f'<text x="{x + 87}" y="307" text-anchor="middle" style="font-size:12px;font-weight:700;fill:#fff">✓ {t}</text>')
    return svg("aval", 340, "Duas camadas de avaliação: testes de software para o que tem resposta certa conhecida e conjunto de "
               "avaliação da IA para o comportamento do modelo; uma mudança só está pronta quando você sabe para que serve, "
               "os testes passam, a avaliação não piorou e a documentação está em dia",
               "Dois tipos de certo, dois jeitos de testar", "".join(c),
               "Desenho próprio. A definição de pronto em quatro condições é do post original.")


def svg_ciclo():
    import math
    c = []
    nos = [("Produção", "usuários reais", AZUL), ("Registros", "e sinais do produto", ROXO),
           ("Falha achada", "ex.: caixas de colírio", ROSA), ("Novo caso", "no conjunto de avaliação", AMBAR),
           ("Correção", "testada e publicada", VERDE)]
    cx, cy, rx, ry = 380, 196, 250, 120
    pos = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        pos.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for i in range(5):
        a1 = -math.pi / 2 + (i + 0.28) * 2 * math.pi / 5
        a2 = -math.pi / 2 + (i + 0.72) * 2 * math.pi / 5
        x1, y1 = cx + rx * math.cos(a1), cy + ry * math.sin(a1)
        x2, y2 = cx + rx * math.cos(a2), cy + ry * math.sin(a2)
        c.append(f'<path class="seta" d="M{x1:.0f} {y1:.0f}A{rx} {ry} 0 0 1 {x2:.0f} {y2:.0f}" marker-end="url(#ciclo)"/>')
    for (x, y), (nome, desc, cor) in zip(pos, nos):
        c.append(f'<rect x="{x - 82:.0f}" y="{y - 26:.0f}" width="164" height="52" rx="12" fill="{cor}"/>'
                 f'<text class="branco" x="{x:.0f}" y="{y - 4:.0f}" text-anchor="middle">{esc(nome)}</text>'
                 f'<text class="branco-d" x="{x:.0f}" y="{y + 14:.0f}" text-anchor="middle">{esc(desc)}</text>')
    c.append(f'<text class="rotulo-h" x="{cx}" y="{cy + 4}" text-anchor="middle">o conjunto de avaliação</text>'
             f'<text class="rotulo-h" x="{cx}" y="{cy + 20}" text-anchor="middle">cresce com cada erro real</text>')
    return svg("ciclo", 350, "Ciclo de melhoria: produção, registros e sinais, falha encontrada, novo caso no conjunto de "
               "avaliação, correção testada, e de volta à produção",
               "Cada falha vira caso de teste", "".join(c),
               "Desenho próprio do ciclo descrito no post.")


DIAGRAMAS = {"FLUXO": svg_fluxo, "DECISAO": svg_decisao, "SPEC": svg_spec, "MVP": svg_mvp,
             "ESCADA": svg_escada, "FASES": svg_fases, "AVALIACAO": svg_avaliacao, "CICLO": svg_ciclo}


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        corpo_html = markdown.markdown(corpo, extensions=["tables", "fenced_code"])
        for chave, f in DIAGRAMAS.items():
            corpo_html = corpo_html.replace(f"<p>@@{chave}@@</p>", f())
        assert not re.search(r"@@[A-Z]+@@", corpo_html), titulo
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
    <span class="kicker"><i class="fas fa-route" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>Como construir <span class="grad">projetos de IA do zero</span>: um fluxo em 10 passos</h1>
    <p class="sub">Da ideia vaga ao sistema publicado: escolher o problema, delimitar, decidir sem terceirizar para a IA,
    fazer do MVP um experimento, avaliar e monitorar. Com exemplos de saúde e de empresa.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-shoe-prints" aria-hidden="true"></i> 10 passos</span>
      <span class="chip"><i class="fas fa-diagram-project" aria-hidden="true"></i> 8 diagramas</span>
      <span class="chip"><i class="fas fa-notes-medical" aria-hidden="true"></i> Exemplos de saúde e empresa</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {g['publicada']}</span>
    </div>
    <p class="credito">Inspirado em <a href="{URL_ORIGINAL}" target="_blank" rel="noopener">How I Build AI Projects
    From Scratch</a>, de Marina Wyss (22/09/2026).</p>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio em português, não uma tradução. Segue as etapas do post de
    Marina Wyss, com crédito a ela onde a ideia ou o número é dela, e acrescenta comentários, diagramas e exemplos
    meus. Os exemplos de saúde e de empresa são inventados e usam só dados sintéticos. Fontes conferidas em 20/12/2026.</p>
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
                        css_extra=ga.CSS_GUIA + gc.CSS_COMPLETO + CSS_PROJ) + corpo + gn.RODAPE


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
    d.text((x, 118), "Projetos de IA", font=ImageFont.truetype(fb, 74), fill=(255, 255, 255))
    d.text((x, 204), "do zero", font=ImageFont.truetype(fb, 74), fill=(249, 168, 212))
    d.text((x, 298), "um fluxo em 10 passos", font=ImageFont.truetype(fb, 42), fill=(255, 255, 255))
    y = 380
    for linha in ["Problema, escopo, MVP, avaliação,", "monitoramento. Saúde e empresa."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(196, 181, 253))
    # dez passos em duas colunas à direita
    cores = [(59, 130, 246)] * 3 + [(139, 92, 246)] * 2 + [(236, 72, 153)] * 2 + [(16, 185, 129)] * 3
    f = ImageFont.truetype(fb, 26)
    for i in range(10):
        col, lin = i // 5, i % 5
        bx, by = 830 + col * 170, 120 + lin * 84
        d.rounded_rectangle([bx, by, bx + 140, by + 62], radius=16, fill=cores[i])
        t = str(i + 1)
        w = d.textlength(t, font=f)
        d.text((bx + 70 - w / 2, by + 16), t, font=f, fill=(255, 255, 255))
    p = os.path.join(BASE, "assets", "og", "guia-projetos-ia.jpg")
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
