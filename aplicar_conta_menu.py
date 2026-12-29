"""Põe o botão de conta (entrar / minha conta) no menu das páginas do site.

Uso: python3 aplicar_conta_menu.py            (todas as páginas com o menu do site)
     python3 aplicar_conta_menu.py a.html ...   (só os arquivos indicados)
Idempotente. Também roda dentro de gerar_sitemap.py, depois de regerar páginas.

Também põe no <head> o manifesto do site (site.webmanifest) e o ícone do iPhone, para o site
poder ser adicionado à Tela de Início: no iPhone, as notificações só funcionam assim.

E liga assets/menu.css, que ajusta a largura do menu.

O script assets/dados/menu-conta.js entra antes de </body>, com caminho relativo
(funciona no site e nas prévias). Ele só carrega o banco quando a pessoa toca no botão
ou volta do login, então não pesa nas páginas.
"""
import os
import re, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
MARCA = 'data-sd-menu'
MARCA_APP = 'data-sd-app'
EXCLUIR_DIRS = {'samia', 'SBIS', 'UNIMED', 'dashboard', 'i18n', 'assets', 'slides-series',
                'serie-ia-de-confianca', 'textos', 'moderacao', 'node_modules', '.git'}
EXCLUIR_ARQ = {'carol.html', 'luciano.html', 'atendimento.html', 'index2.html'}
VERSAO = 7


def cabeca(texto, rel):
    """Manifesto e ícone do app no <head> (uma vez só)."""
    if MARCA_APP in texto or 'rel="manifest"' in texto or '</head>' not in texto:
        return texto
    r = '../' * rel.count('/')
    tags = (f'<link rel="manifest" href="{r}site.webmanifest" {MARCA_APP}>'
            f'<link rel="apple-touch-icon" href="{r}assets/icone-app-180.png">'
            '<meta name="apple-mobile-web-app-title" content="Serufo">\n')
    i = texto.find('</head>')
    return texto[:i] + tags + texto[i:]


def css_menu(texto, rel):
    """Folga do menu (assets/menu.css), depois dos estilos da própria página (uma vez só)."""
    if 'assets/menu.css' in texto or '</head>' not in texto:
        return texto
    i = texto.find('</head>')
    r = '../' * rel.count('/')
    return texto[:i] + f'<link rel="stylesheet" href="{r}assets/menu.css?v=1">\n' + texto[i:]


def aplicar(texto, rel):
    if 'id="themeToggle"' not in texto or 'http-equiv="refresh"' in texto[:4000]:
        return texto
    texto = cabeca(texto, rel)
    texto = css_menu(texto, rel)
    if MARCA in texto:  # já tem: só acerta a versão
        return re.sub(r'menu-conta\.js\?v=\d+', f'menu-conta.js?v={VERSAO}', texto)
    src = ('../' * rel.count('/')) + f'assets/dados/menu-conta.js?v={VERSAO}'
    tag = f'<script src="{src}" defer {MARCA}></script>\n'
    i = texto.rfind('</body>')
    if i < 0:  # algumas páginas geradas terminam sem </body>
        return texto.rstrip('\n') + '\n' + tag
    return texto[:i] + tag + texto[i:]


def paginas():
    for base, dirs, arqs in os.walk(RAIZ):
        dirs[:] = [d for d in dirs if d not in EXCLUIR_DIRS and not d.startswith('.')]
        relbase = os.path.relpath(base, RAIZ)
        for a in arqs:
            if a.endswith('.html'):
                rel = os.path.normpath(os.path.join(relbase, a)).replace(os.sep, '/')
                if rel not in EXCLUIR_ARQ:
                    yield rel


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
    alvos = [os.path.relpath(os.path.abspath(p), RAIZ).replace(os.sep, '/') for p in sys.argv[1:]]
    print(f'{rodar(alvos)} páginas alteradas')
