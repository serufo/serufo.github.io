#!/usr/bin/env python3
"""Gera as versões /en/, /es/ e /it/ do site a partir das páginas em português.

Uso (na raiz do repositório):
  python3 i18n/construir.py extrair   -> lista os textos em i18n/_segmentos.json
  python3 i18n/construir.py gerar     -> cria en/, es/, it/ e atualiza hreflang e seletor

As traduções ficam em i18n/<idioma>.json:
  "textos": { "texto em português": "tradução" }   (marcação inline vira <1>...</1>)
  "js":     { "trecho em JS": "tradução" }          (substituição literal em scripts)
Quando uma página em português muda, rode "gerar": ele avisa o que falta traduzir.
"""
import json, os, re, sys, copy, html
from bs4 import BeautifulSoup, NavigableString, Comment, Tag

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://serufo.github.io'
IDIOMAS = {
    'en': {'html': 'en', 'og': 'en_US', 'nome': 'English', 'sigla': 'EN'},
    'es': {'html': 'es', 'og': 'es_ES', 'nome': 'Español', 'sigla': 'ES'},
    'it': {'html': 'it', 'og': 'it_IT', 'nome': 'Italiano', 'sigla': 'IT'},
}
PT = {'html': 'pt-BR', 'og': 'pt_BR', 'nome': 'Português', 'sigla': 'PT'}
# páginas traduzidas (caminho do arquivo a partir da raiz)
# Idiomas enxutos (decisão de Serufo, 22/12/2026): só home, aulas e
# consultoria têm versão en/es/it. Séries, Novidades e IA sem complicação
# ficam só em português; as URLs antigas traduzidas viram redirecionamento
# para a versão pt (arquivos en|es|it/series|novidades|ia-sem-complicacao).
# Exceção pedida por Serufo em 25/12/2026: o guia de prompts também em en/es/it.
PAGINAS = [
    'index.html',
    'aulas/index.html',
    'consultoria/index.html',
    'novidades/prompts-que-acertam-e-gastam-menos.html',
    # Política de privacidade (26/12/2026): página fixa, nas quatro línguas.
    'privacidade/index.html',
    # Álbum ao vivo do S2 Eventos (30/12/2026): exemplos reais, nas quatro línguas.
    'projetos/album-ao-vivo.html',
]
# scripts locais que também ganham cópia traduzida
SCRIPTS = ['aulas/app.js']

INLINE = {'a','abbr','b','br','code','em','i','img','kbd','mark','q','s','small','span','strong',
          'sub','sup','time','u','wbr','cite','svg','label','button','bdi','data','var'}
OPACOS = {'script','style','svg','noscript','template','textarea','pre'}
ATTRS = ['alt','title','placeholder','aria-label']
META_NOMES = {'description','keywords','twitter:title','twitter:description','twitter:image:alt'}
META_PROPS = {'og:title','og:description','og:image:alt'}
VOID = {'br','img','wbr','input','hr','meta','link','source'}


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def tem_texto(s):
    return bool(re.search(r'[A-Za-zÀ-ÿ]', s or ''))


def bloco_sem_filhos_bloco(el):
    for d in el.descendants:
        if isinstance(d, Tag) and d.name not in INLINE:
            return False
    return True


def codificar(el):
    """Conteúdo interno do elemento com tags trocadas por <n>…</n>."""
    tags = []
    def rec(node):
        out = ''
        for c in node.children:
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                out += html.escape(str(c), quote=False)
            elif isinstance(c, Tag):
                tags.append(c)
                n = len(tags)
                if c.name in VOID:
                    out += f'<{n}/>'
                elif c.name in OPACOS:
                    out += f'<{n}/>'
                else:
                    out += f'<{n}>' + rec(c) + f'</{n}>'
        return out
    return rec(el), tags


