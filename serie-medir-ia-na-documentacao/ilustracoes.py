"""Ilustrações próprias (SVG 200x100, fundo escuro) da série
Como medir se a IA realmente reduz o tempo de documentação sem aumentar erros ou carga de trabalho?
I[(episódio, slide)] -> svg, para os slides 1 a 6. O slide 7 usa o selo (no gerador).
"""
import importlib.util, os

_s = importlib.util.spec_from_file_location("ilustracoes_base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ilustracoes_base.py"))
_b = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_b)
svg, t, seta, caixa, doc, pessoa, robo, check, xis, lupa, linha_etapas, barras = (
    _b.svg, _b.t, _b.seta, _b.caixa, _b.doc, _b.pessoa, _b.robo, _b.check, _b.xis, _b.lupa, _b.linha_etapas, _b.barras)
OURO, OURO2, CLARO, CINZA, ESC, VERM, VERDE, AZUL, ROXO = (
    _b.OURO, _b.OURO2, _b.CLARO, _b.CINZA, _b.ESC, _b.VERM, _b.VERDE, _b.AZUL, _b.ROXO)
AMB = "#fbbf24"


def relogio(x, y, r=16, cor=OURO, ponteiro=(0, -1)):
    import math
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ESC}" stroke="{cor}" stroke-width="2"/>'
    for k in range(12):
        a = k * math.pi / 6
        s += (f'<path d="M{x + (r - 3) * math.sin(a):.1f} {y - (r - 3) * math.cos(a):.1f}L{x + (r - 1) * math.sin(a):.1f} '
              f'{y - (r - 1) * math.cos(a):.1f}" stroke="{CINZA}" stroke-width="1"/>')
    s += f'<path d="M{x} {y}L{x + r * .55 * ponteiro[0]:.1f} {y + r * .55 * ponteiro[1]:.1f}" stroke="{CLARO}" stroke-width="2" stroke-linecap="round"/>'
    s += f'<path d="M{x} {y}L{x + r * .35:.1f} {y}" stroke="{cor}" stroke-width="2" stroke-linecap="round"/>'
    return s


def tres(destaque=None):
    """As três perguntas: tempo líquido, qualidade e segurança, carga."""
    rot = [("tempo líquido", AZUL), ("qualidade e segurança", VERDE), ("carga", AMB)]
    s = ""
    for i, (r, c) in enumerate(rot):
        x = 12 + i * 62
        on = destaque in (None, i)
        cor = c if on else CINZA
        s += f'<rect x="{x}" y="22" width="52" height="46" rx="8" fill="{ESC}" stroke="{cor}" stroke-width="{2 if destaque == i else 1.3}"/>'
        if i == 0:
            s += relogio(x + 26, 45, 13, cor)
        elif i == 1:
            s += doc(x + 16, 28, "", cor, 20, 28) + (check(x + 38, 54, cor, .8) if on else "")
        else:
            s += f'<path d="M{x + 12} {52}A14 14 0 0 1 {x + 40} 52" fill="none" stroke="{cor}" stroke-width="4"/>'
            s += f'<path d="M{x + 26} 52L{x + 34} 40" stroke="{CLARO if on else CINZA}" stroke-width="2" stroke-linecap="round"/>'
        s += t(x + 26, 82, r, 6.6, CLARO if on else CINZA)
    return s


def balanca(esq, dir_, pende=0):
    """pende: -1 esquerda pesa, 1 direita pesa, 0 equilibrio."""
    dy = 7 * pende
    return (f'<path d="M100 20V82M80 86H120" stroke="{CINZA}" stroke-width="2"/>'
            f'<path d="M50 {34 - dy}L150 {34 + dy}" stroke="{CLARO}" stroke-width="2"/>'
            f'<path d="M50 {34 - dy}L38 {56 - dy}H62Z" fill="none" stroke="{AZUL}" stroke-width="1.4"/>'
            f'<path d="M150 {34 + dy}L138 {56 + dy}H162Z" fill="none" stroke="{AMB}" stroke-width="1.4"/>'
            + t(50, 68 - dy, esq, 7, CLARO) + t(150, 68 + dy, dir_, 7, CLARO))


