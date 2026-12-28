#!/usr/bin/env python3
"""Põe curtidas e comentários (assets/dados) no fim das páginas de séries e aulas em português.
Roda de novo sem duplicar (marcador <!--interacoes-->). Rode depois dos geradores de páginas.
Uso: python3 aplicar_interacoes.py            (todas)
     python3 aplicar_interacoes.py arq1 arq2  (só estas)"""
import glob, os, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))

MARCA = '<!--interacoes-->'
BLOCO = MARCA + '\n<section data-sd-inter></section>\n'
SCRIPTS = ('<!--interacoes-scripts--><link rel="stylesheet" href="{r}assets/dados/dados.css?v=6">'
           '<script src="{r}assets/dados/config.js?v=4" defer></script><script src="{r}assets/dados/dados.js?v=11" defer></script>'
           '<script src="{r}assets/dados/conta.js?v=8" defer></script><script src="{r}assets/dados/interacoes.js?v=3" defer></script>\n')

def paginas():
    os.chdir(RAIZ)
    arqs = [a for a in glob.glob('series/*.html') if not a.endswith('index.html')]
    arqs += glob.glob('aulas/*/aula-*.html') + glob.glob('aulas/*/*.html')
    return sorted({a for a in arqs if not a.endswith('/index.html')})

def aplicar(arq):
    s = open(arq, encoding='utf-8').read()
    if MARCA in s or '</main>' not in s or '</body>' not in s:
        return False
    i = s.rfind('</main>')
    s = s[:i] + BLOCO + s[i:]
    j = s.rfind('</body>')
    rel = os.path.relpath(os.path.abspath(arq), RAIZ).replace(os.sep, '/')
    raiz = '../' * rel.count('/')  # caminho relativo até a raiz do site
    s = s[:j] + SCRIPTS.format(r=raiz) + s[j:]
    open(arq, 'w', encoding='utf-8').write(s)
    return True

if __name__ == '__main__':
    alvo = sys.argv[1:] or paginas()
    feitos = [a for a in alvo if aplicar(a)]
    print(len(feitos), 'páginas com curtidas e comentários')