def decodificar(texto, tags, sopa):
    """Reconstrói os filhos a partir da tradução e das tags originais."""
    frag = []
    pos = 0
    pilha = [frag]
    for m in re.finditer(r'<(/?)(\d+)(/?)>', texto):
        if m.start() > pos:
            pilha[-1].append(html.unescape(texto[pos:m.start()]))
        pos = m.end()
        n = int(m.group(2)) - 1
        if m.group(1):
            pilha.pop()
        elif m.group(3):
            pilha[-1].append(('tag', n, None))
        else:
            filhos = []
            pilha[-1].append(('tag', n, filhos))
            pilha.append(filhos)
    if pos < len(texto):
        pilha[-1].append(html.unescape(texto[pos:]))

    def montar(itens):
        res = []
        for it in itens:
            if isinstance(it, str):
                res.append(NavigableString(it))
            else:
                _, n, filhos = it
                orig = tags[n]
                if filhos is None:
                    res.append(copy.copy(orig))
                else:
                    novo = sopa.new_tag(orig.name, attrs=dict(orig.attrs))
                    for f in montar(filhos):
                        novo.append(f)
                    res.append(novo)
        return res
    return montar(frag)


def unidades(sopa):
    """Elementos (ou textos soltos) que formam uma unidade de tradução."""
    corpo = sopa.body or sopa
    res = []
    def rec(el):
        for c in list(el.children):
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                if tem_texto(str(c)):
                    res.append(c)
                continue
            if not isinstance(c, Tag) or c.name in OPACOS:
                continue
            if c.get('data-i18n') == 'manter':
                continue
            if c.name not in INLINE or True:
                if bloco_sem_filhos_bloco(c):
                    if tem_texto(c.get_text()):
                        res.append(c)
                    continue
            rec(c)
    rec(corpo)
    return res


def chave(u):
    if isinstance(u, NavigableString):
        return norm(html.escape(str(u), quote=False)), None
    t, tags = codificar(u)
    return norm(t), tags


def textos_da_pagina(sopa):
    out = []
    if sopa.title and sopa.title.string:
        out.append(norm(sopa.title.string))
    for m in sopa.find_all('meta'):
        if m.get('name') in META_NOMES or m.get('property') in META_PROPS:
            if m.get('content'):
                out.append(norm(m['content']))
    for u in unidades(sopa):
        k, _ = chave(u)
        if k:
            out.append(k)
    for el in (sopa.body or sopa).find_all(True):
        if el.name in OPACOS:
            continue
        for a in ATTRS:
            v = el.get(a)
            if v and tem_texto(v):
                out.append(norm(v))
    return out


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding='utf-8') as f:
        return f.read()


def gravar(caminho, conteudo):
    p = os.path.join(RAIZ, caminho)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(conteudo)


def url_publica(caminho, lang=None):
    p = caminho[:-len('index.html')] if caminho.endswith('index.html') else caminho
    return SITE + '/' + (lang + '/' if lang else '') + p


def resolver(origem, href):
    """Converte um link relativo da página de origem num caminho a partir da raiz."""
    if not href or re.match(r'^(#|[a-z][a-z0-9+.-]*:|//|/)', href, re.I):
        return None
    base = os.path.dirname(origem)
    sem_frag, _, frag = href.partition('#')
    sem_q, _, q = sem_frag.partition('?')
    alvo = os.path.normpath(os.path.join(base, sem_q)) if sem_q else origem
    if alvo == '.':
        alvo = ''
    if sem_q.endswith('/') or sem_q in ('', '.', './') and alvo == '':
        alvo = (alvo + '/' if alvo and not alvo.endswith('/') else alvo)
    return alvo.replace('\\', '/'), q, frag


def link_para(origem, href, lang):
    r = resolver(origem, href)
    if r is None:
        return href
    alvo, q, frag = r
    arquivo = alvo + 'index.html' if (alvo == '' or alvo.endswith('/')) else alvo
    if os.path.isdir(os.path.join(RAIZ, alvo)) and not alvo.endswith('/') and alvo:
        arquivo = alvo + '/index.html'
        alvo = alvo + '/'
    if lang and arquivo in PAGINAS:
        novo = '/' + lang + '/' + alvo
    else:
        novo = '/' + alvo
    if q:
        novo += '?' + q
    if frag:
        novo += '#' + frag
    return novo