def calendario(x, y, marca=None, w=44):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="4" fill="{ESC}" stroke="{CINZA}" stroke-width="1.2"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="4" fill="{CINZA}"/>'
    for r in range(3):
        for c in range(5):
            cx, cy = x + 6 + c * 8, y + 17 + r * 8
            cor = OURO if marca == (r, c) else "#3b4450"
            s += f'<rect x="{cx - 2.5}" y="{cy - 2.5}" width="5" height="5" rx="1" fill="{cor}"/>'
    return s


def fluxo_estudo(destaque=None):
    return linha_etapas(["linha de base", "implantação", "medida", "decisão"], destaque, y=34)


def grade_equipes(ondas):
    """stepped-wedge: linhas = equipes, colunas = períodos; ondas[i] = período em que a equipe i entra."""
    s = ""
    for i, o in enumerate(ondas):
        for p in range(5):
            cor = OURO if p >= o else "#3b4450"
            s += f'<rect x="{50 + p * 22}" y="{14 + i * 18}" width="20" height="14" rx="2" fill="{cor}"/>'
        s += t(44, 24 + i * 18, f"equipe {i + 1}", 6.5, CINZA, "end")
    s += t(105, 96, "período →", 6.5, CINZA)
    return s


def medidor(pct, rot, cor=AMB):
    import math
    a = math.pi * (1 - pct / 100)
    x, y = 100 + 34 * math.cos(a), 66 - 34 * math.sin(a)
    return (f'<path d="M66 66A34 34 0 0 1 134 66" fill="none" stroke="{ESC}" stroke-width="10"/>'
            f'<path d="M66 66A34 34 0 0 1 {x:.1f} {y:.1f}" fill="none" stroke="{cor}" stroke-width="10"/>'
            f'<path d="M100 66L{100 + 26 * math.cos(a):.1f} {66 - 26 * math.sin(a):.1f}" stroke="{CLARO}" stroke-width="2.4" stroke-linecap="round"/>'
            + t(100, 86, rot, 7.5, CINZA))


