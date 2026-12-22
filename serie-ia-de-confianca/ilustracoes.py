"""Ilustrações próprias em SVG para cada slide da série IA de confiança.

Cada função devolve o conteúdo de um <svg viewBox="0 0 200 100">, para fundo escuro.
ILUS[(episódio, slide)] -> svg. O slide 7 de cada episódio usa a pepita (no gerador).
"""
OURO, OURO2, CLARO, CINZA, ESC, VERM, VERDE, AZUL, ROXO = (
    "#f59e0b", "#fbbf24", "#f4f1ea", "#9aa4b1", "#2a313b", "#f43f5e", "#10b981", "#60a5fa", "#a78bfa")
F = "font-family=\"Inter,DejaVu Sans,sans-serif\""


def svg(corpo):
    return (f'<svg class="ilus" viewBox="0 0 200 100" role="img" aria-hidden="true" '
            f'xmlns="http://www.w3.org/2000/svg">{corpo}</svg>')


def t(x, y, s, tam=8, cor=CLARO, anc="middle", peso=500):
    return f'<text x="{x}" y="{y}" {F} font-size="{tam}" font-weight="{peso}" fill="{cor}" text-anchor="{anc}">{s}</text>'


def seta(x1, y1, x2, y2, cor=CINZA):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 5 * math.cos(a - .5), y2 - 5 * math.sin(a - .5))
    p2 = (x2 - 5 * math.cos(a + .5), y2 - 5 * math.sin(a + .5))
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{cor}" stroke-width="1.6" fill="none"/>'
            f'<path d="M{x2} {y2}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}Z" fill="{cor}"/>')


def caixa(x, y, w, h, rot="", cor=OURO, tam=7.5, fundo=ESC):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fundo}" stroke="{cor}" stroke-width="1.3"/>'
            + (t(x + w / 2, y + h / 2 + tam / 3, rot, tam) if rot else ""))


def doc(x, y, rot="", cor=CINZA, w=30, h=38):
    linhas = "".join(f'<path d="M{x + 5} {y + 12 + 6 * i}H{x + w - 6}" stroke="{cor}" stroke-width="1.2" opacity=".7"/>'
                     for i in range(4))
    return (f'<path d="M{x} {y}H{x + w - 8}L{x + w} {y + 8}V{y + h}H{x}Z" fill="{ESC}" stroke="{cor}" stroke-width="1.3"/>'
            f'<path d="M{x + w - 8} {y}V{y + 8}H{x + w}" fill="none" stroke="{cor}" stroke-width="1.3"/>{linhas}'
            + (t(x + w / 2, y + h + 10, rot, 7, CINZA) if rot else ""))


def pessoa(x, y, cor=CLARO, e=1):
    return (f'<circle cx="{x}" cy="{y}" r="{5 * e}" fill="{cor}"/>'
            f'<path d="M{x - 9 * e} {y + 19 * e}Q{x} {y + 3 * e} {x + 9 * e} {y + 19 * e}Z" fill="{cor}"/>')


def robo(x, y, cor=AZUL, e=1):
    return (f'<rect x="{x - 11 * e}" y="{y - 9 * e}" width="{22 * e}" height="{18 * e}" rx="{4 * e}" fill="{ESC}" stroke="{cor}" stroke-width="1.4"/>'
            f'<circle cx="{x - 5 * e}" cy="{y}" r="{2.2 * e}" fill="{cor}"/><circle cx="{x + 5 * e}" cy="{y}" r="{2.2 * e}" fill="{cor}"/>'
            f'<path d="M{x} {y - 9 * e}V{y - 14 * e}" stroke="{cor}" stroke-width="1.4"/><circle cx="{x}" cy="{y - 15 * e}" r="{1.8 * e}" fill="{cor}"/>')


def check(x, y, cor=VERDE, e=1):
    return (f'<circle cx="{x}" cy="{y}" r="{7 * e}" fill="{cor}"/>'
            f'<path d="M{x - 3.5 * e} {y}L{x - 1 * e} {y + 3 * e}L{x + 4 * e} {y - 3 * e}" stroke="#0b0e14" stroke-width="{1.8 * e}" fill="none"/>')


def xis(x, y, cor=VERM, e=1):
    return (f'<circle cx="{x}" cy="{y}" r="{7 * e}" fill="{cor}"/>'
            f'<path d="M{x - 3 * e} {y - 3 * e}L{x + 3 * e} {y + 3 * e}M{x + 3 * e} {y - 3 * e}L{x - 3 * e} {y + 3 * e}" stroke="#0b0e14" stroke-width="{1.8 * e}"/>')


