"""Liga a página de privacidade no rodapé das páginas do site.

Uso: python3 aplicar_privacidade.py            (todas as páginas públicas em português)
     python3 aplicar_privacidade.py a.html ...   (só os arquivos indicados)
Idempotente: pode rodar de novo depois de regerar páginas.

- Onde o rodapé já diz "Este site usa Google Analytics e Microsoft Clarity...",
  o link entra logo depois da frase.
- Nos outros rodapés, entra uma linha "Política de privacidade" antes de </footer>.
- As versões en/es/it são geradas por i18n/construir.py (não mexer aqui):
  o link é relativo, e nas páginas traduzidas vira /en/privacidade/ etc.
- Páginas de demonstração de outros projetos ficam de fora.
"""
import os, re, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
FRASE = 'Este site usa Google Analytics e Microsoft Clarity para estatísticas de acesso.'
MARCA = 'data-privacidade'
EXCLUIR_DIRS = {'en', 'es', 'it', 'samia', 'SBIS', 'UNIMED', 'dashboard', 'i18n',
                'assets', 'slides-series', 'serie-ia-de-confianca', 'textos', '.git'}
EXCLUIR_ARQ = {'carol.html', 'luciano.html', 'atendimento.html', 'index2.html'}


def destino(rel):
    # link relativo: funciona no site e nas prévias, e o i18n/construir.py
    # troca por /en/privacidade/ etc. nas páginas traduzidas
    return ('../' * rel.count('/')) + 'privacidade/'


def aplicar(texto, rel):
    if MARCA in texto or '</footer>' not in texto or rel == 'privacidade/index.html':
        return texto
    href = destino(rel)
    link = f'<a href="{href}" {MARCA}>Política de privacidade</a>'
    if FRASE in texto:
        return texto.replace(FRASE, f'{FRASE} {link}')
    i = texto.rfind('</footer>')
    # rodapés com <div class="container"> (Aulas) ou texto solto (episódios)
    m = re.search(r'</div>\s*$', texto[:i])
    linha = f'<p class="footer-note" style="margin-top:6px;font-size:.85rem">{link}</p>'
    if 'class="footer"' in texto[texto.rfind('<footer', 0, i):i] and m:
        return texto[:m.start()] + linha + '\n    ' + texto[m.start():]
    return texto[:i] + f'  <div style="font-size:.85rem;opacity:.75;margin-top:6px">{link}</div>\n' + texto[i:]


def paginas():
    for base, dirs, arqs in os.walk(RAIZ):
        relbase = os.path.relpath(base, RAIZ)
        if relbase == '.':
            dirs[:] = [d for d in dirs if d not in EXCLUIR_DIRS]
        for a in arqs:
            if not a.endswith('.html'):
                continue
            rel = os.path.normpath(os.path.join(relbase, a)).replace(os.sep, '/')
            if rel in EXCLUIR_ARQ:
                continue
            yield rel


if __name__ == '__main__':
    alvos = [os.path.relpath(os.path.abspath(p), RAIZ).replace(os.sep, '/') for p in sys.argv[1:]] or list(paginas())
    n = 0
    for rel in alvos:
        caminho = os.path.join(RAIZ, rel)
        antes = open(caminho, encoding='utf-8').read()
        if 'http-equiv="refresh"' in antes[:4000]:
            continue
        depois = aplicar(antes, rel)
        if depois != antes:
            open(caminho, 'w', encoding='utf-8').write(depois)
            n += 1
    print(f'{n} páginas alteradas')