SELETOR_CSS = '''<style id="i18n-css">
details.lang-switch{position:relative;display:inline-block;width:auto;height:auto;padding:0;border:0;border-radius:0;background:none;font:600 .85rem/1 Inter,system-ui,sans-serif;margin-right:6px}
.lang-switch summary{list-style:none;white-space:nowrap;height:40px;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:6px;padding:8px 10px;border:1px solid var(--border,#cbd5e1);border-radius:999px;color:var(--text,inherit);background:transparent;user-select:none}
.lang-switch summary::-webkit-details-marker{display:none}
.lang-switch summary:focus-visible{outline:2px solid #2563eb;outline-offset:2px}
.lang-switch ul{position:absolute;right:0;top:calc(100% + 6px);min-width:150px;margin:0;padding:6px;list-style:none;background:var(--bg-card,#fff);border:1px solid var(--border,#e2e8f0);border-radius:12px;box-shadow:0 10px 25px rgba(0,0,0,.12);z-index:2000}
.lang-switch li a{display:flex;justify-content:space-between;gap:12px;padding:8px 10px;border-radius:8px;color:var(--text,#0f172a);text-decoration:none;font-weight:500}
.lang-switch li a:hover,.lang-switch li a:focus-visible{background:rgba(37,99,235,.1)}
.lang-switch li a[aria-current]{font-weight:700;background:rgba(37,99,235,.16)}
.lang-switch li a span{opacity:.6;font-size:.75rem}
</style>'''

ROTULO_IDIOMA = {'pt-BR': 'Idioma', 'en': 'Language', 'es': 'Idioma', 'it': 'Lingua'}


def seletor(caminho, atual):
    p = caminho[:-len('index.html')] if caminho.endswith('index.html') else caminho
    opcoes = [('pt-BR', PT, '/' + p)] + [(c, IDIOMAS[c] | {}, '/' + c + '/' + p) for c in IDIOMAS]
    sigla = PT['sigla'] if atual == 'pt-BR' else IDIOMAS[atual]['sigla']
    itens = ''.join(
        f'<li><a href="{href}" hreflang="{c if c != "pt-BR" else "pt-BR"}" lang="{c}"'
        + (' aria-current="true"' if c == atual else '')
        + f'>{info["nome"]}<span>{info["sigla"]}</span></a></li>'
        for c, info, href in opcoes)
    rot = ROTULO_IDIOMA[atual]
    return (f'<details class="lang-switch" data-i18n="manter"><summary aria-label="{rot}: {sigla}">'
            f'<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg>'
            f'{sigla}</summary><ul>{itens}</ul></details>')


SELETOR_JS = '''<script id="i18n-js">
document.addEventListener('click',function(e){document.querySelectorAll('details.lang-switch[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open');});});
document.addEventListener('keydown',function(e){if(e.key==='Escape')document.querySelectorAll('details.lang-switch[open]').forEach(function(d){d.removeAttribute('open');});});
</script>'''


def hreflang(caminho):
    linhas = [f'<link rel="alternate" hreflang="pt-BR" href="{url_publica(caminho)}">']
    for c in IDIOMAS:
        linhas.append(f'<link rel="alternate" hreflang="{c}" href="{url_publica(caminho, c)}">')
    linhas.append(f'<link rel="alternate" hreflang="x-default" href="{url_publica(caminho)}">')
    return '\n'.join(linhas)


MARCA_INI = '<!--i18n:inicio-->'
MARCA_FIM = '<!--i18n:fim-->'


def inserir_extras(texto, caminho, atual):
    """hreflang, CSS e seletor de idioma, por texto e entre marcas (idempotente).
    Não reformata o resto da página."""
    texto = re.sub(re.escape(MARCA_INI) + r'.*?' + re.escape(MARCA_FIM), '', texto, flags=re.S)
    bloco = lambda x: MARCA_INI + x + MARCA_FIM
    texto = texto.replace('</head>', bloco('\n' + hreflang(caminho) + '\n' + SELETOR_CSS + '\n') + '</head>', 1)
    sel = bloco(seletor(caminho, atual))
    m = re.search(r'<div class="header-actions">', texto)
    if m:
        texto = texto[:m.end()] + sel + texto[m.end():]
    else:
        m = re.search(r'<button[^>]*id="menuToggle"', texto)
        if not m:
            raise SystemExit(f'{caminho}: não achei onde pôr o seletor de idioma')
        texto = texto[:m.start()] + sel + texto[m.start():]
    i = texto.rfind('</body>')
    texto = texto[:i] + bloco(SELETOR_JS + '\n') + texto[i:]
    return texto