def lupa(x, y, r=12, cor=OURO):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{cor}" stroke-width="2.4"/>'
            f'<path d="M{x + r * .7} {y + r * .7}L{x + r * 1.5} {y + r * 1.5}" stroke="{cor}" stroke-width="3.4" stroke-linecap="round"/>')


def pepita(x, y, r=9):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OURO2}" stroke="#b45309" stroke-width="1.5"/>'
            f'<path d="M{x - r * .45} {y + r * .05}l{r * .25} {-r * .3}l{r * .35} {r * .07}l{r * .17} {r * .3}l{-r * .2} {r * .3}l{-r * .37} {r * .03}z" fill="#fde68a"/>')


def cilindro(x, y, w=30, h=34, cor=ROXO):
    return (f'<path d="M{x} {y}V{y + h}A{w / 2} 5 0 0 0 {x + w} {y + h}V{y}" fill="{ESC}" stroke="{cor}" stroke-width="1.3"/>'
            f'<ellipse cx="{x + w / 2}" cy="{y}" rx="{w / 2}" ry="5" fill="{ESC}" stroke="{cor}" stroke-width="1.3"/>'
            f'<path d="M{x} {y + h / 2}A{w / 2} 5 0 0 0 {x + w} {y + h / 2}" fill="none" stroke="{cor}" stroke-width="1" opacity=".6"/>')


def pilula(x, y, cor=AZUL, rot=None):
    return (f'<rect x="{x}" y="{y}" width="22" height="9" rx="4.5" fill="{cor}"/>'
            f'<rect x="{x + 11}" y="{y}" width="11" height="9" rx="4.5" fill="{CLARO}" opacity=".85"/>'
            + (t(x + 30, y + 7, rot, 7, CINZA, "start") if rot else ""))


def barras(vals, base=86, alt=60, x0=40, larg=34, gap=30):
    """vals: [(valor, máximo, rótulo embaixo, rótulo em cima, cor)]"""
    s = f'<path d="M{x0 - 10} {base}H{x0 + len(vals) * (larg + gap) - gap + 10}" stroke="{CINZA}" stroke-width="1"/>'
    for i, (v, mx, emb, cima, cor) in enumerate(vals):
        h = max(alt * v / mx, 1.5)
        x = x0 + i * (larg + gap)
        s += f'<rect x="{x}" y="{base - h}" width="{larg}" height="{h}" rx="3" fill="{cor}"/>'
        s += t(x + larg / 2, base - h - 4, cima, 10, CLARO, peso=700) + t(x + larg / 2, base + 10, emb, 7.5, CINZA)
    return s


def anel(pct, cor=OURO, rot=""):
    import math
    r, cx, cy = 30, 100, 50
    a = 2 * math.pi * pct / 100
    x, y = cx + r * math.sin(a), cy - r * math.cos(a)
    grande = 1 if pct > 50 else 0
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ESC}" stroke-width="10"/>'
            f'<path d="M{cx} {cy - r}A{r} {r} 0 {grande} 1 {x:.1f} {y:.1f}" fill="none" stroke="{cor}" stroke-width="10"/>'
            + t(cx, cy + 5, f"{pct}%".replace(".", ","), 15, CLARO, peso=700) + (t(cx, 96, rot, 7.5, CINZA) if rot else ""))


def barra_h(pct, cor, rot, y=44):
    return (f'<rect x="20" y="{y}" width="160" height="14" rx="7" fill="{ESC}"/>'
            f'<rect x="20" y="{y}" width="{160 * pct / 100}" height="14" rx="7" fill="{cor}"/>'
            + t(100, y - 8, rot, 8, CLARO) + t(20 + 160 * pct / 100 - 4, y + 10, f"mais de {pct}%", 7.5, "#0b0e14", "end", 700))


def linha_etapas(rotulos, destaque=None, y=40, cores=None):
    n = len(rotulos)
    w, gap = 30, (200 - 20 - 30 * n) / (n - 1)
    s = ""
    for i, r in enumerate(rotulos):
        x = 10 + i * (w + gap)
        cor = (cores[i] if cores else (OURO if destaque in (None, i) else CINZA))
        fundo = OURO if destaque == i else ESC
        s += f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="5" fill="{fundo}" stroke="{cor}" stroke-width="1.2"/>'
        s += t(x + w / 2, y + 34, r, 6.8, CLARO if destaque in (None, i) else CINZA)
        if i < n - 1:
            s += seta(x + w + 1, y + 10, x + w + gap - 1, y + 10)
    return s


