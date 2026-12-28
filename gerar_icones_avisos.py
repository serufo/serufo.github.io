"""Gera os ícones, selos e capas das notificações (assets/avisos/).

Uso: python3 gerar_icones_avisos.py
Cada tema tem uma cor e um desenho: ícone colorido (192 px), selo branco da barra
de status (96 px, fundo transparente, como o Android pede) e capa larga (1024 x 512).
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(RAIZ, 'assets', 'avisos')
FONTE = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
TEMAS = {  # nome: (cor, cor escura, rótulo da capa)
    'novidade': ('#f97316', '#9a3412', 'Novidade'),
    'serie':    ('#2563eb', '#1e3a8a', 'Episódio novo'),
    'aula':     ('#15803d', '#14532d', 'Aula nova'),
    'jogo':     ('#7c3aed', '#4c1d95', 'Desafio nos jogos'),
    'alerta':   ('#dc2626', '#7f1d1d', 'Aviso importante'),
    'video':    ('#db2777', '#831843', 'Vídeo novo'),
}


def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def desenho(d, tema, cx, cy, r, cor):
    """Desenha o símbolo do tema centrado em (cx, cy), raio r."""
    if tema == 'novidade':  # estrela
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=cor)
    elif tema in ('serie', 'video'):  # botão de play
        if tema == 'video':
            d.rounded_rectangle([cx - r, cy - r * 0.72, cx + r, cy + r * 0.72], radius=r * 0.25, outline=cor, width=int(r * 0.16))
            k = 0.48
        else:
            k = 0.85
        d.polygon([(cx - r * k * 0.7, cy - r * k), (cx - r * k * 0.7, cy + r * k), (cx + r * k, cy)], fill=cor)
    elif tema == 'aula':  # livro aberto
        w, h = r * 0.95, r * 0.72
        d.polygon([(cx, cy - h * 0.8), (cx - w, cy - h), (cx - w, cy + h * 0.8), (cx, cy + h)], fill=cor)
        d.polygon([(cx, cy - h * 0.8), (cx + w, cy - h), (cx + w, cy + h * 0.8), (cx, cy + h)], fill=cor)
        d.line([(cx, cy - h * 0.8), (cx, cy + h)], fill=(0, 0, 0, 0), width=max(2, int(r * 0.08)))
    elif tema == 'jogo':  # controle
        w, h = r, r * 0.62
        d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], radius=h, fill=cor)
        t = r * 0.13; px, py = cx - w * 0.5, cy
        furo = (0, 0, 0, 0)
        d.rectangle([px - t * 2.4, py - t * 0.8, px + t * 2.4, py + t * 0.8], fill=furo)
        d.rectangle([px - t * 0.8, py - t * 2.4, px + t * 0.8, py + t * 2.4], fill=furo)
        for (dx, dy) in ((0.42, -0.18), (0.62, 0.18)):
            bx, by = cx + w * dx, cy + h * dy * 1.6
            d.ellipse([bx - t * 1.2, by - t * 1.2, bx + t * 1.2, by + t * 1.2], fill=furo)
    elif tema == 'alerta':  # exclamação
        w = r * 0.22
        d.rounded_rectangle([cx - w, cy - r, cx + w, cy + r * 0.35], radius=w, fill=cor)
        d.ellipse([cx - w * 1.1, cy + r * 0.6, cx + w * 1.1, cy + r * 0.6 + w * 2.2], fill=cor)


def simbolo(tema, tam, cor):
    """Símbolo sozinho em fundo transparente, com antisserrilhado (desenha 4x maior)."""
    g = tam * 4
    im = Image.new('RGBA', (g, g), (0, 0, 0, 0))
    desenho(ImageDraw.Draw(im), tema, g / 2, g / 2, g * 0.34, cor)
    return im.resize((tam, tam), Image.LANCZOS)


def icone(tema, cor, escura):
    g = 192 * 4
    im = Image.new('RGBA', (g, g), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    a, b = hexrgb(cor), hexrgb(escura)
    for y in range(g):  # degradê de cima para baixo
        t = y / g; c = tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))
        d.line([(0, y), (g, y)], fill=c + (255,))
    masc = Image.new('L', (g, g), 0); ImageDraw.Draw(masc).ellipse([0, 0, g - 1, g - 1], fill=255)
    fundo = Image.new('RGBA', (g, g), (0, 0, 0, 0)); fundo.paste(im, mask=masc)
    s = simbolo(tema, g, (255, 255, 255, 255))
    fundo.alpha_composite(s.resize((int(g * 0.9), int(g * 0.9)), Image.LANCZOS), (int(g * 0.05), int(g * 0.05)))
    return fundo.resize((192, 192), Image.LANCZOS)


def capa(tema, cor, escura, rotulo):
    W, H = 1024, 512
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    a, b = hexrgb(cor), hexrgb(escura)
    for x in range(W):
        t = x / W; c = tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))
        d.line([(x, 0), (x, H)], fill=c + (255,))
    bolhas = Image.new('RGBA', (W, H), (0, 0, 0, 0)); db = ImageDraw.Draw(bolhas)
    for x, y, r in ((900, 60, 170), (1000, 480, 120), (110, 540, 150)):
        db.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 26))
    im.alpha_composite(bolhas)
    im.alpha_composite(simbolo(tema, 300, (255, 255, 255, 255)), (640, 106))
    f1 = ImageFont.truetype(FONTE, 64); f2 = ImageFont.truetype(FONTE, 30)
    d.text((64, 190), rotulo, font=f1, fill='white')
    d.text((64, 280), 'serufo.github.io', font=f2, fill=(255, 255, 255, 210))
    return im.convert('RGB')


if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    for t, (cor, escura, rotulo) in TEMAS.items():
        icone(t, cor, escura).save(os.path.join(SAIDA, f'icone-{t}.png'), optimize=True)
        simbolo(t, 96, (255, 255, 255, 255)).save(os.path.join(SAIDA, f'selo-{t}.png'), optimize=True)
        capa(t, cor, escura, rotulo).save(os.path.join(SAIDA, f'capa-{t}.jpg'), quality=86, optimize=True)
    print('ok', sorted(os.listdir(SAIDA)))
