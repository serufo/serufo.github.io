#!/usr/bin/env python3
"""Gera sitemap.xml a partir das páginas públicas existentes no site.

Uso (na raiz do repositório):  python3 gerar_sitemap.py

Inclui: home, consultoria, aulas, ia-sem-complicacao,
series/ (índice, páginas de série e páginas de episódio *-epN.html),
novidades/ (índice e textos) e as versões en/es/it que existirem
(home, consultoria e aulas — decisão de 22/12/2026: idiomas enxutos).
Exclui: páginas com noindex (veja aplicar_seo.py), dashboard, páginas pessoais/legado (carol, luciano, samia,
SBIS, UNIMED, index2) e páginas de redirecionamento (meta refresh).
Rode depois de criar/remover qualquer página pública e inclua o
sitemap.xml no push.
"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://serufo.github.io"
EXCLUIR_DIRS = {"dashboard", "samia", "SBIS", "UNIMED", "assets", "i18n",
                "slides-series", "serie-ia-de-confianca", "textos", "__pycache__"}
EXCLUIR_ARQUIVOS = {"carol.html", "luciano.html", "index2.html", "atendimento.html"}


def url_de(rel):
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return f"{SITE}/{rel[:-len('index.html')]}"
    return f"{SITE}/{rel}"


def eh_redirect(caminho):
    """Redirecionamentos e páginas com noindex ficam fora do sitemap."""
    try:
        with open(caminho, encoding="utf-8", errors="ignore") as f:
            inicio = f.read(8000)
    except OSError:
        return True
    return ('http-equiv="refresh"' in inicio
            or re.search(r'<meta\s+name="robots"\s+content="[^"]*noindex', inicio) is not None)


def ultima_mudanca(rel):
    """Data (aaaa-mm-dd) da última mudança de conteúdo, sem contar mudanças em massa; vazio sem git."""
    import aplicar_seo
    _, mudado = aplicar_seo.datas_git(rel)
    return mudado[:10] if mudado else ""


def main():
    # ajustes de SEO (dados estruturados, cartões, noindex) antes de listar as páginas
    import aplicar_seo
    aplicar_seo.main()
    import aplicar_conta_menu  # botão de conta no menu das páginas regeradas
    aplicar_conta_menu.rodar()
    import aplicar_v2  # visual novo e menu em grupos (nova versão do site)
    aplicar_v2.rodar()
    urls = []
    for raiz, dirs, arquivos in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in EXCLUIR_DIRS and not d.startswith(".")]
        for nome in sorted(arquivos):
            if not nome.endswith(".html") or nome in EXCLUIR_ARQUIVOS:
                continue
            caminho = os.path.join(raiz, nome)
            rel = os.path.relpath(caminho, BASE)
            if eh_redirect(caminho):
                continue
            urls.append((url_de(rel), ultima_mudanca(rel)))
    # ordem estável: pt primeiro (home, seções), depois idiomas
    def chave(item):
        u = item[0]
        idioma = 1 if re.search(r"/(en|es|it)/", u) else 0
        return (idioma, u)
    urls.sort(key=chave)
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    linhas += [f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>" if d
               else f"  <url><loc>{u}</loc></url>" for u, d in urls]
    linhas.append("</urlset>")
    with open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(f"sitemap.xml: {len(urls)} URLs")


if __name__ == "__main__":
    main()