# ---------- ilustração de cada slide ----------
I = {}

# Ep. 1
I[1, 1] = svg('<path d="M10 80C40 80 45 18 70 22S95 82 120 76" fill="none" stroke="#9aa4b1" stroke-width="2" stroke-dasharray="4 4"/>'
              + t(58, 14, "hype", 8, CINZA) + '<path d="M10 88C70 84 120 60 190 20" fill="none" stroke="#f59e0b" stroke-width="3.5"/>'
              + t(160, 68, "transformação", 8, OURO2, peso=700))
I[1, 2] = svg(barras([(55, 78, "2023", "55%", CINZA), (78, 78, "2024", "78%", OURO)], base=78, alt=52, x0=55, larg=34, gap=24)
              + t(100, 99, "organizações que usam IA", 7, CINZA))
I[1, 3] = svg(barras([(20, 20, "2022", "US$ 20", CINZA), (0.07, 20, "2024", "US$ 0,07", OURO)], x0=55, larg=34, gap=24)
              + t(160, 50, "280×", 14, OURO2, peso=800) + t(160, 60, "mais barato", 7, CINZA))
I[1, 4] = svg(barras([(6, 223, "2015", "6", CINZA), (223, 223, "2023", "223", OURO)], x0=48, larg=34, gap=24)
              + '<rect x="148" y="34" width="34" height="40" rx="6" fill="#2a313b" stroke="#f59e0b" stroke-width="1.3"/>'
              + '<path d="M165 44V64M155 54H175" stroke="#f59e0b" stroke-width="3"/>' + t(165, 86, "dispositivos", 7, CINZA))
I[1, 5] = svg(barras([(149, 233, "2023", "149", CINZA), (233, 233, "2024", "233", VERM)], x0=48, larg=34, gap=24)
              + '<path d="M165 30L184 64H146Z" fill="none" stroke="#f43f5e" stroke-width="2"/>' + t(165, 58, "!", 16, VERM, peso=800)
              + t(165, 78, "+56,4%", 9, VERM, peso=700))
I[1, 6] = svg("".join(caixa(4 + i * 39, 38, 34, 22, r, c, 6.2) + (seta(38 + i * 39, 49, 43 + i * 39, 49) if i < 4 else "")
                      for i, (r, c) in enumerate([("Propósito", AZUL), ("Dados", ROXO), ("Modelo", "#ec4899"),
                                                  ("Regras", OURO), ("Valor", VERDE)]))
              + pessoa(100, 70, CINZA, .7) + t(100, 98, "uma pessoa responde pelo resultado", 7, CINZA))

# Ep. 2
I[2, 1] = svg('<circle cx="100" cy="50" r="38" fill="none" stroke="#2a313b" stroke-width="8"/>'
              '<circle cx="100" cy="50" r="24" fill="none" stroke="#9aa4b1" stroke-width="6"/>'
              '<circle cx="100" cy="50" r="10" fill="#f59e0b"/>' + seta(170, 14, 108, 46, OURO2))
I[2, 2] = svg("".join(caixa(10 + i * 64, 26, 52, 46, "", c) + t(36 + i * 64, 44, str(i + 1), 13, c, peso=800)
                      + t(36 + i * 64, 62, r, 7.5) for i, (r, c) in enumerate([("Tarefa", AZUL), ("Quem usa", ROXO), ("Medida", OURO)])))
I[2, 3] = svg(doc(30, 22, "prontuário", AZUL) + doc(140, 22, "conta", OURO)
              + t(100, 50, "≠", 30, VERM, peso=800) + t(100, 92, "a diferença vira glosa", 7.5, CINZA))
I[2, 4] = svg(caixa(14, 30, 80, 40, "", CINZA) + t(54, 46, "vezes que", 7.5, CINZA) + t(54, 57, "usamos IA", 7.5, CINZA)
              + xis(90, 30) + caixa(108, 30, 80, 40, "", VERDE) + t(148, 46, "glosas", 8) + t(148, 57, "evitadas", 8) + check(184, 30))
I[2, 5] = svg(t(45, 16, "em casa", 7.5, CINZA) + t(155, 16, "internação", 7.5, CINZA)
              + pilula(26, 24, AZUL) + pilula(26, 42, ROXO) + pilula(26, 60, OURO)
              + pilula(136, 24, AZUL) + pilula(136, 42, ROXO) + '<rect x="136" y="60" width="22" height="9" rx="4.5" fill="none" stroke="#f43f5e" stroke-dasharray="3 2"/>'
              + check(100, 28, VERDE, .8) + check(100, 46, VERDE, .8) + xis(100, 64, VERM, .8) + t(100, 90, "farmacêutico revisa a diferença", 7.5, CINZA))
