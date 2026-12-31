"""Nova versão do site (v2): visual novo e menu em grupos em todas as páginas com o menu do site.

Uso: python3 aplicar_v2.py            (todas as páginas com o menu do site)
     python3 aplicar_v2.py a.html ...   (só os arquivos indicados)
Idempotente. Também roda dentro de gerar_sitemap.py, depois de regerar páginas.

- Liga as fontes Red Hat e assets/v2.css no fim do <head> (depois do estilo da página).
- Troca a lista do menu (12 itens) por 4 grupos: Aprender, Construir, Consultoria, Sobre,
  mais o botão do resumo semanal. Reaproveita os próprios links e nomes de cada página,
  então idioma, item ativo e caminhos continuam como estavam.
- Liga assets/v2.js antes de </body> (abre e fecha os grupos).
"""
import os
import re
import sys

from aplicar_conta_menu import paginas, RAIZ

VERSAO = 1
MARCA = 'data-v2-menu'
FONTE = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700;800'
         '&family=Red+Hat+Text:wght@400;500;600&display=swap" rel="stylesheet" data-v2>')

ROTULOS = {
    'pt': {'aprender': 'Aprender', 'construir': 'Construir', 'sobre': 'Sobre'},
    'en': {'aprender': 'Learn', 'construir': 'Build', 'sobre': 'About'},
    'es': {'aprender': 'Aprender', 'construir': 'Construir', 'sobre': 'Sobre mí'},
    'it': {'aprender': 'Imparare', 'construir': 'Costruire', 'sobre': 'Chi sono'},
}
# Ordem dentro de cada grupo, pela chave do link
ORDEM = {
    'aprender': ['series', 'novidades', 'aulas', 'praticas', 'videos', 'ia-sem-complicacao'],
    'construir': ['projetos', 'portfolio'],
    'sobre': ['certificados', 'contato'],
}
SETA = ('<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" '
        'stroke="currentColor" stroke-width="2"/></svg>')

NAV = re.compile(r'(<nav\b[^>]*\bid="nav"[^>]*>)(\s*)<ul\b[^>]*>(.*?)</ul>(\s*)</nav>', re.S)
LI = re.compile(r'<li\b[^>]*>\s*(<a\b[^>]*>.*?</a>)\s*</li>', re.S)
HREF = re.compile(r'\bhref="([^"]*)"')


def chave(a):
    m = HREF.search(a)
    href = m.group(1) if m else ''
    if 'nav-cta' in a or '#captura' in href:
        return 'cta'
    if '#contact' in href or '#contato' in href:
        return 'contato'
    for k in ['ia-sem-complicacao', 'series', 'novidades', 'aulas', 'praticas', 'videos',
              'projetos', 'portfolio', 'consultoria', 'certificados']:
        if re.search(r'(^|/)' + k + r'(/|\.html|$|#)', href):
            return k
    return 'outro'


def idioma(texto):
    m = re.search(r'<html\b[^>]*\blang="([a-zA-Z]{2})', texto)
    lang = m.group(1).lower() if m else 'pt'
    return lang if lang in ROTULOS else 'pt'


def montar_menu(lista, lang):
    links = {}
    extras = []
    for a in LI.findall(lista):
        k = chave(a)
        if k == 'outro':
            extras.append(a)
        elif k not in links:
            links[k] = a
    if 'series' not in links or 'consultoria' not in links:
        return None  # não é o menu do site
    rot = ROTULOS[lang]
    partes = []

    def grupo(nome, itens):
        if not itens:
            return
        ativo = any('active' in re.search(r'<a\b[^>]*>', a).group(0) for a in itens)
        sid = 'v2-' + nome
        subs = ''.join(f'<li>{a}</li>' for a in itens)
        partes.append(
            f'<li class="v2-grupo"><button type="button" class="v2-gbtn{" v2-ativo" if ativo else ""}" '
            f'aria-expanded="false" aria-controls="{sid}">{rot[nome]}{SETA}</button>'
            f'<ul class="v2-sub" id="{sid}">{subs}</ul></li>')

    grupo('aprender', [links[k] for k in ORDEM['aprender'] if k in links])
    grupo('construir', [links[k] for k in ORDEM['construir'] if k in links])
    partes.append(f'<li>{links["consultoria"]}</li>')
    grupo('sobre', [links[k] for k in ORDEM['sobre'] if k in links] + extras)
    if 'cta' in links:
        cta = links['cta']
        if 'class="' in cta.split('>')[0]:
            cta = re.sub(r'class="([^"]*)"', lambda m: f'class="{m.group(1)} v2-cta"', cta, count=1)
        else:
            cta = cta.replace('<a ', '<a class="v2-cta" ', 1)
        partes.append(f'<li>{cta}</li>')
    return f'<ul class="v2-nav" {MARCA}>' + ''.join(partes) + '</ul>'


def aplicar(texto, rel):
    if 'id="themeToggle"' not in texto or 'http-equiv="refresh"' in texto[:4000]:
        return texto
    m = NAV.search(texto)
    if not m:
        return texto
    r = '../' * rel.count('/')
    # Menu (se já está em grupos, só acerta o nome dos grupos no idioma da página)
    if MARCA in texto:
        rot = ROTULOS[idioma(texto)]
        for nome in rot:
            texto = re.sub(r'(<button\b[^>]*\baria-controls="v2-' + nome + r'"[^>]*>)[^<]*',
                           lambda x: x.group(1) + rot[nome], texto)
    else:
        novo = montar_menu(m.group(3), idioma(texto))
        if novo is None:
            return texto
        texto = texto[:m.start()] + m.group(1) + m.group(2) + novo + m.group(4) + '</nav>' + texto[m.end():]
    # Cabeça
    if 'assets/v2.css' not in texto and '</head>' in texto:
        i = texto.find('</head>')
        texto = (texto[:i] + FONTE + '\n'
                 + f'<link rel="stylesheet" href="{r}assets/v2.css?v={VERSAO}" data-v2>\n' + texto[i:])
    else:
        texto = re.sub(r'assets/v2\.css\?v=\d+', f'assets/v2.css?v={VERSAO}', texto)
    # Script
    if 'assets/v2.js' not in texto:
        tag = f'<script src="{r}assets/v2.js?v={VERSAO}" defer data-v2></script>\n'
        i = texto.rfind('</body>')
        texto = texto[:i] + tag + texto[i:] if i >= 0 else texto.rstrip('\n') + '\n' + tag
    else:
        texto = re.sub(r'assets/v2\.js\?v=\d+', f'assets/v2.js?v={VERSAO}', texto)
    return texto


def rodar(alvos=None):
    n = 0
    for rel in alvos or list(paginas()):
        caminho = os.path.join(RAIZ, rel)
        antes = open(caminho, encoding='utf-8').read()
        depois = aplicar(antes, rel)
        if depois != antes:
            open(caminho, 'w', encoding='utf-8').write(depois)
            n += 1
    return n


if __name__ == '__main__':
    alvos = [os.path.relpath(os.path.abspath(a), RAIZ).replace(os.sep, '/') for a in sys.argv[1:]]
    print(f'aplicar_v2: {rodar(alvos or None)} páginas atualizadas')
