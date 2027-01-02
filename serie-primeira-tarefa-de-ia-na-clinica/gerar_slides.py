#!/usr/bin/env python3
"""Renderiza os 84 slides da série Primeira tarefa da IA na clínica em JPG 1080x1350.

Uso: python3 gerar_slides.py PASTA_SAIDA
Saída: PASTA_SAIDA/serie-primeira-tarefa-de-ia-na-clinica/episodio-NN/slide-0K.jpg
Mesmo texto (episodios.py) e mesmas ilustrações (ilustracoes.py) da prévia.
"""
import html, importlib.util, io, os, sys
import cairosvg
from PIL import Image, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))


def carregar(nome):
    s = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


ep, il = carregar("episodios"), carregar("ilustracoes")
W, H, M = 1080, 1350, 86
FONTES = "/usr/share/fonts/opentype/inter/"
F_TIT = ImageFont.truetype(FONTES + "Inter-ExtraBold.otf", 76)
F_CAPA = ImageFont.truetype(FONTES + "Inter-ExtraBold.otf", 92)
F_TXT = ImageFont.truetype(FONTES + "Inter-Medium.otf", 46)
F_TOPO = ImageFont.truetype(FONTES + "Inter-SemiBold.otf", 34)
E = html.escape


def quebrar(texto, fonte, larg):
    linhas, atual = [], ""
    texto = texto.replace("R$ ", "R$\u00a0").replace("US$ ", "US$\u00a0")
    for p in [w for w in texto.split(" ") if w]:
        cand = (atual + " " + p).strip()
        if fonte.getlength(cand) <= larg or not atual:
            atual = cand
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def cortar(texto, fonte, larg):
    if fonte.getlength(texto) <= larg:
        return texto
    while texto and fonte.getlength(texto + "…") > larg:
        texto = texto[:-1]
    return texto.rstrip() + "…"


def bloco_texto(linhas, x, y, tam, alt, cor, peso):
    s = ""
    for i, l in enumerate(linhas):
        s += (f'<text x="{x}" y="{y + i * alt}" font-family="Inter" font-size="{tam}" font-weight="{peso}" '
              f'fill="{cor}">{E(l)}</text>')
    return s


def ilus_em(svg_ilus, x, y, w, h):
    corpo = svg_ilus.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 200 100" preserveAspectRatio="xMidYMid meet">{corpo}</svg>'


FUNDO = ('<defs><radialGradient id="g" cx="1" cy="0" r="1.25"><stop offset="0" stop-color="#0b3b36"/>'
         '<stop offset=".55" stop-color="#141821"/><stop offset="1" stop-color="#0b0e14"/></radialGradient></defs>'
         f'<rect width="{W}" height="{H}" fill="url(#g)"/>')


def rodape():
    return (f'<text x="{M}" y="{H - 62}" font-family="Inter" font-size="32" font-weight="500" fill="#8b93a0">{E(ep.SERIE_CURTA)}</text>'
            f'<text x="{W - M}" y="{H - 62}" font-family="Inter" font-size="32" font-weight="500" fill="#8b93a0" text-anchor="end">Serufo · serufo.github.io</text>')


def topo(esq, dir_):
    dir_ = cortar(dir_, F_TOPO, W - 2 * M - F_TOPO.getlength(esq) - 40)
    return (f'<text x="{M}" y="120" font-family="Inter" font-size="34" font-weight="600" fill="#5eead4">{E(esq)}</text>'
            f'<text x="{W - M}" y="120" font-family="Inter" font-size="34" font-weight="600" fill="#a3a9b3" text-anchor="end">{E(dir_)}</text>')


def slide_svg(e, i, titulo, texto):
    larg = W - 2 * M
    if i == 1:
        tl = quebrar(titulo, F_CAPA, larg)
        bl = quebrar(texto, F_TXT, larg)
        alt_txt = len(tl) * 100 + 34 + len(bl) * 64
        base = 1100
        y_tit = base - alt_txt + 80
        topo_ilus, fim_ilus = 180, y_tit - 110
        h = min(larg / 2, fim_ilus - topo_ilus)
        corpo = (topo(ep.SERIE_CURTA, f"Episódio {e['n']} de {len(ep.EPISODIOS)}") + ilus_em(il.I[e["n"], 1], (W - 2 * h) / 2, topo_ilus, 2 * h, h)
                 + bloco_texto(tl, M, y_tit, 92, 100, "#ffffff", 800)
                 + bloco_texto(bl, M, y_tit + len(tl) * 100 + 34 - 20, 46, 64, "#d7dbe2", 500)
                 + f'<text x="{M}" y="1222" font-family="Inter" font-size="34" font-weight="600" fill="#5eead4">Arraste para o lado →</text>')
    elif i == 7:
        tl = quebrar(titulo, F_TIT, larg)
        bl = quebrar(texto, F_TXT, larg)
        y_tit = 560
        corpo = (topo("07/07", e["titulo"])
                 + '<rect x="96" y="230" width="210" height="240" rx="26" fill="#13201f" stroke="#5eead4" stroke-width="8"/>'
                 '<path d="M130 300l22 22l40-44M130 370l22 22l40-44M130 440l22 22l40-44" stroke="#5eead4" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                 '<path d="M210 304h66M210 374h66M210 444h66" stroke="#9aa4b1" stroke-width="10" stroke-linecap="round"/>'
                 + bloco_texto(tl, M, y_tit, 76, 84, "#ffffff", 800)
                 + bloco_texto(bl, M, y_tit + len(tl) * 84 + 30, 46, 64, "#d7dbe2", 500)
                 + f'<rect x="{M}" y="1070" width="{larg}" height="96" rx="24" fill="none" stroke="#5eead4" stroke-width="3"/>'
                 f'<text x="{W / 2}" y="1131" font-family="Inter" font-size="36" font-weight="600" fill="#ccfbf1" text-anchor="middle">Resumo semanal das séries: link na bio</text>')
    else:
        tl = quebrar(titulo, F_TIT, larg)
        bl = quebrar(texto, F_TXT, larg)
        alt_txt = len(tl) * 84 + 30 + len(bl) * 64
        base = 1200
        y_tit = base - alt_txt + 60
        topo_ilus, fim_ilus = 175, y_tit - 100
        h = min(larg / 2, fim_ilus - topo_ilus)
        corpo = (topo(f"{i:02d}/07", e["titulo"]) + ilus_em(il.I[e["n"], i], (W - 2 * h) / 2, topo_ilus, 2 * h, h)
                 + bloco_texto(tl, M, y_tit, 76, 84, "#ffffff", 800)
                 + bloco_texto(bl, M, y_tit + len(tl) * 84 + 30 - 10, 46, 64, "#d7dbe2", 500))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'{FUNDO}{corpo}{rodape()}</svg>')


def main(saida):
    for e in ep.EPISODIOS:
        pasta = os.path.join(saida, "serie-primeira-tarefa-de-ia-na-clinica", f"episodio-{e['n']:02d}")
        os.makedirs(pasta, exist_ok=True)
        for i, (t, x) in enumerate(e["slides"], 1):
            png = cairosvg.svg2png(bytestring=slide_svg(e, i, t, x).encode("utf-8"))
            Image.open(io.BytesIO(png)).convert("RGB").save(os.path.join(pasta, f"slide-{i:02d}.jpg"), quality=88, optimize=True)
    print("ok", saida)


if __name__ == "__main__":
    main(sys.argv[1])