I[2, 6] = svg('<rect x="22" y="24" width="64" height="48" rx="4" fill="#2a313b" stroke="#10b981" stroke-width="1.3"/>'
              + "".join(f'<path d="M22 {36 + 12 * i}H86" stroke="#10b981" stroke-width=".8"/>' for i in range(3))
              + '<path d="M44 24V72M64 24V72" stroke="#10b981" stroke-width=".8"/>' + check(86, 24)
              + robo(140, 50, CINZA, 1.4) + xis(160, 30) + t(54, 88, "planilha resolve", 7.5, CINZA) + t(140, 88, "IA sobra", 7.5, CINZA))

# Ep. 3
I[3, 1] = svg('<path d="M78 34H122L116 86H84Z" fill="#2a313b" stroke="#9aa4b1" stroke-width="1.6"/>'
              '<path d="M72 34H128M92 34V28H108V34" stroke="#9aa4b1" stroke-width="1.6" fill="none"/>'
              '<path d="M92 46V76M100 46V76M108 46V76" stroke="#9aa4b1" stroke-width="1.2"/>'
              + "".join(f'<path d="M{x} {y - 6}V{y + 6}M{x - 6} {y}H{x + 6}" stroke="{OURO2}" stroke-width="1.8"/>'
                        for x, y in [(60, 30), (140, 24), (150, 60), (54, 66)]))
I[3, 2] = svg("".join(f'<rect x="{30 + c * 36}" y="{18 + l * 16}" width="32" height="12" rx="2" fill="'
                      + (VERM if (l, c) in [(0, 2), (2, 1)] else ("none" if (l, c) in [(1, 3), (3, 0)] else ESC))
                      + f'" stroke="{CINZA}" stroke-width=".8"' + (' stroke-dasharray="2 2"' if (l, c) in [(1, 3), (3, 0)] else "") + '/>'
                      for l in range(4) for c in range(4)) + t(100, 96, "vazio, errado, velho, de outra população", 7, CINZA))
I[3, 3] = svg(anel(92, VERM, "relataram uma cascata de dados"))
I[3, 4] = svg("".join(f'<circle cx="{22 + i * 46}" cy="50" r="{3 + i * 5}" fill="{c}"/>' + (seta(28 + i * 46 + i * 5, 50, 58 + i * 46 - i * 3, 50) if i < 3 else "")
                      for i, c in enumerate([OURO, "#f97316", "#ef4444", VERM])) + t(22, 72, "pequeno", 7, CINZA) + t(160, 86, "erro grande", 7, VERM))
I[3, 5] = svg(doc(10, 22, "texto livre") + t(25, 16, "alergia", 7, OURO2) + seta(44, 40, 64, 40)
              + caixa(68, 30, 50, 20, "alergia: —", CINZA, 6.5) + seta(122, 40, 142, 40)
              + pilula(146, 36, AZUL) + t(160, 66, "sem alerta", 7.5, VERM, peso=700))
I[3, 6] = svg(lupa(60, 44, 20) + "".join(t(108, 30 + 18 * i, q, 8, CLARO, "start") for i, q in
                                         enumerate(["De onde veio?", "Quem conferiu?", "Quando atualizou?"])))

# Ep. 4
I[4, 1] = svg("".join(f'<rect x="{100 - w / 2}" y="{8 + i * 12}" width="{w}" height="8" rx="4" fill="{c}"/>'
                      for i, (w, c) in enumerate([(170, "#78716c"), (140, "#a8a29e"), (112, AZUL), (88, ROXO), (64, "#ec4899"), (44, VERDE)]))
              + pepita(100, 88, 8))
I[4, 2] = svg(linha_etapas(["Selecionar", "Limpar", "Transformar", "Minerar", "Interpretar"], destaque=3)
              + t(100, 22, "descoberta de conhecimento", 8, CINZA))
I[4, 3] = svg(linha_etapas(["Selecionar", "Limpar", "Transformar", "Minerar", "Interpretar"],
                           cores=[CINZA, AZUL, ROXO, "#ec4899", VERDE]) + t(100, 22, "nessa ordem", 8, CINZA))
I[4, 4] = svg("".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7}" fill="#57534e" stroke="#78716c"/>'
                      for x, y, r in [(40, 78, 12), (62, 70, 14), (88, 78, 15), (116, 72, 13), (142, 80, 14), (160, 70, 10),
                                      (52, 58, 9), (78, 56, 11), (104, 54, 10), (130, 58, 12), (92, 40, 9), (114, 38, 8), (70, 42, 8)])
              + pepita(150, 48, 7) + t(40, 26, "muito cascalho", 7.5, CINZA))
