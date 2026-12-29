#!/usr/bin/env python3
"""Ajustes de SEO em todas as páginas do site (idempotente).

Uso (na raiz do repositório):  python3 aplicar_seo.py
Rode depois de qualquer gerador (séries, novidades, práticas, aulas, vídeos,
i18n/construir.py) e antes de gerar_sitemap.py.

O que faz, sempre entre as marcas <!--seo:inicio--> e <!--seo:fim--> no <head>:
- Dados estruturados (JSON-LD): Pessoa e Site na página inicial (e nas versões
  en/es/it); Artigo nos guias de Novidades, aulas e práticas; lista de vídeos
  (VideoObject) na página Vídeos.
- Cartão de compartilhamento (Open Graph e X) onde faltava, com a imagem de Aulas.
- noindex nas páginas antigas ou de demonstração que não devem aparecer na busca.
Datas de publicação e de atualização vêm do histórico do git; sem histórico,
ficam de fora.
"""
import html, json, os, re, subprocess

RAIZ = os.path.dirname(os.path.abspath(__file__))
SITE = "https://serufo.github.io"
INICIO, FIM = "<!--seo:inicio-->", "<!--seo:fim-->"
PESSOA_ID = SITE + "/#pessoa"
SITE_ID = SITE + "/#site"

# Páginas que ficam no ar, mas fora da busca (antigas, testes ou de outros projetos)
NOINDEX = {
    "index2.html", "carol.html", "luciano.html", "atendimento.html",
    "SBIS/index.html", "SBIS/index2.html", "SBIS/index3.html", "SBIS/pessoal.html",
    "samia/index.html", "samia/simple.html", "samia/teste.html",
}
IGNORAR_DIRS = {".git", "assets", "i18n", "textos", "slides-series",
                "serie-ia-de-confianca", "dashboard", "__pycache__"}

PESSOA = {
    "@type": "Person",
    "@id": PESSOA_ID,
    "name": "José Carlos Serufo Filho",
    "alternateName": "Serufo",
    "url": SITE + "/",
    "jobTitle": "Professor e pesquisador em Inteligência Artificial e Informática em Saúde",
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "Universidade Federal de Minas Gerais (UFMG)"},
    "knowsAbout": ["Inteligência Artificial", "Informática em Saúde", "IA responsável",
                   "Ciência de Dados", "Agentes de IA", "Aprendizado de Máquina"],
    "sameAs": [
        "http://lattes.cnpq.br/6493186083666611",
        "https://orcid.org/0000-0002-5758-687X",
        "https://github.com/serufo",
        "https://www.linkedin.com/in/jose-carlos-serufo-filho-01372825",
        "https://www.instagram.com/serufo/",
        "https://www.threads.net/@serufo",
        "https://www.youtube.com/@serufoia",
        "https://x.com/serufoia",
    ],
}
AUTOR = {"@type": "Person", "@id": PESSOA_ID, "name": PESSOA["name"], "url": SITE + "/"}


def url_publica(rel):
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return f"{SITE}/{rel[:-len('index.html')]}"
    return f"{SITE}/{rel}"


def meta(cabeca, nome):
    """Conteúdo de <meta name|property="nome">, com os atributos em qualquer ordem."""
    for tag in re.findall(r"<meta\b[^>]*>", cabeca, re.I):
        attrs = dict((k.lower(), v) for k, v in re.findall(r'([\w:-]+)="([^"]*)"', tag))
        if (attrs.get("name") or attrs.get("property") or "").lower() == nome.lower():
            return html.unescape(attrs.get("content", ""))
    return ""


def titulo(cabeca):
    m = re.search(r"<title>(.*?)</title>", cabeca, re.S)
    return html.unescape(m.group(1).strip()) if m else ""


_GRANDES = None


def commits_grandes():
    """Commits que mexeram em mais de 40 páginas de uma vez (menu, tema, rodapé, este script).

    Eles não contam como atualização do conteúdo, senão todas as páginas teriam a mesma data.
    """
    global _GRANDES
    if _GRANDES is None:
        _GRANDES = set()
        try:
            saida = subprocess.run(["git", "log", "--format=@%H", "--name-only", "--", "*.html"],
                                   cwd=RAIZ, capture_output=True, text=True, timeout=120).stdout
        except (OSError, subprocess.SubprocessError):
            return _GRANDES
        for bloco in saida.split("@")[1:]:
            linhas = [l for l in bloco.splitlines() if l.strip()]
            if len(linhas) - 1 > 40:
                _GRANDES.add(linhas[0])
    return _GRANDES