def painel(destaque=None):
    rot = [("eficiência", AZUL), ("segurança", VERM), ("qualidade", VERDE), ("carga", AMB), ("operação", ROXO), ("equidade", OURO)]
    s = ""
    for i, (r, c) in enumerate(rot):
        x, y = 14 + (i % 3) * 60, 16 + (i // 3) * 38
        on = destaque is None or i in destaque
        cor = c if on else CINZA
        s += f'<rect x="{x}" y="{y}" width="52" height="30" rx="5" fill="{ESC}" stroke="{cor}" stroke-width="{1.8 if on else 1}"/>'
        s += f'<path d="M{x + 8} {y + 21}L{x + 18} {y + 15}L{x + 27} {y + 18}L{x + 44} {y + 8}" stroke="{cor}" stroke-width="1.6" fill="none"/>'
        s += t(x + 26, y + 28, r, 5.8, CLARO if on else CINZA)
    return s


I = {}
# Ep. 1
I[1, 1] = svg(relogio(70, 50, 26) + t(118, 56, "?", 30, OURO2, peso=800) + doc(140, 28, "", CINZA, 30, 40))
I[1, 2] = svg(doc(60, 22, "nota pronta", CINZA, 34, 44) + relogio(140, 44, 20, AZUL, (.7, -.7)) + seta(100, 44, 118, 44))
I[1, 3] = svg(tres(0))
I[1, 4] = svg(tres(1))
I[1, 5] = svg(tres(2))
I[1, 6] = svg(caixa(14, 26, 80, 44, "", AZUL) + t(54, 46, "−0,91 min", 11, CLARO, peso=800) + t(54, 60, "por consulta", 7, CINZA)
              + caixa(106, 26, 80, 44, "", OURO) + t(146, 46, "−16%", 11, CLARO, peso=800) + t(146, 60, "depois de 150 dias", 7, CINZA)
              + t(100, 88, "dois estudos, duas medidas diferentes", 6.8, CINZA))
# Ep. 2
I[2, 1] = svg(caixa(20, 32, 64, 36, "com IA", AZUL) + t(100, 56, "×", 16, CINZA, peso=800) + caixa(116, 32, 64, 36, "fluxo habitual", CINZA, 7))
I[2, 2] = svg(pessoa(50, 30, CLARO) + t(50, 66, "antes", 7.5, CINZA) + seta(72, 42, 128, 42) + pessoa(150, 30, OURO2) + t(150, 66, "depois", 7.5, CINZA)
              + t(100, 86, "mesmo profissional, mesmo tipo de consulta", 6.5, CINZA))
I[2, 3] = svg(pessoa(30, 20, CLARO, .8) + pessoa(50, 20, CLARO, .8) + pessoa(70, 20, CLARO, .8) + pessoa(90, 20, CLARO, .8)
              + seta(60, 44, 40, 64, CINZA) + seta(60, 44, 150, 64, CINZA)
              + caixa(12, 66, 60, 22, "sem IA", CINZA) + caixa(120, 66, 60, 22, "com IA", AZUL)
              + '<rect x="110" y="14" width="22" height="22" rx="4" fill="#2a313b" stroke="#fbbf24" stroke-width="1.3"/>'
              + '<circle cx="116" cy="20" r="2" fill="#fbbf24"/><circle cx="126" cy="30" r="2" fill="#fbbf24"/><circle cx="121" cy="25" r="2" fill="#fbbf24"/>')
I[2, 4] = svg(grade_equipes([1, 2, 3, 4]))
I[2, 5] = svg('<path d="M20 80H180" stroke="#9aa4b1"/>'
              + "".join(f'<circle cx="{24 + k * 8}" cy="{60 - (k % 3)}" r="2" fill="#9aa4b1"/>' for k in range(10))
              + '<path d="M102 20V84" stroke="#fbbf24" stroke-dasharray="3 3"/>'
              + "".join(f'<circle cx="{110 + k * 8}" cy="{44 - (k % 3)}" r="2" fill="#2dd4bf"/>' for k in range(9))
              + t(102, 14, "implantação", 7, AMB) + t(60, 94, "antes", 7, CINZA) + t(146, 94, "depois", 7, CINZA))
I[2, 6] = svg(robo(36, 44, AZUL) + t(36, 72, "versão", 7, CINZA) + barras([(3, 4, "uso", "", OURO)], base=60, alt=30, x0=74, larg=16, gap=0)
              + relogio(124, 44, 13, CINZA) + t(124, 72, "duração", 7, CINZA) + pessoa(166, 34, AMB, .9) + t(166, 72, "complexidade", 7, CINZA))

# Ep. 3
I[3, 1] = svg(balanca("sem IA", "IA + revisão", 0))
I[3, 2] = svg(caixa(4, 36, 62, 28, "IA + revisão", AZUL, 6.8) + t(74, 55, "−", 16, CLARO, peso=800) + caixa(84, 36, 46, 28, "habitual", CINZA, 6.8)
              + t(140, 55, "=", 16, CLARO, peso=800) + caixa(150, 36, 46, 28, "líquido", OURO, 6.8))
I[3, 3] = svg(caixa(14, 34, 52, 32, "negativo", VERDE) + t(40, 80, "economia", 7, VERDE) + caixa(74, 34, 52, 32, "zero", CINZA)
              + t(100, 80, "empate", 7, CINZA) + caixa(134, 34, 52, 32, "positivo", VERM) + t(160, 80, "mais trabalho", 7, VERM))
I[3, 4] = svg(doc(30, 26, "rascunho", AZUL, 32, 42) + lupa(92, 44, 11, AMB) + t(92, 82, "conferir", 7, CINZA)
              + doc(138, 26, "corrigir", OURO, 32, 42) + f'<path d="M144 46H164" stroke="{VERM}" stroke-width="2"/>')
I[3, 5] = svg(doc(40, 24, "por nota", CINZA, 30, 40) + seta(84, 44, 110, 44) + pessoa(140, 28, CLARO, 1) + doc(158, 36, "", CINZA, 16, 22)
              + t(150, 76, "por consulta", 7, CINZA))
I[3, 6] = svg('<path d="M30 80H170" stroke="#9aa4b1"/><path d="M30 44H170" stroke="#2dd4bf" stroke-dasharray="4 3"/>'
              + t(30, 22, "economia mínima combinada antes", 6.8, OURO2, "start") + '<rect x="70" y="52" width="26" height="28" rx="3" fill="#60a5fa"/><rect x="116" y="30" width="26" height="50" rx="3" fill="#2dd4bf"/>'
              + xis(83, 66, VERM, .6) + check(129, 60, VERDE, .6) + t(83, 90, "não basta", 6.5, CINZA) + t(129, 90, "relevante", 6.5, CINZA))
# Ep. 4
I[4, 1] = svg('<rect x="40" y="16" width="120" height="70" rx="6" fill="#2a313b" stroke="#9aa4b1" stroke-width="1.3"/>'
              + "".join(f'<rect x="{50 + (k % 3) * 36}" y="{26 + (k // 3) * 30}" width="30" height="22" rx="3" fill="#0b0e14" stroke="#2dd4bf" stroke-width="1"/>'
                        + t(65 + (k % 3) * 36, 41 + (k // 3) * 30, str(k + 1), 10, OURO2, peso=700) for k in range(6)))
I[4, 2] = svg(doc(40, 24, "por nota", CINZA, 30, 40) + '<rect x="110" y="22" width="60" height="44" rx="4" fill="#2a313b" stroke="#60a5fa" stroke-width="1.3"/>'
              + relogio(140, 44, 12, AZUL) + t(140, 80, "tempo no prontuário", 7, CINZA))
I[4, 3] = svg(doc(50, 24, "", AZUL, 34, 44) + f'<path d="M58 46H78M58 52H74" stroke="{VERM}" stroke-width="2"/>'
              + f'<path d="M110 60L140 30L148 38L118 68L108 70Z" fill="{AMB}"/>' + relogio(164, 66, 10, CINZA))
I[4, 4] = svg('<circle cx="70" cy="46" r="22" fill="#2a313b"/><circle cx="80" cy="40" r="20" fill="#0b0e14"/>'
              + "".join(f'<circle cx="{120 + k * 14}" cy="{28 + (k % 2) * 10}" r="1.6" fill="#f1f5f4"/>' for k in range(4))
              + '<rect x="110" y="52" width="60" height="30" rx="3" fill="#2a313b" stroke="#fbbf24" stroke-width="1.3"/>' + t(140, 72, "22h", 10, AMB, peso=700))
I[4, 5] = svg(calendario(30, 30, (0, 1)) + seta(82, 50, 112, 50) + doc(124, 28, "", VERDE, 28, 38) + check(160, 64, VERDE, .9)
              + t(100, 88, "nota fechada em 24 ou 48 horas", 6.8, CINZA))
I[4, 6] = svg(relogio(50, 46, 20, CINZA) + t(50, 80, "duração", 7, CINZA)
              + "".join(pessoa(110 + k * 16, 34, CLARO if k < 3 else OURO2, .8) for k in range(4)) + t(134, 80, "volume de consultas", 7, CINZA))

# Ep. 5
I[5, 1] = svg(caixa(16, 30, 76, 44, "", AZUL) + t(54, 48, "piloto", 8, CLARO, peso=700) + t(54, 62, "100 clínicos", 7, CINZA)
              + caixa(108, 30, 76, 44, "", OURO) + t(146, 48, "série temporal", 8, CLARO, peso=700) + t(146, 62, "220 clínicos", 7, CINZA))
I[5, 2] = svg(barras([(6.2, 7, "antes", "6,2 min", CINZA), (5.3, 7, "depois", "5,3 min", AZUL)], base=74, alt=50, x0=60, larg=30, gap=24)
              + t(100, 97, "tempo nas notas por consulta", 6.5, CINZA))
I[5, 3] = svg(barras([(38.2, 45, "antes", "38,2", CINZA), (39.8, 45, "depois", "39,8", AMB)], base=72, alt=46, x0=36, larg=26, gap=16)
              + t(58, 96, "min fora do horário", 6.2, CINZA) + doc(140, 26, "", CINZA, 22, 30) + doc(160, 20, "", AMB, 26, 40) + t(160, 96, "nota mais longa", 6.2, CINZA))
I[5, 4] = svg(barras([(7, 20, "início", "−7%", AZUL), (16, 20, "dia 150", "−16%", OURO)], base=74, alt=50, x0=60, larg=30, gap=26)
              + t(100, 97, "tempo de escrita", 6.5, CINZA))
I[5, 5] = svg('<circle cx="60" cy="44" r="18" fill="#2a313b"/><circle cx="68" cy="38" r="16" fill="#0b0e14"/>'
              + barras([(0.5, 20, "início", "0%", CINZA), (19, 20, "dia 150", "−19%", OURO)], base=80, alt=50, x0=104, larg=26, gap=18)
              + t(60, 80, "trabalho noturno", 7, CINZA))
I[5, 6] = svg(calendario(24, 30, (0, 0)) + t(46, 82, "semanas", 7, VERM) + seta(76, 50, 112, 50) + calendario(124, 30, (2, 4), 52) + t(150, 82, "meses", 7, VERDE))

# Ep. 6
I[6, 1] = svg(doc(40, 24, "", CINZA, 36, 46) + lupa(120, 46, 18, OURO) + xis(150, 28, VERM, .8))
I[6, 2] = svg(pessoa(60, 30, CLARO) + '<rect x="50" y="26" width="20" height="6" rx="2" fill="#0b0e14" stroke="#fbbf24"/>' + t(60, 66, "avaliador cego", 7, CINZA)
              + doc(120, 26, "", CINZA, 24, 32) + doc(150, 26, "", CINZA, 24, 32) + t(150, 74, "nota A ou B?", 7, CINZA))
I[6, 3] = svg("".join(doc(16 + k * 22, 30, "", CINZA, 16, 22) for k in range(4)) + t(52, 72, "amostra aleatória", 7, CINZA)
              + doc(130, 20, "", AMB, 30, 40) + doc(138, 26, "", AMB, 30, 40) + t(150, 82, "casos complexos", 7, AMB))
I[6, 4] = svg(doc(40, 24, "", CINZA, 34, 44) + f'<rect x="46" y="38" width="22" height="4" fill="#0b0e14" stroke="{VERM}" stroke-dasharray="2 1"/>'
              + t(56, 84, "omissão", 7, VERM) + doc(124, 24, "", CINZA, 34, 44) + f'<path d="M130 48H150" stroke="{AMB}" stroke-width="3"/>' + t(140, 84, "fato inventado", 7, AMB))
I[6, 5] = svg(_b.pilula(20, 26, AZUL, "dose") + t(36, 56, "alergia", 7.5, VERM, "start", 700) + t(36, 72, "plano", 7.5, AMB, "start", 700)
              + pessoa(130, 30, CLARO, .9) + pessoa(162, 30, CINZA, .9) + seta(134, 18, 158, 18, VERM) + t(146, 70, "fala trocada", 7, VERM))
I[6, 6] = svg(caixa(14, 36, 64, 28, "provável", AMB) + seta(84, 50, 112, 50, VERM) + caixa(118, 36, 68, 28, "confirmado", VERM) + t(100, 84, "a incerteza sumiu", 7, CINZA))

# Ep. 7
I[7, 1] = svg(relogio(60, 46, 22, AZUL, (.7, -.7)) + t(100, 52, "+", 16, CINZA, peso=800) + _b.check(140, 46, VERDE, 2.2))
I[7, 2] = svg(relogio(70, 46, 24, AZUL, (.7, -.7)) + f'<path d="M120 30V66" stroke="{VERDE}" stroke-width="4"/><path d="M110 56L120 70L130 56" fill="none" stroke="{VERDE}" stroke-width="4"/>'
              + t(150, 52, "menos", 8, CLARO, "start", 700) + t(150, 64, "tempo", 8, CLARO, "start", 700))
I[7, 3] = svg(barras([(9, 20, "convencional", "9", CINZA), (19, 20, "com IA", "19", VERM)], base=80, alt=56, x0=54, larg=34, gap=26)
              + t(100, 96, "erros médicos (segundo o resumo)", 6.5, CINZA))
I[7, 4] = svg(t(60, 52, "★★★★★", 12, AMB, peso=700) + t(60, 72, "satisfação", 7, CINZA) + t(108, 54, "≠", 16, CINZA, peso=800)
              + lupa(146, 42, 12, VERM) + t(152, 80, "erro que passou", 7, VERM))
I[7, 5] = svg("".join(f'<rect x="{30 + (k % 20) * 7}" y="{20 + (k // 20) * 11}" width="5" height="8" rx="1" fill="{VERM if k in (27, 71) else "#3b4450"}"/>' for k in range(100))
              + t(100, 86, "erros graves por 100 notas", 7.5, CLARO) + t(100, 96, "(exemplo)", 6, CINZA))
I[7, 6] = svg(caixa(16, 30, 72, 40, "", CINZA) + t(52, 48, "habitual", 8, CLARO, peso=700) + xis(52, 60, AMB, .7)
              + t(100, 54, "×", 14, CINZA, peso=800) + caixa(112, 30, 72, 40, "", AZUL) + t(148, 48, "com IA", 8, CLARO, peso=700) + xis(142, 60, VERM, .7) + xis(156, 60, VERM, .7))

# Ep. 8
I[8, 1] = svg(balanca("escrever", "conferir", 0) + t(100, 96, "trocar uma carga pela outra", 6.5, CINZA))
I[8, 2] = svg("".join(f'<rect x="{18 + k * 24}" y="{80 - h}" width="18" height="{h}" rx="3" fill="{c}"/>'
                      for k, (h, c) in enumerate([(46, AZUL), (38, AZUL), (30, AMB), (40, AMB), (26, VERM), (20, VERM), (34, ROXO)]))
              + '<path d="M12 80H188" stroke="#9aa4b1"/>' + t(100, 94, "esforço, tempo, frustração, revisão, fadiga...", 6.2, CINZA))
I[8, 3] = svg(medidor(62, "NASA-TLX") + doc(150, 30, "", CINZA, 24, 32) + t(162, 76, "entrevista", 6.5, CINZA) + doc(26, 30, "", CINZA, 24, 32) + t(38, 76, "usabilidade", 6.5, CINZA))
I[8, 4] = svg('<g transform="translate(-45 0)">' + medidor(70, "antes", CINZA) + '</g><g transform="translate(45 0)">' + medidor(45, "com IA", VERDE) + '</g>'
              + t(100, 98, "21 estudos: menos carga e esgotamento", 6.5, CINZA))
I[8, 5] = svg(pessoa(40, 30, OURO2, .9) + t(40, 72, "voluntários", 7, CINZA) + calendario(80, 28, (0, 2)) + t(102, 80, "até ~6 meses", 7, CINZA)
              + t(160, 52, "poucos", 9, AMB, peso=700) + t(160, 64, "estudos", 7, CINZA))
I[8, 6] = svg(lupa(60, 42, 14, CINZA) + t(60, 82, "peso de conferir", 7, CINZA) + robo(140, 44, CINZA) + t(140, 82, "viés de automação", 7, CINZA)
              + t(100, 24, "?", 18, AMB, peso=800))

# Ep. 9
I[9, 1] = svg(doc(40, 22, "regras", OURO, 34, 44) + seta(86, 44, 112, 44)
              + calendario(124, 24) + t(146, 80, "antes do início", 7, CINZA))
I[9, 2] = svg(_b.check(40, 34, VERDE) + t(52, 37, "menos tempo líquido", 7.5, CLARO, "start") + _b.check(40, 58, VERDE) + t(52, 61, "sem piora em erros graves", 7.5, CLARO, "start"))
I[9, 3] = svg(_b.check(40, 34, VERDE) + t(52, 37, "carga igual ou menor", 7.5, CLARO, "start") + _b.check(40, 58, VERDE) + t(52, 61, "conversa com o paciente preservada", 7.5, CLARO, "start"))
I[9, 4] = svg("".join(caixa(6 + k * 48, 34, 44, 30, r, OURO, 5.6) for k, r in enumerate(["idioma", "especialidade", "idade", "complexidade"])))
I[9, 5] = svg('<path d="M20 80L60 76L90 70L120 56L150 36L180 22" stroke="#f43f5e" stroke-width="2.4" fill="none"/>'
              + '<path d="M20 50H180" stroke="#fbbf24" stroke-dasharray="4 3"/>' + t(178, 46, "limite", 7, AMB, "end") + t(60, 94, "erros, omissões, revisão", 7, CINZA))
I[9, 6] = svg(caixa(6, 36, 52, 26, "pausar", VERM, 7) + seta(60, 49, 72, 49) + caixa(74, 36, 52, 26, "achar a causa", AMB, 6.4)
              + seta(128, 49, 140, 49) + caixa(142, 36, 52, 26, "fluxo manual", OURO, 6.4))
# Ep. 10
I[10, 1] = svg(painel())
I[10, 2] = svg(painel({0, 1}))
I[10, 3] = svg(painel({2, 3}))
I[10, 4] = svg(painel({4, 5}))
I[10, 5] = svg(caixa(14, 28, 80, 44, "", VERDE) + t(54, 46, "tempo total", 8, CLARO, peso=700) + t(54, 62, "cai", 9, VERDE, peso=800)
              + caixa(106, 28, 80, 44, "", AMB) + t(146, 46, "erros e carga", 8, CLARO, peso=700) + t(146, 62, "não sobem", 9, AMB, peso=800)
              + t(100, 90, "as duas coisas juntas", 6.8, CINZA))
I[10, 6] = svg(fluxo_estudo(None) + t(100, 22, "piloto controlado", 8, OURO2, peso=700))