I[4, 5] = svg("".join(doc(16 + i * 18, 18 + i * 4, "", CINZA, 28, 34) for i in range(4))
              + '<rect x="78" y="40" width="22" height="5" fill="#f59e0b" opacity=".85"/>' + seta(112, 44, 136, 44)
              + '<path d="M150 30L158 26V62" stroke="#f43f5e" stroke-width="2" fill="none"/><path d="M158 26L176 32L158 38Z" fill="#f43f5e"/>'
              + t(160, 78, "possível reação", 7, CINZA) + t(160, 87, "adversa", 7, CINZA))
I[4, 6] = svg(pepita(70, 46, 12) + lupa(70, 46, 22) + pessoa(150, 34, CLARO) + check(166, 30, VERDE, .9)
              + t(150, 70, "especialista confere", 7.5, CINZA))

# Ep. 5
I[5, 1] = svg(doc(40, 18, "exame") + t(55, 30, "?", 14, VERM, peso=800) + '<path d="M120 26h50v30h-50z" fill="#2a313b" stroke="#9aa4b1" stroke-dasharray="3 2"/>'
              + t(145, 44, "laboratório?", 7.5, CINZA) + seta(76, 40, 114, 40))
I[5, 2] = svg('<path d="M14 50H186" stroke="#2a313b" stroke-width="3"/>'
              + "".join(f'<circle cx="{20 + i * 40}" cy="50" r="6" fill="{c}"/>' + t(20 + i * 40, 34 if i % 2 else 72, r, 7, CLARO)
                        for i, (r, c) in enumerate([("quem criou", AZUL), ("de onde", ROXO), ("licença", OURO), ("transformações", "#ec4899"), ("modelo", VERDE)])))
I[5, 3] = svg(barra_h(70, VERM, "licença ausente nas plataformas") + t(100, 84, "auditoria de mais de 1.800 bases", 7.5, CINZA))
I[5, 4] = svg(barra_h(50, OURO, "categoria da licença errada") + t(100, 84, "mesma auditoria", 7.5, CINZA))
I[5, 5] = svg(cilindro(40, 26) + t(55, 80, "\"pública\"", 7.5, CINZA)
              + '<rect x="120" y="44" width="30" height="24" rx="3" fill="#2a313b" stroke="#f43f5e" stroke-width="1.5"/>'
              '<path d="M126 44V36A9 9 0 0 1 144 36" fill="none" stroke="#f43f5e" stroke-width="2"/>'
              + t(135, 80, "sem anonimizar", 7.5, VERM))
I[5, 6] = svg('<rect x="50" y="10" width="100" height="82" rx="6" fill="#2a313b" stroke="#f59e0b" stroke-width="1.3"/>'
              + "".join(t(62, 26 + 14 * i, r, 7.5, CLARO, "start") + check(140, 23 + 14 * i, VERDE, .6)
                        for i, r in enumerate(["Origem", "Data", "Licença", "População", "Tratamento"])))

# Ep. 6
I[6, 1] = svg(robo(70, 50, CINZA, 1.6) + '<rect x="112" y="24" width="10" height="56" rx="2" fill="#f43f5e"/>'
              + t(150, 44, "caso fora", 7.5, CINZA) + t(150, 54, "do roteiro", 7.5, CINZA) + t(70, 20, "!", 18, VERM, peso=800))
I[6, 2] = svg('<path d="M20 26h60v30H44l-10 9v-9H20z" fill="#2a313b" stroke="#9aa4b1"/>' + t(50, 38, "1 · 2 · 3", 8, CINZA)
              + t(50, 50, "menu fixo", 7, CINZA) + '<circle cx="140" cy="42" r="16" fill="none" stroke="#9aa4b1" stroke-width="5" stroke-dasharray="6 4"/>'
              + t(140, 70, "cliques fixos", 7, CINZA) + xis(78, 72) + xis(158, 26))
I[6, 3] = svg('<circle cx="100" cy="50" r="30" fill="none" stroke="#2a313b" stroke-width="2"/>'
              + "".join(t(100 + 40 * dx, 50 + 36 * dy + 3, r, 7.5, OURO2, peso=600)
                        for r, dx, dy in [("entender", 0, -1), ("planejar", 1.05, 0), ("agir", 0, 1), ("conferir", -1.05, 0)])
              + seta(122, 28, 128, 36, OURO) + seta(122, 72, 114, 78, OURO) + seta(78, 72, 72, 64, OURO) + seta(78, 28, 86, 22, OURO)
              + robo(100, 52, OURO, .9))