def datas_git(rel):
    """(primeira publicação, última mudança de conteúdo) em ISO 8601, pelo git; (None, None) sem histórico."""
    try:
        saida = subprocess.run(["git", "log", "--follow", "-M90%", "--format=%H %cI", "--", rel],
                               cwd=RAIZ, capture_output=True, text=True, timeout=30).stdout.split("\n")
    except (OSError, subprocess.SubprocessError):
        return None, None
    commits = [l.split() for l in saida if l.strip()]
    if not commits:
        return None, None
    criado = commits[-1][1]
    grandes = commits_grandes()
    mudado = next((d for h, d in commits if h not in grandes), criado)
    return criado, mudado


def ld(obj):
    texto = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    texto = texto.replace("</", "<\\/")  # nunca fecha o <script> por engano
    return f'<script type="application/ld+json">{texto}</script>'


def tipo_de(rel):
    if rel in ("index.html", "en/index.html", "es/index.html", "it/index.html"):
        return "inicio"
    if rel == "videos/index.html":
        return "videos"
    partes = rel.split("/")
    if partes[0] in ("en", "es", "it"):
        partes = partes[1:]
    if partes[-1] == "index.html" and len(partes) <= 2 and partes[0] not in ("aulas",):
        return None  # índices de seção
    if partes[0] == "novidades" and partes[-1] != "index.html":
        return "artigo"
    if partes[0] == "praticas" and len(partes) == 2 and partes[1] != "index.html":
        return "artigo"
    if partes[0] == "aulas" and (partes[-1].startswith("aula-") or partes[1] == "bert"
                                 or (partes[1] == "informatica-em-saude" and partes[-1] != "index.html")):
        return "artigo"
    return None


# Imagens de compartilhamento próprias (apps de Práticas)
OG_PAGINA = {
    "praticas/apps/recursos-streamlit.html": "recursos-streamlit.jpg",
    "praticas/apps/painel-vendas.html": "painel-vendas.jpg",
    "praticas/apps/limiar-triagem.html": "limiar-triagem.jpg",
    "UNIMED/predrift.html": "predrift.jpg",
    "praticas/patrulha-antidengue.html": "patrulha-antidengue.jpg",
    "praticas/patrulha-antidengue-2.html": "patrulha-antidengue-2.jpg",
    "praticas/patrulha-antidengue-3.html": "patrulha-antidengue-3.jpg",
    "praticas/patrulha-antidengue-3-realismo.html": "patrulha-antidengue-3.jpg",
    "praticas/patrulha-antidengue-3-realista.html": "patrulha-antidengue-3.jpg",
    "praticas/patrulha-antidengue-texturas.html": "patrulha-antidengue-3.jpg",
    "praticas/patrulha-antidengue-bairro-real.html": "patrulha-antidengue-3.jpg",
    "praticas/avatar-3d.html": "avatar-3d.jpg",
}


