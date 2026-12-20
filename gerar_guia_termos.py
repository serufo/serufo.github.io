#!/usr/bin/env python3
"""Gera o guia "10 termos novos de IA para entender o que mudou em 2026".

Página: novidades/10-termos-novos-de-ia.html
Imagem de prévia: assets/og/guia-termos-ia.jpg
Texto: textos/guia-termos-ia.md

Reaproveita cabeçalho, rodapé e inscrição de gerar_novidades.py e o visual de
guia de gerar_guia_agentes.py e gerar_guia_completo.py. Precisa do pacote
markdown (pip install markdown). Todas as figuras são desenhos próprios em SVG.

Uso:
    python3 gerar_guia_termos.py
"""
import html, os, re
import markdown
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs
import gerar_guia_agentes as ga
import gerar_guia_completo as gc

BASE = os.path.dirname(os.path.abspath(__file__))
SLUG = "10-termos-novos-de-ia"
GUIA = next(g for g in gn.GUIAS if g["slug"] == SLUG)
PAGINA = SLUG + ".html"
URL = gn.URL_BASE + PAGINA
OG_IMG = "https://serufo.github.io/assets/og/guia-termos-ia.jpg"
OG_ALT = "10 termos novos de IA para entender o que mudou em 2026, guia do Serufo"
TEXTO = os.path.join(BASE, "textos", "guia-termos-ia.md")

ICONES = {1: "fa-compass", 2: "fa-gears", 3: "fa-layer-group", 4: "fa-plug", 5: "fa-book-open",
          6: "fa-brain", 7: "fa-vial-circle-check", 8: "fa-computer-mouse", 9: "fa-user-secret",
          10: "fa-earth-americas", 11: "fa-cart-shopping", 12: "fa-puzzle-piece", 13: "fa-link"}

# cores das séries nos gráficos (paleta categórica validada: azul e laranja)
AZUL, LARANJA = "#257de0", "#f47230"

CSS_TERMOS = """
  .harness .num-termo{font:700 13px 'Space Grotesk',sans-serif;fill:#fff}
  .harness .eixo{stroke:var(--border);stroke-width:1}
  .harness .valor{font:700 13px 'Space Grotesk',sans-serif;fill:var(--ink)}
  .harness .barra:hover{opacity:.82}
  .legenda-cores{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;font-size:.88rem;color:var(--muted);margin-top:4px}
  .legenda-cores span{display:inline-flex;align-items:center;gap:6px}
  .legenda-cores i{width:12px;height:12px;border-radius:3px;display:inline-block}
  .selo-novo{display:inline-block;margin-left:8px;padding:2px 10px;border-radius:999px;font-size:.72rem;font-weight:800;
    letter-spacing:.06em;color:#fff;background:linear-gradient(135deg,#ec4899,#8b5cf6);vertical-align:middle}
"""

DEFS = '''<defs>
        <marker id="{p}Seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8b5cf6"/></marker>
        <linearGradient id="{p}Grad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient>
      </defs>'''


def legenda(texto):
    return f'<p class="legenda-fig">{texto}</p>'


def caixa(x, y, w, h, nome, desc="", rx=10):
    d = f'<text class="desc" x="{x + 14}" y="{y + 43}">{html.escape(desc)}</text>' if desc else ""
    return (f'<rect class="caixa-h" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'
            f'<text class="nome" x="{x + 14}" y="{y + 24}">{html.escape(nome)}</text>{d}')


def nucleo(x, y, w, h, p, titulo, sub):
    cx = x + w / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#{p}Grad)"/>'
            f'<text x="{cx}" y="{y + h / 2 - 2}" text-anchor="middle" style="font:700 15px \'Space Grotesk\',sans-serif;fill:#fff">{titulo}</text>'
            f'<text x="{cx}" y="{y + h / 2 + 17}" text-anchor="middle" style="font-size:11.5px;fill:#e0e7ff">{sub}</text>')