I[6, 4] = svg(doc(8, 14, "", AZUL, 26, 32) + t(48, 12, "prontuário", 7, CINZA) + doc(8, 56, "", OURO, 26, 32) + t(21, 98, "conta", 7, CINZA)
              + seta(38, 32, 70, 44) + seta(38, 72, 70, 58) + robo(90, 52, OURO, 1.1) + seta(108, 52, 132, 52)
              + '<path d="M140 32L146 28V72" stroke="#f43f5e" stroke-width="2" fill="none"/><path d="M146 28L166 34L146 40Z" fill="#f43f5e"/>'
              + t(160, 86, "divergência", 7.5, VERM) + t(160, 95, "com evidência", 7, CINZA))
I[6, 5] = svg(pilula(10, 26, AZUL) + pilula(10, 44, ROXO) + pilula(10, 62, OURO) + seta(40, 48, 64, 48)
              + robo(84, 48, OURO, 1) + seta(102, 48, 124, 48)
              + "".join(check(136, 28 + 18 * i, c, .7) + t(148, 31 + 18 * i, r, 7, CLARO, "start")
                        for i, (r, c) in enumerate([("dose", VERDE), ("via", VERDE), ("omissão", VERM)])))
I[6, 6] = svg('<path d="M40 14L72 24V52C72 72 56 84 40 90C24 84 8 72 8 52V24Z" fill="#2a313b" stroke="#f59e0b" stroke-width="2"/>'
              + robo(40, 52, OURO, .9) + "".join(t(88, 24 + 18 * i, r, 7.5, CLARO, "start") + (check(184, 21 + 18 * i, VERDE, .6) if ok else xis(184, 21 + 18 * i, VERM, .6))
                                                  for i, (r, ok) in enumerate([("lê os dados", 1), ("sugere ajustes", 1), ("altera sozinho", 0), ("pessoa aprova", 1)])))

# Ep. 7
I[7, 1] = svg('<rect x="30" y="28" width="140" height="44" rx="8" fill="none" stroke="#9aa4b1" stroke-dasharray="5 4"/>'
              + t(88, 60, "até 30%", 24, CLARO, peso=800) + t(158, 62, "?", 28, OURO2, peso=800))
I[7, 2] = svg(barras([(30, 30, "melhor caso", "?", CINZA), (18, 30, "média", "?", CINZA), (26, 30, "um cliente", "?", CINZA)], x0=30, larg=36, gap=21))
I[7, 3] = svg("".join("".join(pessoa(22 + g * 62 + k * 12, 34, c, .55) for k in range(3)) + t(34 + g * 62, 70, r, 7.5, c)
                      for g, (r, c) in enumerate([("ferramenta A", VERDE), ("ferramenta B", OURO), ("controle", CINZA)]))
              + t(100, 92, "238 médicos sorteados", 7.5, CINZA))
I[7, 4] = svg(barras([(9.5, 9.5, "ferramenta A", "9,5%", VERDE), (1.7, 9.5, "ferramenta B", "1,7%", OURO)], x0=48, larg=40, gap=26)
              + t(170, 30, "menos tempo", 6.5, CINZA) + t(170, 39, "documentando", 6.5, CINZA))
I[7, 5] = svg('<rect x="20" y="20" width="90" height="60" rx="8" fill="none" stroke="#9aa4b1" stroke-width="1.3"/>' + t(65, 54, "o que foi medido", 7.5, CINZA)
              + '<circle cx="150" cy="44" r="18" fill="#2a313b" stroke="#f43f5e" stroke-width="1.6"/><path d="M150 32V44L158 50" stroke="#f43f5e" stroke-width="2" fill="none"/>'
              + t(150, 80, "tempo de corrigir", 7.5, VERM) + t(150, 89, "o rascunho", 7.5, VERM))
