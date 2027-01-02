"""Ilustrações próprias em SVG para cada slide da série Primeira tarefa da IA na clínica.

Cada função devolve o conteúdo de um <svg viewBox="0 0 200 100">, para fundo escuro.
ILUS[(episódio, slide)] -> svg. O slide 7 de cada episódio usa o selo de checklist (no gerador).
"""
OURO, OURO2, CLARO, CINZA, ESC, VERM, VERDE, AZUL, ROXO = (
    "#2dd4bf", "#5eead4", "#f1f5f4", "#9aa4b1", "#2a313b", "#f43f5e", "#10b981", "#60a5fa", "#a78bfa")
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


