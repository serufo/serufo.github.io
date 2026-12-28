"""Põe o botão de conta (entrar / minha conta) no menu das páginas do site.

Uso: python3 aplicar_conta_menu.py            (todas as páginas com o menu do site)
     python3 aplicar_conta_menu.py a.html ...   (só os arquivos indicados)
Idempotente. Também roda dentro de gerar_sitemap.py, depois de regerar páginas.

O script assets/dados/menu-conta.js entra antes de </body>, com caminho relativo
(funciona no site e nas prévias). Ele só carrega o banco quando a pessoa toca no botão
ou volta do login, então não pesa nas páginas.
"""
import os, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
MARCA = 'data-sd-menu'
EXCLUIR_DIRS = {'samia', 'SBIS', 'UNIMED', 'dashboard', 'i18n', 'assets', 'slides-series',
                'serie-ia-de-confianca', 'textos', 'moderacao', 'node_modules', '.git'}
EXCLUIR_ARQ = {'carol.html', 'luciano.html', 'atendimento.html', 'index2.html'}
VERSAO = 3


def aplicar(texto, rel):
    if MARCA in texto or 'id="themeToggle"' not in texto:
        return texto
    if 'http-equiv="refresh"' in texto[:4000]:
        return texto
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