I[7, 6] = svg("".join(caixa(12 + (i % 2) * 90, 14 + (i // 2) * 40, 86, 32, r, c, 6.6)
                      for i, (r, c) in enumerate([("Quem mediu?", AZUL), ("Comparado com o quê?", ROXO),
                                                  ("Quantos e por quanto?", OURO), ("O que ficou de fora?", VERM)])))

# Ep. 8
I[8, 1] = svg("".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#a78bfa"/>' for x, y in [(60, 30), (60, 70), (90, 20), (90, 50), (90, 80), (120, 35), (120, 65)])
              + "".join(f'<path d="M{a} {b}L{c} {d}" stroke="#a78bfa" stroke-width=".8" opacity=".6"/>'
                        for a, b, c, d in [(60, 30, 90, 20), (60, 30, 90, 50), (60, 70, 90, 50), (60, 70, 90, 80), (90, 20, 120, 35), (90, 50, 120, 35), (90, 50, 120, 65), (90, 80, 120, 65)])
              + lupa(140, 44, 18))
I[8, 2] = svg("".join(f'<rect x="60" y="{12 + i * 16}" width="{max(130 * v / 13.79, 2)}" height="10" rx="3" fill="{OURO if i == 4 else CINZA}"/>'
                      + t(56, 20 + i * 16, r, 7, CLARO if i == 4 else CINZA, "end")
                      for i, (r, v) in enumerate([("Empresas", 13.79), ("Infraestrutura", 5.79), ("Serv. públicos", 1.76), ("Formação", 1.15), ("Governança", .103)]))
              + t(150, 96, "R$ 23 bi, 2024 a 2028", 7, CINZA))
I[8, 3] = svg(anel(0.45, OURO, "") + t(100, 96, "governança: R$ 103 mi do total", 7.5, CINZA)
              + '<circle cx="100" cy="20" r="3" fill="#f59e0b"/>')
I[8, 4] = svg('<path d="M50 34L100 14L150 34Z" fill="#2a313b" stroke="#f59e0b" stroke-width="1.6"/>'
              + "".join(f'<rect x="{60 + i * 22}" y="38" width="8" height="34" fill="#2a313b" stroke="#f59e0b"/>' for i in range(4))
              + '<rect x="46" y="74" width="108" height="6" fill="#f59e0b"/>' + t(100, 94, "R$ 50 mi · pesquisadores da UFMG", 7.5, CINZA))
I[8, 5] = svg(robo(52, 46, ROXO, 1.4) + '<path d="M44 36L50 44L46 50" stroke="#f43f5e" stroke-width="1.6" fill="none"/>' + seta(76, 46, 102, 46)
              + doc(110, 18, "", OURO, 34, 44) + '<rect x="117" y="44" width="5" height="12" fill="#f59e0b"/><rect x="125" y="38" width="5" height="18" fill="#f59e0b"/><rect x="133" y="48" width="5" height="8" fill="#f59e0b"/>'
              + t(127, 76, "riscos e falhas", 7.5, CINZA) + t(172, 40, "análise", 7, CINZA) + t(172, 49, "técnica", 7, CINZA))
I[8, 6] = svg('<path d="M100 18V92M60 30H140" stroke="#9aa4b1" stroke-width="2"/><path d="M80 92H120" stroke="#9aa4b1" stroke-width="3"/>'
              '<path d="M60 30L46 58H74Z M140 30L126 58H154Z" fill="#2a313b" stroke="#9aa4b1"/>'
              + t(60, 70, "fornecedor", 7.5, CINZA) + t(150, 70, "análise", 7.5, OURO2) + t(150, 79, "independente", 7.5, OURO2))

# Ep. 9
I[9, 1] = svg('<rect x="24" y="18" width="80" height="62" rx="6" fill="#2a313b" stroke="#9aa4b1"/>' + t(64, 30, "chat público", 7, CINZA)
              + doc(48, 36, "", AZUL, 24, 30) + seta(110, 46, 142, 30, VERM) + doc(146, 10, "", VERM, 22, 28) + t(160, 62, "?", 16, VERM, peso=800))
I[9, 2] = svg('<rect x="70" y="42" width="60" height="44" rx="6" fill="#2a313b" stroke="#f59e0b" stroke-width="1.6"/>'
              '<path d="M80 42V32A20 20 0 0 1 120 32V42" fill="none" stroke="#f59e0b" stroke-width="2.4"/>'
              '<path d="M100 52V76M88 64H112" stroke="#f43f5e" stroke-width="4"/>' + t(160, 62, "sensível", 8, OURO2, peso=700))
I[9, 3] = svg(robo(50, 46, CINZA, 1.3) + seta(70, 46, 96, 46) + caixa(98, 34, 40, 24, "decisão", OURO, 7)
              + seta(140, 46, 160, 46) + pessoa(172, 36, CLARO, .9)
              + '<path d="M172 64C172 86 118 88 118 62" fill="none" stroke="#10b981" stroke-width="1.6" stroke-dasharray="3 2"/>' + t(145, 96, "pedido de revisão", 7, VERDE))
I[9, 4] = svg(caixa(14, 30, 50, 34, "", VERDE) + check(39, 47, VERDE, .9) + t(39, 78, "ambiente", 7, CINZA) + t(39, 87, "aprovado", 7, CINZA)
              + '<circle cx="96" cy="44" r="8" fill="none" stroke="#f59e0b" stroke-width="2.4"/><path d="M104 44H124M118 44V52M124 44V50" stroke="#f59e0b" stroke-width="2.4"/>'
              + t(108, 78, "acesso", 7, CINZA) + t(108, 87, "mínimo", 7, CINZA)
              + "".join(f'<path d="M150 {30 + 8 * i}H186" stroke="#a78bfa" stroke-width="2"/>' for i in range(5)) + t(168, 78, "registro", 7, CINZA))
I[9, 5] = svg(caixa(20, 26, 56, 46, "", CINZA) + t(48, 44, "dez", 9, CINZA) + t(48, 60, "2026", 11, CLARO, peso=700)
              + seta(84, 49, 116, 49, OURO) + caixa(124, 26, 56, 46, "", OURO) + t(152, 44, "fev", 9, OURO2) + t(152, 60, "2027", 11, CLARO, peso=700)
              + t(100, 90, "votação adiada", 7.5, CINZA))
I[9, 6] = svg("".join(check(30, 18 + 18 * i, VERDE, .7) + t(42, 21 + 18 * i, r, 7.5, CLARO, "start")
                      for i, r in enumerate(["nada identificável fora do aprovado", "revisão humana sempre", "registro de tudo", "dúvida: encarregado de dados"])))

# Ep. 10
I[10, 1] = svg(robo(46, 46, CINZA, 1.3) + '<path d="M66 40h40v16h-40z" fill="#2a313b" stroke="#9aa4b1"/>' + t(86, 51, "sugere", 7, CINZA)
               + seta(110, 48, 126, 48) + '<path d="M140 66L172 30L178 36L146 72L136 76Z" fill="#f59e0b"/>' + '<path d="M130 82C146 76 160 86 182 80" stroke="#f4f1ea" stroke-width="1.6" fill="none"/>'
               + t(158, 96, "alguém assina", 7.5, OURO2))
I[10, 2] = svg(lupa(36, 42, 14) + t(42, 84, "sabe o que procurar", 7, CINZA)
               + '<circle cx="100" cy="44" r="16" fill="none" stroke="#f59e0b" stroke-width="2"/><path d="M100 34V44L108 48" stroke="#f59e0b" stroke-width="2" fill="none"/>' + t(100, 84, "tem tempo", 7, CINZA)
               + '<rect x="150" y="28" width="28" height="32" rx="6" fill="none" stroke="#f43f5e" stroke-width="2"/><path d="M156 44H172" stroke="#f43f5e" stroke-width="3"/>' + t(164, 84, "pode recusar", 7, CINZA))
I[10, 3] = svg("".join(f'<rect x="{40 + i * 3}" y="{70 - i * 7}" width="60" height="8" rx="1" fill="#2a313b" stroke="#9aa4b1" stroke-width=".8"/>' for i in range(8))
               + '<rect x="118" y="30" width="58" height="22" rx="3" fill="none" stroke="#f43f5e" stroke-width="2" transform="rotate(-12 147 41)"/>'
               + t(147, 45, "APROVADO", 9, VERM, peso=800).replace('<text ', '<text transform="rotate(-12 147 41)" '))
I[10, 4] = svg("".join(caixa(14 + (i % 3) * 60, 18 + (i // 3) * 38, 52, 30, r, c, 7)
                       for i, (r, c) in enumerate([("Propósito", AZUL), ("Dados", ROXO), ("Proveniência", "#ec4899"),
                                                   ("LGPD", OURO), ("Responsável", VERDE), ("Monitorar", CINZA)])))
I[10, 5] = svg(pessoa(56, 34, AZUL, 1.2) + pilula(40, 64) + t(56, 92, "farmacêutico", 7.5, CINZA)
               + pessoa(144, 34, OURO, 1.2) + doc(132, 60, "", OURO, 22, 26) + t(144, 98, "faturista", 7.5, CINZA))
I[10, 6] = svg('<path d="M14 60C40 20 70 90 100 50S160 20 186 50" fill="none" stroke="#2a313b" stroke-width="3"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{OURO if i == 9 else OURO2}"/>' + t(x, y + 3, str(i + 1), 6.5, "#0b0e14", peso=700)
                         for i, (x, y) in enumerate([(14, 60), (32, 40), (50, 46), (68, 62), (86, 60), (104, 47), (122, 38), (140, 34), (160, 38), (186, 50)])))