def traduzir_pagina(caminho, lang, dic, faltas):
    bruto = re.sub(re.escape(MARCA_INI) + r'.*?' + re.escape(MARCA_FIM), '', ler(caminho), flags=re.S)
    sopa = BeautifulSoup(bruto, 'html.parser')
    T = dic['textos']
    def tr(s):
        k = norm(s)
        if k in T and T[k] is not None:
            return T[k]
        if k in T:  # None = manter
            return k
        faltas.setdefault(k, set()).add(caminho)
        return k
    info = IDIOMAS[lang]
    sopa.html['lang'] = info['html']
    if sopa.title and sopa.title.string:
        sopa.title.string = html.unescape(tr(html.escape(sopa.title.string, quote=False)))
    for m in sopa.find_all('meta'):
        if (m.get('name') in META_NOMES or m.get('property') in META_PROPS) and m.get('content'):
            m['content'] = html.unescape(tr(html.escape(m['content'], quote=False)))
        if m.get('property') == 'og:locale':
            m['content'] = info['og']
        if m.get('property') == 'og:url':
            m['content'] = url_publica(caminho, lang)
    can = sopa.find('link', rel='canonical')
    if can:
        can['href'] = url_publica(caminho, lang)
    for u in unidades(sopa):
        k, tags = chave(u)
        if not k:
            continue
        t = tr(k)
        if isinstance(u, NavigableString):
            orig = str(u)
            ini = re.match(r'^\s*', orig).group(0)
            fim = re.search(r'\s*$', orig).group(0)
            u.replace_with(NavigableString(ini + html.unescape(t) + fim))
        else:
            orig_inner = ''.join(str(c) for c in u.contents)
            ini = re.match(r'^\s*', u.get_text()).group(0) if u.contents and isinstance(u.contents[0], NavigableString) else ''
            fim = re.search(r'\s*$', u.get_text()).group(0) if u.contents and isinstance(u.contents[-1], NavigableString) else ''
            novos = decodificar(t, tags, sopa)
            u.clear()
            if ini: u.append(NavigableString(ini))
            for n in novos: u.append(n)
            if fim: u.append(NavigableString(fim))
    for el in (sopa.body or sopa).find_all(True):
        if el.name in OPACOS:
            continue
        for a in ATTRS:
            v = el.get(a)
            if v and tem_texto(v):
                el[a] = html.unescape(tr(html.escape(v, quote=False))) if False else tr(v)
    # links e recursos
    for el in sopa.find_all(True):
        for a in ('href', 'src', 'action'):
            v = el.get(a)
            if v and not (el.name == 'link' and el.get('rel') == ['alternate']):
                novo = link_para(caminho, v, lang if a in ('href', 'action') and el.name not in ('link',) else None)
                if el.name == 'script' and a == 'src':
                    alvo = resolver(caminho, v)
                    if alvo and alvo[0] in SCRIPTS:
                        novo = '/' + lang + '/' + alvo[0]
                el[a] = novo
    # endereços absolutos da página (compartilhar)
    pub = url_publica(caminho)
    nova = url_publica(caminho, lang)
    from urllib.parse import quote
    for el in sopa.find_all('a', href=True):
        h = el['href']
        for velho, novo in ((quote(pub, safe=''), quote(nova, safe='')), (pub.replace('https://', 'https%3A//'), nova.replace('https://', 'https%3A//')), (quote(pub, safe=':/'), quote(nova, safe=':/'))):
            h = h.replace(velho, novo)
        el['href'] = h
    # texto de compartilhar (WhatsApp e X) no idioma da página
    from urllib.parse import urlsplit, parse_qsl, quote as q
    titulo = sopa.title.string.strip() if sopa.title and sopa.title.string else ''
    for el in sopa.find_all('a', href=True):
        h = el['href']
        if not titulo or not re.match(r'https://(wa\.me|twitter\.com/intent/tweet|x\.com/intent/tweet)', h):
            continue
        partes = urlsplit(h)
        pars = dict(parse_qsl(partes.query, keep_blank_values=True))
        if 'text' not in pars:
            continue
        if partes.netloc == 'wa.me':
            pars['text'] = titulo + ' ' + nova
        else:
            pars['text'] = titulo
        consulta = '&'.join(k + '=' + q(v, safe='') for k, v in pars.items())
        el['href'] = f'{partes.scheme}://{partes.netloc}{partes.path}?{consulta}'
    # assunto e corpo dos e-mails (mailto) no idioma da página
    MT = dic.get('mailto', {})
    for el in sopa.find_all(True):
        for a in ('href', 'action'):
            h = el.get(a)
            if not h or not h.startswith('mailto:') or '?' not in h:
                continue
            dest, consulta = h.split('?', 1)
            pars = parse_qsl(consulta, keep_blank_values=True)
            novos = []
            for k, v in pars:
                if k in ('subject', 'body'):
                    if v in MT:
                        v = MT[v]
                    else:
                        faltas.setdefault('mailto: ' + v[:80], set()).add(caminho)
                novos.append(k + '=' + q(v, safe=''))
            el[a] = dest + '?' + '&'.join(novos)
    # blocos opacos com tradução própria: código (pre) e rótulos de desenhos (svg)
    PRE = dic.get('pre', {})
    for el in sopa.find_all('pre'):
        k = el.get_text()
        if k in PRE and PRE[k] is not None:
            (el.find('code') or el).string = PRE[k]
    SVG = dic.get('svg', {})
    for el in sopa.select('svg text, svg title, svg tspan'):
        if el.find(True):
            continue
        k = norm(el.get_text())
        if k in SVG and SVG[k] is not None:
            el.string = SVG[k]
    # scripts embutidos
    for s in sopa.find_all('script'):
        if s.string:
            s.string = aplicar_js(s.string, dic.get('js', {}))
    return inserir_extras(str(sopa), caminho, lang)