def blocos_para(rel, cabeca):
    blocos = []
    t, desc, url = titulo(cabeca), meta(cabeca, "description"), url_publica(rel)
    if "noindex" in meta(cabeca, "robots"):
        return blocos  # já fora da busca (ex.: 404.html, dashboard)
    if rel in NOINDEX:
        blocos.append('<meta name="robots" content="noindex, follow">')
        return blocos
    # Cartão de compartilhamento onde faltava
    if not meta(cabeca, "og:image") and t:
        og_t = meta(cabeca, "og:title") or t
        og_d = meta(cabeca, "og:description") or desc
        img = SITE + "/assets/og/" + OG_PAGINA.get(rel, "aulas.jpg")
        if not meta(cabeca, "og:title"):
            blocos.append(f'<meta property="og:title" content="{html.escape(og_t)}">')
        if not meta(cabeca, "og:description") and og_d:
            blocos.append(f'<meta property="og:description" content="{html.escape(og_d)}">')
        if not meta(cabeca, "og:url"):
            blocos.append(f'<meta property="og:url" content="{url}">')
        if not meta(cabeca, "og:type"):
            blocos.append('<meta property="og:type" content="article">')
        blocos += [f'<meta property="og:image" content="{img}">',
                   '<meta property="og:image:width" content="1200">',
                   '<meta property="og:image:height" content="630">']
        if not meta(cabeca, "twitter:card"):
            blocos += ['<meta name="twitter:card" content="summary_large_image">',
                       f'<meta name="twitter:image" content="{img}">']
    tipo = tipo_de(rel)
    lang = (re.search(r'<html[^>]*\blang="([^"]+)"', cabeca) or [None, "pt-BR"])[1]
    if tipo == "inicio":
        site = {"@type": "WebSite", "@id": SITE_ID, "name": "Serufo", "url": SITE + "/",
                "inLanguage": ["pt-BR", "en", "es", "it"], "publisher": {"@id": PESSOA_ID}}
        blocos.append(ld({"@context": "https://schema.org", "@graph": [PESSOA, site]}))
    elif tipo == "artigo" and t:
        criado, mudado = datas_git(rel)
        artigo = {"@context": "https://schema.org", "@type": "Article",
                  "headline": re.sub(r"\s*\|\s*.*$", "", t)[:110],
                  "description": desc, "url": url, "mainEntityOfPage": url,
                  "inLanguage": lang, "author": AUTOR, "publisher": AUTOR,
                  "image": meta(cabeca, "og:image") or SITE + "/assets/og/aulas.jpg"}
        if criado:
            artigo["datePublished"] = criado
            artigo["dateModified"] = mudado
        if not desc:
            del artigo["description"]
        blocos.append(ld(artigo))
    elif tipo == "videos":
        try:
            with open(os.path.join(RAIZ, "videos", "videos.json"), encoding="utf-8") as f:
                dados = json.load(f)
        except OSError:
            dados = {"series": []}
        itens = []
        for s in dados.get("series", []):
            for v in s.get("videos", []):
                d = v.get("data", "")
                try:
                    dia, mes, ano = d.split("/")
                except ValueError:
                    continue  # sem data de publicação o Google ignora o vídeo
                itens.append({"@type": "VideoObject", "name": v["titulo"],
                              "description": f'{s.get("nome", "Vídeo")}: {v["titulo"]}',
                              "thumbnailUrl": f'https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg',
                              "uploadDate": f"{ano}-{mes}-{dia}",
                              "embedUrl": f'https://www.youtube.com/embed/{v["id"]}',
                              "url": f'https://www.youtube.com/shorts/{v["id"]}',
                              "author": AUTOR})
        if itens:
            blocos.append(ld({"@context": "https://schema.org", "@type": "ItemList",
                              "itemListElement": [dict(position=i, item=x) | {"@type": "ListItem"}
                                                  for i, x in enumerate(itens, 1)]}))
    return blocos


def aplicar(caminho, rel):
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    if 'http-equiv="refresh"' in texto[:4000] or "</head>" not in texto:
        return False
    sem = re.sub(re.escape(INICIO) + r".*?" + re.escape(FIM) + r"\n?", "", texto, flags=re.S)
    cabeca = sem.split("</head>", 1)[0]
    blocos = blocos_para(rel, cabeca)
    novo = sem
    if blocos:
        trecho = INICIO + "\n" + "\n".join(blocos) + "\n" + FIM + "\n"
        novo = sem.replace("</head>", trecho + "</head>", 1)
    if novo != texto:
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(novo)
        return True
    return False


def main():
    mudou = 0
    for raiz, dirs, arquivos in os.walk(RAIZ):
        dirs[:] = sorted(d for d in dirs if d not in IGNORAR_DIRS and not d.startswith("."))
        for nome in sorted(arquivos):
            if nome.endswith(".html"):
                caminho = os.path.join(raiz, nome)
                rel = os.path.relpath(caminho, RAIZ).replace(os.sep, "/")
                if aplicar(caminho, rel):
                    mudou += 1
    print(f"aplicar_seo: {mudou} páginas atualizadas")


if __name__ == "__main__":
    main()
