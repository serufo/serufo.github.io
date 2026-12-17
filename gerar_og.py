#!/usr/bin/env python3
"""Gera imagens Open Graph 1200x630 por série/seção em assets/og/<slug>.jpg.
Uso: python3 gerar_og.py  (lê SERIES/FUTURAS de gerar_series.py)
Página nova de série: adicione em SERIES/FUTURAS e rode este script + gerar_series.py.
"""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
import gerar_series as gs

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets", "og")
FOTO = os.path.join(BASE, "assets", "serufo-empresarial-claro.jpg")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def hex2rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))

def gerar(slug, titulo, cor, subtitulo, kicker="SÉRIE DE IA"):
    W,H=1200,630; acc=hex2rgb(cor)
    img=Image.new("RGB",(W,H),(10,14,22)); d=ImageDraw.Draw(img)
    # faixa de acento + brilho sutil
    d.rectangle([0,0,W,14],fill=acc); d.rectangle([0,H-14,W,H],fill=acc)
    for i in range(160):
        d.line([(0,H-i),(420,H)],fill=tuple(int(c*0.10*(1-i/160)) for c in acc))
    # foto à direita
    foto=Image.open(FOTO).convert("RGB"); fw=430
    foto=foto.resize((fw,int(foto.height*fw/foto.width)))
    foto=foto.crop((0,0,fw,H)) if foto.height>=H else foto.resize((fw,H))
    img.paste(foto,(W-fw,0)); d=ImageDraw.Draw(img)
    d.rectangle([W-fw,0,W-fw+8,H],fill=acc)
    x=64; d.text((x,72),kicker,font=ImageFont.truetype(FB,30),fill=acc)
    y=130
    for linha in textwrap.wrap(titulo,19)[:3]:
        d.text((x,y),linha,font=ImageFont.truetype(FB,58),fill=(255,255,255)); y+=74
    y+=14
    for linha in textwrap.wrap(subtitulo,42)[:3]:
        d.text((x,y),linha,font=ImageFont.truetype(FR,30),fill=(203,213,225)); y+=40
    d.text((x,H-84),"Serufo  •  serufo.github.io",font=ImageFont.truetype(FB,30),fill=acc)
    os.makedirs(OUT,exist_ok=True)
    p=os.path.join(OUT,f"{slug}.jpg"); img.save(p,quality=82,optimize=True)
    print(f"{os.path.getsize(p)//1024} KB  {p}"); return p

if __name__=="__main__":
    for slug,nome,cor,desc,*_ in gs.SERIES:
        gerar(slug,nome,cor,desc.split(". ")[0]+".")
    for slug,nome,cor,desc,*_ in gs.FUTURAS:
        gerar(slug,nome,cor,desc.split(". ")[0]+".")
    gerar("principal","IA responsável e útil","#3b82f6","IA na saúde e no trabalho — sem complicação, com método.","SERUFO")
    gerar("aulas","Aulas e Materiais","#3b82f6","Materiais de aula e treinamento em IA e informática em saúde.","ENSINO")