def aplicar_js(codigo, js):
    for velho in sorted(js, key=len, reverse=True):
        if js[velho] is not None:
            codigo = codigo.replace(velho, js[velho])
    return codigo


def carregar(lang):
    p = os.path.join(RAIZ, 'i18n', lang + '.json')
    if not os.path.exists(p):
        return {'textos': {}, 'js': {}}
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def extrair():
    vistos = {}
    for c in PAGINAS:
        bruto = re.sub(re.escape(MARCA_INI) + r'.*?' + re.escape(MARCA_FIM), '', ler(c), flags=re.S)
        sopa = BeautifulSoup(bruto, 'html.parser')
        for t in textos_da_pagina(sopa):
            vistos.setdefault(t, []).append(c)
    out = [{'pt': k, 'paginas': sorted(set(v))} for k, v in vistos.items()]
    gravar('i18n/_segmentos.json', json.dumps(out, ensure_ascii=False, indent=1))
    print(len(out), 'textos únicos;', sum(len(k.split()) for k in vistos), 'palavras')


def gerar():
    ok = True
    for lang in IDIOMAS:
        dic = carregar(lang)
        faltas = {}
        for c in PAGINAS:
            gravar(f'{lang}/{c}', traduzir_pagina(c, lang, dic, faltas))
        for s in SCRIPTS:
            gravar(f'{lang}/{s}', aplicar_js(ler(s), dic.get('js', {})))
        if faltas:
            ok = False
            print(f'[{lang}] {len(faltas)} textos sem tradução:')
            for k, v in list(faltas.items())[:40]:
                print('   ', sorted(v), '|', k[:120])
    # versão em português: só hreflang e seletor
    for c in PAGINAS:
        gravar(c, inserir_extras(ler(c), c, 'pt-BR'))
    print('ok' if ok else 'gerado com pendências')


if __name__ == '__main__':
    {'extrair': extrair, 'gerar': gerar}[sys.argv[1] if len(sys.argv) > 1 else 'gerar']()
