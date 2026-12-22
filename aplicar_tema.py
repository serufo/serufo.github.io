"""Aplica o tema verde (claro verde, escuro azul, terminal) nas páginas do site.

Uso: python3 aplicar_tema.py arquivo.html [...]
Idempotente: pode rodar de novo depois de regerar páginas.
- Liga /assets/tema-verde.css no fim do <head>.
- Nas páginas com botão de tema, troca o alternador de 2 temas pelo de 3 (claro, escuro, terminal).
"""
import re, sys

LINK = '<link rel="stylesheet" href="/assets/tema-verde.css">'
FONTE = '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">'
CEDO_ANTIGO = "<script>if(localStorage.getItem('theme')==='dark')document.documentElement.setAttribute('data-theme','dark');</script>"
CEDO_NOVO = "<script>try{var t=localStorage.getItem('theme');if(t==='dark'||t==='terminal')document.documentElement.setAttribute('data-theme',t);}catch(e){}</script>"
ALTERNADOR = re.compile(
    r"const savedTheme = localStorage\.getItem\('theme'\) \|\| 'light';.*?themeToggle\.addEventListener\('click', \(\) => \{.*?\n        \}\);\n",
    re.S)
NOVO_ALTERNADOR = """// Ciclo: claro -> escuro -> terminal -> claro. O ícone mostra o próximo tema.
        const TEMAS = ['light', 'dark', 'terminal'];
        const PROX_ICONE = { light: 'fa-moon', dark: 'fa-terminal', terminal: 'fa-sun' };
        let temaAtual = 'light';
        try { temaAtual = localStorage.getItem('theme') || 'light'; } catch (e) {}
        if (!TEMAS.includes(temaAtual)) temaAtual = 'light';
        const aplicarTema = t => {
            if (t === 'light') document.documentElement.removeAttribute('data-theme');
            else document.documentElement.setAttribute('data-theme', t);
            themeToggle.innerHTML = '<i class="fas ' + PROX_ICONE[t] + '" aria-hidden="true"></i>';
        };
        aplicarTema(temaAtual);
        themeToggle.addEventListener('click', () => {
            temaAtual = TEMAS[(TEMAS.indexOf(temaAtual) + 1) % TEMAS.length];
            aplicarTema(temaAtual);
            try { localStorage.setItem('theme', temaAtual); } catch (e) {}
        });
"""

def aplicar(texto):
    if LINK not in texto:
        i = texto.find('</head>')
        if i < 0:
            return texto, False
        extra = (FONTE + '\n' if 'JetBrains+Mono' not in texto else '') + LINK + '\n'
        texto = texto[:i] + extra + texto[i:]
    texto = texto.replace(CEDO_ANTIGO, CEDO_NOVO)
    texto = ALTERNADOR.sub(lambda m: NOVO_ALTERNADOR, texto)
    texto = texto.replace('aria-label="Alternar tema claro e escuro"', 'aria-label="Trocar tema: claro, escuro ou terminal"')
    return texto, True

if __name__ == '__main__':
    for caminho in sys.argv[1:]:
        antes = open(caminho, encoding='utf-8').read()
        depois, ok = aplicar(antes)
        if depois != antes:
            open(caminho, 'w', encoding='utf-8').write(depois)
            print('alterado', caminho)