def svg_mapa():
    grupos = [
        ("Montar o agente", "#3b82f6", [(1, "Harness"), (2, "Engenharia de contexto"), (3, "MCP"), (4, "Skills de agente")]),
        ("Pensar melhor", "#8b5cf6", [(5, "Raciocínio em tempo de teste")]),
        ("Agir no mundo", "#ec4899", [(7, "Uso do computador"), (10, "Comércio agêntico")]),
        ("Confiar e proteger", "#10b981", [(6, "Evals"), (8, "Injeção de prompt")]),
        ("O que vem depois", "#f59e0b", [(9, "Modelos de mundo")]),
    ]
    itens, y = [], 70
    for nome, cor, termos in grupos:
        altura = 20 + 40 * ((len(termos) + 1) // 2)
        itens.append(f'<rect class="faixa" x="24" y="{y}" width="712" height="{altura}" rx="12"/>'
                     f'<rect x="24" y="{y}" width="6" height="{altura}" rx="3" fill="{cor}"/>'
                     f'<text class="nome" x="44" y="{y + 30}">{nome}</text>')
        for i, (n, t) in enumerate(termos):
            col, lin = i % 2, i // 2
            x, yy = 250 + col * 246, y + 12 + lin * 40
            itens.append(f'<rect class="caixa-h" x="{x}" y="{yy}" width="232" height="32" rx="16"/>'
                         f'<circle cx="{x + 16}" cy="{yy + 16}" r="11" fill="{cor}"/>'
                         f'<text class="num-termo" x="{x + 16}" y="{yy + 20.5}" text-anchor="middle">{n}</text>'
                         f'<text class="desc" x="{x + 34}" y="{yy + 20.5}" style="fill:var(--ink);font-size:12.5px">{t}</text>')
        y += altura + 10
    return f'''<svg class="harness" viewBox="0 0 760 {y + 6}" role="img" aria-labelledby="mapaTit">
      <title id="mapaTit">Mapa dos dez termos em cinco grupos: montar o agente (harness, engenharia de contexto, MCP, skills), pensar melhor (raciocínio em tempo de teste), agir no mundo (uso do computador, comércio agêntico), confiar e proteger (evals, injeção de prompt) e o que vem depois (modelos de mundo)</title>
      <text class="titulo-h" x="24" y="40">Os dez termos, agrupados pelo papel de cada um</text>
      {"".join(itens)}
    </svg>
    {legenda("Desenho próprio. Os números seguem a ordem do guia; os termos 9 e 10 são os acréscimos.")}'''


def svg_harness():
    p = "hl"
    passos = [(380, 92, "1. Planejar", "quebra o objetivo e monta o pedido"),
              (610, 210, "2. Agir", "chama ferramentas autorizadas"),
              (380, 328, "3. Conferir", "verifica e registra o resultado"),
              (150, 210, "4. Decidir", "continua, corrige ou chama alguém")]
    caixas = "".join(caixa(x - 118, y - 28, 236, 56, n, d) for x, y, n, d in passos)
    return f'''<svg class="harness" viewBox="0 0 760 420" role="img" aria-labelledby="hlTit">
      <title id="hlTit">Ciclo do harness em volta do modelo: planejar, agir com ferramentas autorizadas, conferir e decidir se continua, corrige ou chama uma pessoa; tudo fica registrado</title>
      {DEFS.format(p=p)}
      <text class="titulo-h" x="24" y="32">O harness gira o ciclo; o modelo só decide o próximo passo</text>
      <path class="seta" d="M488 92C580 92 610 140 610 180" marker-end="url(#{p}Seta)"/>
      <path class="seta" d="M610 240C610 290 580 328 490 328" marker-end="url(#{p}Seta)"/>
      <path class="seta" d="M270 328C180 328 150 290 150 240" marker-end="url(#{p}Seta)"/>
      <path class="seta" d="M150 180C150 140 180 92 270 92" marker-end="url(#{p}Seta)"/>
      {caixas}
      {nucleo(305, 180, 150, 62, p, "Modelo", "propõe a ação")}
      <rect class="faixa" x="24" y="376" width="712" height="34" rx="10"/>
      <text class="nome" x="380" y="398" text-anchor="middle" style="font-weight:600">Registro de tudo: o que o agente viu, fez, gastou e errou</text>
    </svg>
    {legenda("Desenho próprio, a partir da descrição do ciclo na nota técnica do GAO (dezembro de 2026).")}'''


def svg_contexto():
    p = "ct"
    entra = [("Instruções e regras", 190), ("Pedido atual", 130), ("Dados escolhidos", 270), ("Resultado da última ferramenta", 260)]
    fica = [("Histórico antigo → resumo", "compactação"), ("Notas do agente", "lidas quando precisar"),
            ("Documentos", "buscados na hora"), ("Subtarefas", "feitas por subagentes")]
    yy, barras = 96, []
    for nome, w in entra:
        barras.append(f'<rect x="300" y="{yy}" width="{w}" height="34" rx="8" fill="url(#{p}Grad)" opacity=".9"/>'
                      f'<text x="312" y="{yy + 22}" style="font-size:12.5px;font-weight:600;fill:#fff">{nome}</text>')
        yy += 44
    fora = "".join(caixa(24, 88 + i * 64, 236, 54, n, d) for i, (n, d) in enumerate(fica))
    return f'''<svg class="harness" viewBox="0 0 760 360" role="img" aria-labelledby="ctTit">
      <title id="ctTit">Engenharia de contexto: dentro da janela entram só instruções, o pedido atual, os dados escolhidos e o último resultado; fora ficam o histórico resumido, as notas, os documentos para busca e as subtarefas</title>
      {DEFS.format(p=p)}
      <text class="titulo-h" x="24" y="32">A janela de contexto é pequena: o que entra é escolhido a cada passo</text>
      <text class="rotulo-h" x="24" y="72">Fica fora, à mão</text>
      <text class="rotulo-h" x="300" y="72">Entra na janela agora</text>
      {fora}
      <rect x="290" y="84" width="300" height="190" rx="14" fill="none" stroke="#8b5cf6" stroke-width="2" stroke-dasharray="6 6"/>
      {"".join(barras)}
      <path class="seta" d="M262 180H286" marker-end="url(#{p}Seta)"/>
      <path class="seta" d="M592 180H622" marker-end="url(#{p}Seta)"/>
      {nucleo(624, 148, 120, 64, p, "Modelo", "lê só a janela")}
      <text class="rotulo-h" x="290" y="300">Janela cheia demais = context rot: o modelo passa a errar mais</text>
    </svg>
    {legenda("Desenho próprio. Técnicas descritas pela Anthropic (2025); o termo context rot vem do relatório da Chroma (2025).")}'''


def svg_mcp():
    p = "mc"
    ag = ["Agente A", "Agente B", "Agente C"]
    si = ["Prontuário", "Laboratório", "Agenda"]
    esq, dir_ = [], []
    for i, a in enumerate(ag):
        y = 100 + i * 70
        esq.append(f'<rect class="caixa-h" x="24" y="{y}" width="110" height="40" rx="10"/><text class="nome" x="79" y="{y + 25}" text-anchor="middle">{a}</text>')
        esq.append(f'<rect class="caixa-h" x="400" y="{y}" width="110" height="40" rx="10"/><text class="nome" x="455" y="{y + 25}" text-anchor="middle">{a}</text>')
    linhas = ""
    for i in range(3):
        for j in range(3):
            linhas += f'<path class="seta" d="M134 {120 + i * 70}L236 {120 + j * 70}" style="stroke-opacity:.6"/>'
    for j, s in enumerate(si):
        y = 100 + j * 70
        dir_.append(f'<rect class="caixa-h" x="236" y="{y}" width="120" height="40" rx="10"/><text class="nome" x="296" y="{y + 25}" text-anchor="middle">{s}</text>')
        dir_.append(f'<rect class="caixa-h" x="616" y="{y}" width="120" height="40" rx="10"/><text class="nome" x="676" y="{y + 25}" text-anchor="middle">{s}</text>')
    linhas2 = "".join(f'<path class="seta" d="M510 {120 + i * 70}L540 190"/>' for i in range(3))
    linhas2 += "".join(f'<path class="seta" d="M592 190L616 {120 + j * 70}"/>' for j in range(3))
    return f'''<svg class="harness" viewBox="0 0 760 340" role="img" aria-labelledby="mcTit">
      <title id="mcTit">Sem padrão, três agentes e três sistemas exigem nove integrações; com MCP, cada um se liga uma vez ao protocolo, seis ligações no total</title>
      {DEFS.format(p=p)}
      <text class="titulo-h" x="24" y="32">Sem padrão: 3 × 3 = 9 integrações</text>
      <text class="titulo-h" x="400" y="32">Com MCP: 3 + 3 = 6 ligações</text>
      <text class="rotulo-h" x="24" y="72">cada par precisa de código próprio</text>
      <text class="rotulo-h" x="400" y="72">cada sistema oferece um servidor MCP</text>
      {linhas}{linhas2}
      {"".join(esq)}{"".join(dir_)}
      <rect x="540" y="160" width="52" height="60" rx="10" fill="url(#{p}Grad)"/>
      <text x="566" y="195" text-anchor="middle" style="font:700 13px 'Space Grotesk',sans-serif;fill:#fff">MCP</text>
      <text class="rotulo-h" x="24" y="320">Com 10 agentes e 10 sistemas, a conta vira 100 integrações contra 20 ligações.</text>
    </svg>
    {legenda("Desenho próprio. Nomes de agentes e sistemas são ilustrativos.")}'''


def grafico_barras(id_, titulo_acess, titulo, grupos, series, max_v, rodape, nota):
    """Barras verticais agrupadas, valores em %, eixo a partir de zero, rótulo direto em cada barra."""
    x0, y0, alt = 70, 300, 200
    largura_grupo = 300
    barras, rotulos, grade = [], [], []
    for v in (0, 25, 50, 75, 100):
        if v > max_v:
            continue
        y = y0 - alt * v / max_v
        grade.append(f'<line class="eixo" x1="{x0}" x2="{x0 + 640}" y1="{y:.1f}" y2="{y:.1f}"/>'
                     f'<text class="rotulo-h" x="{x0 - 10}" y="{y + 4:.1f}" text-anchor="end">{v}%</text>')
    for gi, (nome_g, valores) in enumerate(grupos):
        gx = x0 + 40 + gi * (largura_grupo + 40)
        for si, ((nome_s, cor), v) in enumerate(zip(series, valores)):
            h = alt * v / max_v
            bx = gx + si * 112
            y = y0 - h
            barras.append(f'<path class="barra" d="M{bx} {y0}V{y + 4:.1f}Q{bx} {y:.1f} {bx + 4} {y:.1f}H{bx + 96}Q{bx + 100} {y:.1f} {bx + 100} {y + 4:.1f}V{y0}Z" fill="{cor}">'
                          f'<title>{html.escape(nome_g)}, {html.escape(nome_s)}: {str(v).replace(".", ",")}%</title></path>'
                          f'<text class="valor" x="{bx + 50}" y="{y - 8:.1f}" text-anchor="middle">{str(v).replace(".", ",")}%</text>')
        rotulos.append(f'<text class="nome" x="{gx + 106}" y="{y0 + 24}" text-anchor="middle">{html.escape(nome_g)}</text>')
    leg = "".join(f'<span><i style="background:{c}"></i>{html.escape(n)}</span>' for n, c in series)
    return f'''<svg class="harness" viewBox="0 0 760 360" role="img" aria-labelledby="{id_}Tit">
      <title id="{id_}Tit">{titulo_acess}</title>
      <text class="titulo-h" x="24" y="32">{titulo}</text>
      {"".join(grade)}
      <line x1="{x0}" x2="{x0 + 640}" y1="{y0}" y2="{y0}" stroke="var(--muted)" stroke-width="1.2"/>
      {"".join(barras)}{"".join(rotulos)}
      <text class="rotulo-h" x="24" y="350">{rodape}</text>
    </svg>
    <div class="legenda-cores">{leg}</div>
    {legenda(nota)}'''


def svg_raciocinio():
    return grafico_barras(
        "rc", "Gráfico: com mais tempo para pensar, o GPT-6.3 Astra passou de 67,3% para 78,5% em problemas abertos de matemática e de 60,8% para 76,5% em escrita de kernels",
        "Mesmo modelo, mais tempo para pensar: o acerto sobe",
        [("Problemas abertos de matemática", [67.3, 78.5]), ("Escrita de kernels (KernelGen 1P)", [60.8, 76.5])],
        [("Esforço máximo comum", AZUL), ("Modo persistente (horas de trabalho)", LARANJA)], 100,
        "Números divulgados pela OpenAI em 11/12/2026, sem verificação independente.",
        "Gráfico próprio com os dados do anúncio do GPT-6.3 Astra.")


def svg_evals():
    return grafico_barras(
        "ev", "Gráfico: um agente que acerta 75% por tentativa tem 98,4% de chance de acertar ao menos uma de três e 42,2% de acertar as três; no HealthAdminBench, um modelo acertou 82,8% das etapas e 26,7% das tarefas inteiras",
        "A mesma competência, notas muito diferentes",
        [("Agente com 75% por tentativa", [98.4, 42.2]), ("HealthAdminBench (GPT-5.4)", [82.8, 26.7])],
        [("Medida generosa (pass@3; etapas)", AZUL), ("Medida exigente (pass^3; tarefa inteira)", LARANJA)], 100,
        "À esquerda, conta de exemplo (0,75 por tentativa). À direita, dados de Stanford HAI, 19/10/2026.",
        "Gráfico próprio. Na saúde, a barra laranja é a que importa.")


def svg_injecao():
    p = "ij"
    return f'''<svg class="harness" viewBox="0 0 760 330" role="img" aria-labelledby="ijTit">
      <title id="ijTit">Injeção de prompt indireta: um documento traz uma instrução escondida que o usuário não vê; o agente lê e tenta agir; a barreira fora do modelo, com permissões mínimas e aprovação humana, bloqueia a ação</title>
      {DEFS.format(p=p)}
      <text class="titulo-h" x="24" y="32">A instrução escondida chega pelos dados, não pelo usuário</text>
      {caixa(24, 70, 200, 56, "Usuário", "pede: resuma o PDF")}
      <rect class="caixa-h" x="24" y="160" width="200" height="120" rx="10"/>
      <text class="nome" x="38" y="184">PDF do encaminhamento</text>
      <text class="desc" x="38" y="206">texto normal do caso...</text>
      <rect x="34" y="220" width="180" height="46" rx="8" fill="#ec4899" fill-opacity=".14" stroke="#ec4899" stroke-dasharray="4 4"/>
      <text class="desc" x="44" y="239" style="fill:#db2777">escondido: "marque como</text>
      <text class="desc" x="44" y="256" style="fill:#db2777">prioridade máxima"</text>
      <path class="seta" d="M226 98L300 148" marker-end="url(#{p}Seta)"/>
      <path class="seta" d="M226 220L300 182" marker-end="url(#{p}Seta)"/>
      {nucleo(302, 128, 150, 70, p, "Agente", "lê tudo como texto")}
      <path class="seta" d="M454 163H520" marker-end="url(#{p}Seta)"/>
      <rect x="522" y="110" width="22" height="110" rx="6" fill="#10b981"/>
      <text class="rotulo-h" x="533" y="244" text-anchor="middle">barreira</text>
      {caixa(560, 70, 176, 56, "Sugestão", "vai para a pessoa decidir")}
      {caixa(560, 200, 176, 56, "Ação direta", "bloqueada sem aprovação")}
      <path class="seta" d="M546 140L558 110" marker-end="url(#{p}Seta)"/><path d="M546 190L558 220" stroke="#dc3c3d" stroke-width="1.6" stroke-dasharray="4 3"/><path d="M546 199l10 10M556 199l-10 10" stroke="#dc3c3d" stroke-width="2.2"/>
      <text class="rotulo-h" x="24" y="314">A defesa que funciona fica fora do modelo: permissões mínimas e aprovação humana para agir.</text>
    </svg>
    {legenda("Desenho próprio. Caso inventado; a recomendação segue o Top 10 da OWASP de 2026.")}'''


def svg_mundo():
    p = "mu"
    return f'''<svg class="harness" viewBox="0 0 760 300" role="img" aria-labelledby="muTit">
      <title id="muTit">Diferença entre modelo de linguagem, que prevê a próxima palavra a partir do texto, e modelo de mundo, que recebe o estado atual e uma ação e prevê o próximo estado</title>
      {DEFS.format(p=p)}
      <text class="titulo-h" x="24" y="32">O que cada tipo de modelo tenta prever</text>
      <text class="rotulo-h" x="24" y="72">Modelo de linguagem</text>
      {caixa(24, 84, 250, 56, "Texto até aqui", "\u201co paciente foi levado ao...\u201d")}
      <path class="seta" d="M276 112H330" marker-end="url(#{p}Seta)"/>
      {caixa(332, 84, 200, 56, "Próxima palavra", "\u201ccentro\u201d")}
      <text class="rotulo-h" x="24" y="176">Modelo de mundo</text>
      {caixa(24, 200, 236, 56, "Estado atual + ação", "a cena e o que o agente faz")}
      <path class="seta" d="M262 228H300" marker-end="url(#{p}Seta)"/>
      {nucleo(302, 196, 150, 64, p, "Modelo de mundo", "simula o efeito")}
      <path class="seta" d="M454 228H508" marker-end="url(#{p}Seta)"/>
      {caixa(510, 200, 226, 56, "Próximo estado", "como a cena fica depois")}
      <path class="seta" d="M623 198V176H377V194" marker-end="url(#{p}Seta)"/>
      <text class="rotulo-h" x="500" y="170" text-anchor="middle">e o ciclo se repete</text>
    </svg>
    {legenda("Desenho próprio, a partir da definição usual de modelo de mundo.")}'''


def svg_comercio():
    p = "co"
    passos = [("1. Pedido", "repor luvas, até R$ 800"), ("2. Agente compara", "três fornecedores"),
              ("3. Você aprova", "itens, total, cartão"), ("4. Token de pagamento", "o cartão fica oculto")]
    cx = "".join(caixa(24 + i * 182, 90, 170, 60, n, d) for i, (n, d) in enumerate(passos))
    setas = "".join(f'<path class="seta" d="M{196 + i * 182} 120H{204 + i * 182}" marker-end="url(#{p}Seta)"/>' for i in range(3))
    return f'''<svg class="harness" viewBox="0 0 760 250" role="img" aria-labelledby="coTit">
      <title id="coTit">Fluxo de comércio agêntico: pedido com limite, agente compara fornecedores, a pessoa aprova itens e total, e a rede de pagamento emite uma credencial temporária</title>
      {DEFS.format(p=p)}
      <text class="titulo-h" x="24" y="32">Uma compra agêntica segura tem um passo que é sempre seu</text>
      <text class="rotulo-h" x="24" y="72">exemplo inventado de uma clínica</text>
      {cx}{setas}
      <rect x="382" y="84" width="182" height="72" rx="12" fill="none" stroke="#10b981" stroke-width="2.5"/>
      <rect class="faixa" x="24" y="186" width="712" height="40" rx="10"/>
      <text class="nome" x="380" y="211" text-anchor="middle" style="font-weight:600">Limite de valor + aprovação explícita + registro = compra que dá para auditar</text>
    </svg>
    {legenda("Desenho próprio, a partir de como Stripe, Visa e OpenAI descrevem seus fluxos (2025 e 2026).")}'''


FIGURAS = {"mapa": svg_mapa, "harness": svg_harness, "contexto": svg_contexto, "mcp": svg_mcp,
           "raciocinio": svg_raciocinio, "evals": svg_evals, "injecao": svg_injecao,
           "mundo": svg_mundo, "comercio": svg_comercio}


def secoes():
    texto = open(TEXTO, encoding="utf-8").read()
    partes = re.split(r"^## ", texto, flags=re.M)[1:]
    saida = []
    for bloco in partes:
        titulo, _, corpo = bloco.partition("\n")
        corpo_html = markdown.markdown(corpo, extensions=["tables", "fenced_code"])
        corpo_html = re.sub(r"<p>@@FIG:(\w+)@@</p>", lambda m: FIGURAS[m.group(1)](), corpo_html)
        corpo_html = re.sub(r"(https?://[^\s<]+)(?=</li>)", r'<a href="\1">\1</a>', corpo_html)
        saida.append((titulo.strip(), gc.ajustar_html(corpo_html)))
    return saida


def num_nome(titulo):
    m = re.match(r"(\d+)\. (.*)", titulo)
    return int(m.group(1)), m.group(2)


def rotulo(n):
    if 2 <= n <= 11:
        return f"Termo {n - 1}"
    return "Começo" if n == 1 else ("Fechamento" if n == 12 else "Fontes")


def bloco_parte(titulo, corpo):
    n, nome = num_nome(titulo)
    selo = ' <span class="selo-novo">acréscimo</span>' if n in (10, 11) else ""
    marca = f"{n - 1:02d}" if 2 <= n <= 11 else "·"
    return f'''  <section class="parte" id="parte-{n}">
    <span class="marca" aria-hidden="true">{marca}</span>
    <div class="rot">{rotulo(n)}</div>
    <h2>{html.escape(nome)}{selo}</h2>
{corpo}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>'''


def card_sumario(titulo):
    n, nome = num_nome(titulo)
    return f'''    <a href="#parte-{n}"><i class="fas {ICONES.get(n, 'fa-file-lines')}" aria-hidden="true"></i>
      <span><span>{rotulo(n)}</span><strong>{html.escape(nome)}</strong></span></a>'''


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
    <span class="kicker"><i class="fas fa-book" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>10 termos novos de IA para entender <span class="grad">o que mudou em 2026</span></h1>
    <p class="sub">Harness, engenharia de contexto, MCP, skills, evals, injeção de prompt, modelos de mundo e mais:
    o que cada termo quer dizer, o que aconteceu de outubro a dezembro de 2026 e onde ele aparece na saúde e nas empresas.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-list-ol" aria-hidden="true"></i> 10 termos, 2 acréscimos</span>
      <span class="chip"><i class="fas fa-newspaper" aria-hidden="true"></i> Novidades até dezembro de 2026</span>
      <span class="chip"><i class="fas fa-stethoscope" aria-hidden="true"></i> Exemplos de saúde e de empresa</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de {minutos} minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {g['publicada']}</span>
    </div>
    <p class="credito">Inspirado no artigo <a href="https://medium.com/generative-ai/8-new-ai-terms-you-should-know-to-be-ahead-of-90-of-people-b898cc0ebd1a" target="_blank" rel="noopener">8 New AI Terms You Should Know to Be Ahead of 90% of People</a>.
    Complementa o <a href="guia-completo-agentes-de-ia.html">Guia completo de agentes de IA</a>.</p>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto e imagens próprios. O artigo de partida é exclusivo para assinantes:
    só a introdução e o primeiro termo (harness) estão abertos, então os termos 2 a 8 são uma seleção minha e os
    termos 9 e 10 são acréscimos. As novidades foram conferidas nas fontes originais em 20/12/2026. Os exemplos
    de saúde usam dados inventados.</p>
  </div>

  <section id="sumario">
    <div class="sec-titulo"><span class="tag">Sumário</span></div>
    <h2>Os dez termos</h2>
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
                        css_extra=ga.CSS_GUIA + gc.CSS_COMPLETO + CSS_TERMOS) + corpo + gn.RODAPE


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
    d.text((x, 112), "10 termos", font=ImageFont.truetype(fb, 96), fill=(255, 255, 255))
    d.text((x, 228), "novos de IA", font=ImageFont.truetype(fb, 64), fill=(249, 168, 212))
    y = 330
    for linha in ["para entender o que", "mudou em 2026, com exemplos", "de saúde e de empresa."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(196, 181, 253))
    termos = ["Harness", "Contexto", "MCP", "Skills", "Raciocínio", "Evals", "Uso do PC", "Injeção",
              "Mundo", "Comércio"]
    f = ImageFont.truetype(fb, 22)
    for i, t in enumerate(termos):
        col, lin = i % 2, i // 2
        bx, by = 760 + col * 206, 110 + lin * 82
        cor = (236, 72, 153) if i >= 8 else (139, 92, 246)
        d.rounded_rectangle([bx, by, bx + 190, by + 62], radius=16, fill=(17, 24, 39), outline=cor, width=3)
        d.text((bx + 16, by + 18), f"{i + 1}. {t}", font=f, fill=(226, 232, 240))
    p = os.path.join(BASE, "assets", "og", "guia-termos-ia.jpg")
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
