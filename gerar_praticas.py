# -*- coding: utf-8 -*-
import posixpath
"""Gera a seção Práticas (praticas/) a partir dos notebooks em praticas/notebooks/.

Uso:
    python3 gerar_praticas.py                     # gera as páginas
    python3 gerar_praticas.py importar PASTA      # copia os .ipynb executados de PASTA
                                                  # (com as imagens reduzidas) e gera

Cada notebook vira uma página com o código já executado (textos, código,
tabelas, gráficos estáticos e gráficos Plotly interativos) e os botões
"Abrir no Colab" e "Baixar". Os metadados de cada notebook ficam em
nb.metadata["serufo"] (titulo, nivel, trilha, ordem, resumo, topicos,
tempo, ferramentas). Para acrescentar um notebook, salve o .ipynb executado
em praticas/notebooks/ com esses metadados e rode este script.
Os apps (Streamlit) ficam em APPS, mais abaixo; os que rodam no navegador
usam o stlite e ficam em praticas/apps/.
"""
import base64
import glob
import html
import io
import json
import os
import re
import shutil
import sys

import nbformat
from nbconvert.filters.markdown import markdown2html
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer, get_lexer_by_name

from gerar_portfolio import moldura, CSS_COMUM

RAIZ = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(RAIZ, "praticas")
NBS = os.path.join(PASTA, "notebooks")
IMGS = os.path.join(PASTA, "img")
REPO = "serufo/serufo.github.io"
RAMO = "main"
STLITE = "1.8.1"
KATEX = "0.16.9"
e = html.escape

TRILHAS = {
    "base": {"nome": "Trilha base", "ic": "fa-route",
             "desc": "Do primeiro comando em Python à rede neural, à busca semântica e aos painéis interativos, um passo de cada vez."},
    "saude": {"nome": "Saúde", "ic": "fa-heart-pulse",
              "desc": "Tratamento de dados, dados sintéticos, IA responsável e experimentos bem feitos: k-fold, todas as métricas, desbalanceamento, imputação, seleção de variáveis e busca de algoritmos, sem vazamento de dados."},
    "empresarial": {"nome": "Empresarial", "ic": "fa-briefcase",
                    "desc": "As dores mais comuns das empresas: business intelligence, atendimento ao cliente, classificação, padrões de clientes, recomendação e previsão."},
    "ia-do-zero": {"nome": "Engenharia de IA do zero", "ic": "fa-microchip",
                   "desc": "A versão em português do curso AI Engineering from Scratch: da matemática aos agentes, cada algoritmo construído do zero antes de usar a biblioteca."},
    "r": {"nome": "Em R", "ic": "fa-chart-area",
          "desc": "Os mesmos conceitos na linguagem R, com ggplot2 e dplyr, a partir das aulas de ciência de dados para engenharia de produção."},
}
NIVEIS = ["Básico", "Intermediário", "Avançado"]
GRUPOS_SAUDE = [
    ("Estudos de caso", "dados, métricas e experimentos bem feitos", (1, 7)),
    ("Laboratórios de IA generativa na pesquisa clínica", "da disciplina da pós-graduação da Faculdade de Medicina da UFMG", (8, 12)),
    ("Das aulas de Sistemas de Informação Biomédicos e da pós em computação", "dados públicos, apoio à decisão e modelos de fundação", (13, 15)),
]

APPS = [
    {"id": "conectecsus", "nome": "ConecteCSUS", "tipo": "externo",
     "url": "https://conectecsus.streamlit.app/", "ic": "fa-hospital",
     "desc": "App em Streamlit publicado no Streamlit Community Cloud.",
     "nota": "Abre no Streamlit Community Cloud. Se o app estiver parado, ele leva alguns segundos para acordar."},
    {"id": "recursos-streamlit", "nome": "Recursos do Streamlit", "tipo": "stlite",
     "arquivo": "recursos_streamlit.py", "requisitos": ["plotly", "altair"], "ic": "fa-shapes",
     "repo": "https://github.com/serufo/serufo-streamlit-app", "trilha": "14-graficos-interativos-e-paineis",
     "desc": "Um tour em 10 páginas pelos recursos do Streamlit: texto, dados, gráficos, entradas, layout, estado, formulários, status, chat e um mini painel de saúde, cada um com o código ao lado.",
     "nota": "Roda no seu navegador, sem servidor. Na primeira vez leva uns 20 a 40 segundos para carregar."},
    {"id": "predrift", "nome": "PREDRIFT", "tipo": "site",
     "url": "../UNIMED/predrift.html", "ic": "fa-wave-square",
     "desc": "Prova de conceito de predição de desfechos clínicos resistente a mudanças nos dados ao longo do tempo (drift), com monitor de drift, lista de pacientes e validação. Dados sintéticos.",
     "nota": "Página interativa do próprio site."},
    {"id": "avatar-3d", "nome": "Avatar 3D com Three.js", "tipo": "site",
     "url": "avatar-3d.html", "ic": "fa-cube",
     "desc": "O meu avatar em 3D, girando com o dedo no navegador: uma demonstração de Three.js e do formato GLB numa página estática do GitHub Pages, com o fluxo da imagem ao 3D e o código mínimo.",
     "nota": "Página interativa do próprio site. Funciona no celular."},
    {"id": "patrulha-antidengue", "nome": "Patrulha Antidengue", "tipo": "site",
     "url": "patrulha-antidengue.html", "ic": "fa-mosquito",
     "desc": "Jogo 2D educativo contra o mosquito da dengue: acabe com a água parada em pneus, baldes, vasos e calhas com a bomba de larvicida e derrube os mosquitos com o fumacê, ao longo de 5 semanas de chuva.",
     "nota": "Jogo do próprio site, desenhado em código. Funciona no celular e em tela cheia."},
    {"id": "patrulha-antidengue-2", "nome": "Patrulha Antidengue 2: vista de cima", "tipo": "site",
     "url": "patrulha-antidengue-2.html", "ic": "fa-map-location-dot",
     "desc": "A versão 2 do jogo, com o bairro visto de cima: ande por 12 quarteirões, ache os focos pelo mapa e use o caminhão do fumacê só nos surtos, como recomenda o Ministério da Saúde.",
     "nota": "Jogo do próprio site. No celular, use o joystick e a tela cheia."},
    {"id": "patrulha-antidengue-3", "nome": "Patrulha Antidengue 3: a cidade em 3D", "tipo": "site",
     "url": "patrulha-antidengue-3.html", "ic": "fa-city",
     "desc": "A versão 3 do jogo, em 3D com Three.js: 5 missões pela cidade, cada foco resolvido do jeito certo, níveis, conquistas e um modo de vistoria de 10 minutos na sua casa de verdade que dá bônus no jogo.",
     "nota": "Jogo do próprio site, em 3D. No celular, use o joystick e a tela cheia."},
    {"id": "patrulha-antidengue-3-realismo", "nome": "Patrulha Antidengue 3: a cidade em 3D com realismo", "tipo": "site",
     "url": "patrulha-antidengue-3-realismo.html", "ic": "fa-sun",
     "desc": "A mesma versão 3 em 3D, com realismo leve: texturas de grama, asfalto, telha e parede geradas por código, céu com sol e nuvens, pólen no ar e qualidade que se ajusta sozinha ao aparelho. A versão 3 original continua na página dela.",
     "nota": "Jogo do próprio site, em 3D com realismo adaptativo. No celular, use o joystick e a tela cheia; se apertar, a qualidade cai sozinha antes de travar."},
    {"id": "patrulha-antidengue-3-realista", "nome": "Patrulha Antidengue 3 Realista", "tipo": "site",
     "url": "patrulha-antidengue-3-realista.html", "ic": "fa-house-chimney",
     "desc": "A versão 3 com visual mais realista, feita dentro do código do jogo: casas geradas por código, materiais com relevo, céu e luz pela hora de cada missão, nuvens, partículas na placa de vídeo e cor de cinema. As mesmas missões e o mesmo mural do jogo 3.",
     "nota": "Jogo do próprio site, em 3D. Escolha a qualidade no botão de velocímetro; no automático, ela cai sozinha se o celular apertar."},
    {"id": "patrulha-antidengue-texturas", "nome": "Patrulha Antidengue com texturas", "tipo": "site",
     "url": "patrulha-antidengue-texturas.html", "ic": "fa-layer-group",
     "desc": "A versão 3 com texturas reais de licença livre: reboco, telha, asfalto, calçada e grama fotografados, com relevo e rugosidade, luz de céus fotografados, sombra das casas e vaso, garrafa e poste em 3D real. As mesmas missões e o mesmo mural do jogo 3.",
     "nota": "Jogo do próprio site, em 3D. Escolha a qualidade no botão de velocímetro; no Leve, as texturas não são baixadas e o jogo fica leve como o jogo 3."},
    {"id": "patrulha-antidengue-bairro-real", "nome": "Patrulha Antidengue bairro real", "tipo": "site",
     "url": "patrulha-antidengue-bairro-real.html", "ic": "fa-tree",
     "desc": "A versão 3 mais realista: no nível Alta, árvores com folhas e casca fotografadas, arbustos e vaso reais, agente com corpo de gente e uma rua brasileira com caixas d'água, fios nos postes, poças, umidade nas paredes e carros parados, além de acabamento de imagem e texturas 2K. As mesmas missões e o mesmo mural do jogo 3.",
     "nota": "Jogo do próprio site, em 3D. A camada realista só aparece na Alta; Leve e Média ficam como na versão com texturas, e no automático a qualidade cai sozinha se o aparelho apertar."},
    {"id": "globin", "nome": "GLOBIN: o app em forma de jogo", "tipo": "site",
     "url": "../globin/#demo", "ic": "fa-gamepad",
     "desc": "Demonstração clicável do GLOBIN, o app com avatar para jovens com doença falciforme: abra o app, escolha o avatar, converse com o guia e registre ânimo, água e dor, ganhando Gloedas a cada passo.",
     "nota": "Página do próprio site, com as telas reais do app e telas recriadas. Funciona no celular."},
    {"id": "painel-vendas", "nome": "Painel de vendas", "tipo": "stlite",
     "arquivo": "painel_vendas.py", "requisitos": ["plotly"], "ic": "fa-chart-line",
     "trilha": "e1-bi-painel-de-vendas",
     "desc": "Business intelligence com filtros de período, loja, canal e categoria, cartões de indicadores e gráficos interativos. Dados fictícios.",
     "nota": "Roda no seu navegador, sem servidor. Na primeira vez leva uns 20 a 40 segundos para carregar."},
    {"id": "limiar-triagem", "nome": "Explorador de limiar de triagem", "tipo": "stlite",
     "arquivo": "limiar_triagem.py", "requisitos": ["plotly", "scikit-learn"], "ic": "fa-sliders",
     "trilha": "s3-triagem-cancer-de-mama",
     "desc": "Mova o limiar de decisão e a prevalência e veja sensibilidade, especificidade, VPP e VPN mudarem. Material didático, não é ferramenta clínica.",
     "nota": "Roda no seu navegador, sem servidor. Na primeira vez leva uns 20 a 40 segundos para carregar."},
]


# ---------------------------------------------------------------- importar
def reduzir_png(b64, largura_max=1000):
    from PIL import Image
    im = Image.open(io.BytesIO(base64.b64decode(b64)))
    if im.width > largura_max:
        im = im.resize((largura_max, round(im.height * largura_max / im.width)), Image.LANCZOS)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA")
    im = im.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = io.BytesIO()
    im.save(out, format="PNG", optimize=True)
    return base64.b64encode(out.getvalue()).decode("ascii")


def importar(origem):
    os.makedirs(NBS, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(origem, "*.ipynb"))):
        nb = nbformat.read(f, 4)
        for c in nb.cells:
            for o in c.get("outputs", []):
                d = o.get("data", {})
                if "image/png" in d:
                    d["image/png"] = reduzir_png(d["image/png"])
                    o.get("metadata", {}).pop("image/png", None)
        nbformat.write(nb, os.path.join(NBS, os.path.basename(f)))
        print("importado:", os.path.basename(f))


# ---------------------------------------------------------------- leitura
def carregar():
    lista = []
    for f in sorted(glob.glob(os.path.join(NBS, "*.ipynb"))):
        nb = nbformat.read(f, 4)
        m = dict(nb.metadata.get("serufo", {}))
        if not m:
            continue
        m["slug"] = os.path.splitext(os.path.basename(f))[0]
        m["nb"] = nb
        h1 = ""
        for c in nb.cells:
            if c.cell_type == "markdown" and c.source.lstrip().startswith("# "):
                h1 = c.source.lstrip().splitlines()[0][2:].strip()
                break
        m["num"] = h1.split("·")[0].strip() if "·" in h1 else str(m.get("ordem", ""))
        lista.append(m)
    ordem_trilha = {"base": 0, "saude": 1, "empresarial": 2, "r": 3, "ia-do-zero": 4}
    lista.sort(key=lambda m: (ordem_trilha.get(m["trilha"], 9), m["ordem"]))
    return lista


def url_colab(slug):
    return f"https://colab.research.google.com/github/{REPO}/blob/{RAMO}/praticas/notebooks/{slug}.ipynb"


def url_github(slug):
    return f"https://github.com/{REPO}/blob/{RAMO}/praticas/notebooks/{slug}.ipynb"


# ---------------------------------------------------------------- markdown
CODIGO_MD = re.compile(r"(```.*?```|`[^`\n]*`)", re.S)
MATEMATICA = re.compile(r"\$\$(.+?)\$\$|(?<![\\A-Za-z0-9$])\$(?![\s$])([^$\n]+?)(?<![\s\\])\$(?![0-9])", re.S)


def md_para_html(fonte):
    formulas = []

    def guarda(m):
        if m.group(1) is not None:
            formulas.append(("bloco", m.group(1)))
        else:
            formulas.append(("linha", m.group(2)))
        return f"MATEMATICA{len(formulas) - 1}FIM"

    partes = CODIGO_MD.split(fonte)
    fonte = "".join(p if CODIGO_MD.fullmatch(p) else MATEMATICA.sub(guarda, p) for p in partes)
    h = markdown2html(fonte)
    h = re.sub(r'<a class="anchor-link" href="[^"]*">&#182;</a>', "", h)

    def volta(m):
        tipo, tex = formulas[int(m.group(1))]
        if tipo == "bloco":
            return f'<span class="nb-mat nb-mat-bloco">\\[{e(tex)}\\]</span>'
        return f'<span class="nb-mat">\\({e(tex)}\\)</span>'

    h = re.sub(r"MATEMATICA(\d+)FIM", volta, h)
    # tabelas do markdown com rolagem no celular
    h = h.replace("<table>", '<div class="nb-tabela"><table>').replace("</table>", "</table></div>")
    # links externos em nova aba
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', h)
    return h, bool(formulas)


def ancora(texto, usados):
    t = html.unescape(re.sub(r"<[^>]+>", "", texto)).lower()
    t = (t.replace("á", "a").replace("à", "a").replace("â", "a").replace("ã", "a").replace("é", "e")
         .replace("ê", "e").replace("í", "i").replace("ó", "o").replace("ô", "o").replace("õ", "o")
         .replace("ú", "u").replace("ç", "c"))
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60] or "secao"
    base, n = t, 2
    while t in usados:
        t = f"{base}-{n}"
        n += 1
    usados.add(t)
    return t


# ---------------------------------------------------------------- saídas
ANSI = re.compile(r"\x1b\[[0-9;]*m")
FORMATADOR = HtmlFormatter(nowrap=True)
LEXER = PythonLexer()


def limpar_html_saida(h):
    h = re.sub(r"<style[^>]*>.*?</style>", "", h, flags=re.S)
    h = re.sub(r"<script.*?</script>", "", h, flags=re.S)
    return f'<div class="nb-tabela nb-df">{h}</div>'


def render_saidas(cel, slug, cont):
    blocos = []
    stdout = []

    def despeja():
        if stdout:
            blocos.append(f'<pre class="nb-texto">{e(ANSI.sub("", "".join(stdout)))}</pre>')
            stdout.clear()

    for o in cel.get("outputs", []):
        tipo = o.get("output_type")
        if tipo == "stream":
            if o.get("name") == "stdout":
                stdout.append(o.get("text", ""))
            continue
        despeja()
        if tipo == "error":
            continue
        d = o.get("data", {})
        if "application/vnd.plotly.v1+json" in d:
            cont["fig"] += 1
            fid = f"fig{cont['fig']}"
            fig = d["application/vnd.plotly.v1+json"]
            dados = json.dumps({"data": fig.get("data", []), "layout": fig.get("layout", {})},
                               ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            alt = ""
            try:
                alt = fig["layout"]["title"]["text"]
            except (KeyError, TypeError):
                pass
            blocos.append(f'<figure class="nb-figura nb-plotly" data-fig="{fid}" role="img" aria-label="{e(alt or "Gráfico interativo")}">'
                          f'<div class="nb-plotly-alvo"><span class="nb-carregando">Carregando gráfico interativo…</span></div></figure>'
                          f'<script type="application/json" id="{fid}">{dados}</script>')
        elif "image/png" in d:
            cont["img"] += 1
            nome = f"{cont['img']:02d}.png"
            pasta = os.path.join(IMGS, slug)
            os.makedirs(pasta, exist_ok=True)
            with open(os.path.join(pasta, nome), "wb") as f:
                f.write(base64.b64decode(d["image/png"]))
            from PIL import Image
            with Image.open(os.path.join(pasta, nome)) as im:
                w, h = im.size
            blocos.append(f'<figure class="nb-figura"><img src="img/{slug}/{nome}" alt="Gráfico gerado pelo código acima" '
                          f'width="{w}" height="{h}" loading="lazy" decoding="async"></figure>')
        elif "text/html" in d:
            blocos.append(limpar_html_saida("".join(d["text/html"]) if isinstance(d["text/html"], list) else d["text/html"]))
        elif "text/plain" in d:
            blocos.append(f'<pre class="nb-texto">{e(ANSI.sub("", d["text/plain"]))}</pre>')
    despeja()
    return "".join(blocos)


# ---------------------------------------------------------------- página do notebook
CSS_NB = CSS_COMUM + r"""
.nb-hero{padding-bottom:36px}
.nb-migalha{font-size:.88rem;color:var(--text-muted);margin-bottom:14px}
.nb-migalha a{color:var(--secondary);font-weight:600}
.nb-meta{list-style:none;display:flex;flex-wrap:wrap;gap:8px 18px;margin:18px 0 0;padding:0;font-size:.9rem;color:var(--text-muted)}
.nb-meta i{color:var(--secondary);margin-right:6px}
.nb-ferr{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}
.nb-secao{padding-top:32px}
.nb-grade{display:grid;grid-template-columns:minmax(0,1fr);gap:28px}
@media (min-width:1100px){.nb-grade{grid-template-columns:230px minmax(0,1fr)}.nb-indice{position:sticky;top:calc(var(--header-height) + 16px);align-self:start;max-height:calc(100vh - var(--header-height) - 32px);overflow:auto}}
.nb-indice details{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:12px 14px}
.nb-indice summary{cursor:pointer;font-weight:700;color:var(--text);font-size:.95rem}
.nb-indice ol{margin:10px 0 0;padding-left:18px;font-size:.88rem;line-height:1.45}
.nb-indice li{margin:6px 0}
.nb-indice a{color:var(--text-muted)}
.nb-indice a:hover,.nb-indice a.ativo{color:var(--secondary)}
.nb-corpo{min-width:0;max-width:900px}
.nb-md{color:var(--text);line-height:1.7;font-size:1.02rem}
.nb-md h2{font-size:clamp(1.35rem,3vw,1.7rem);margin:40px 0 12px;color:var(--text);scroll-margin-top:calc(var(--header-height) + 16px)}
.nb-md h3{font-size:1.15rem;margin:26px 0 8px;color:var(--text)}
.nb-md p,.nb-md ul,.nb-md ol{margin:0 0 12px}
.nb-md ul,.nb-md ol{padding-left:22px}
.nb-md li{margin:4px 0}
.nb-md a{color:var(--secondary);font-weight:600;text-decoration:underline;text-underline-offset:2px}
.nb-md code{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:.88em;background:rgba(var(--tint),.1);padding:1px 6px;border-radius:6px;overflow-wrap:anywhere}
.nb-md pre code{background:none;padding:0}
.nb-md pre{background:var(--bg-card);border:1px solid var(--border);border-radius:10px;padding:12px 14px;overflow:auto}
.nb-md blockquote{border-left:4px solid var(--secondary);margin:14px 0;padding:6px 14px;background:rgba(var(--tint),.06);border-radius:0 10px 10px 0}
.nb-md table,.nb-df table{border-collapse:collapse;font-size:.88rem;margin:6px 0}
.nb-md th,.nb-md td,.nb-df th,.nb-df td{border:1px solid var(--border);padding:6px 10px;text-align:left;vertical-align:top}
.nb-md th,.nb-df th{background:rgba(var(--tint),.08);font-weight:700}
.nb-df td,.nb-df th{text-align:right;white-space:nowrap}
.nb-df tbody th{text-align:left}
.nb-tabela{overflow-x:auto;max-width:100%;margin:8px 0 14px}
.nb-cod{margin:14px 0 18px}
.nb-entrada{position:relative;border:1px solid var(--border);border-radius:12px;background:#0f172a;overflow:hidden}
.nb-entrada .nb-rot{position:absolute;top:8px;left:12px;font:600 .7rem 'JetBrains Mono',ui-monospace,monospace;color:#94a3b8;letter-spacing:.04em}
.nb-copiar{all:unset;box-sizing:border-box;position:absolute;top:6px;right:8px;cursor:pointer;font-size:.75rem;font-weight:600;color:#cbd5e1;padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.08)}
.nb-copiar:hover{background:rgba(255,255,255,.18)}
.nb-copiar:focus-visible{outline:2px solid #f59e0b}
.nb-entrada pre{margin:0;padding:34px 16px 14px;overflow-x:auto;font:400 .86rem/1.6 'JetBrains Mono',ui-monospace,monospace;color:#e2e8f0;tab-size:4}
.nb-dados .nb-entrada pre{max-height:320px;overflow:auto}
.nb-saidas{margin-top:8px;padding-left:12px;border-left:3px solid rgba(var(--tint),.35)}
.nb-saidas:empty{display:none}
.nb-texto{margin:6px 0;padding:10px 12px;background:rgba(var(--tint),.05);border-radius:10px;font:400 .84rem/1.55 'JetBrains Mono',ui-monospace,monospace;color:var(--text);white-space:pre-wrap;overflow-wrap:anywhere;max-height:520px;overflow:auto}
.nb-figura{margin:10px 0;background:#fff;border-radius:12px;padding:6px;border:1px solid var(--border)}
.nb-figura img{display:block;width:100%;height:auto;max-width:900px;margin:0 auto}
.nb-plotly-alvo{min-height:380px;display:grid;place-items:center}
.nb-carregando{font-size:.85rem;color:#64748b}
.nb-mat-bloco{display:block;overflow-x:auto;margin:10px 0}
.nb-navega{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:48px}
.nb-navega a{display:block;padding:16px 18px;border:1px solid var(--border);border-radius:var(--radius);background:var(--bg-card);color:var(--text)}
.nb-navega a:hover{border-color:var(--secondary)}
.nb-navega small{display:block;color:var(--text-muted);font-size:.8rem;margin-bottom:4px}
.nb-navega b{font-size:.98rem;line-height:1.35}
.nb-navega .prox{text-align:right;grid-column:2}
.nb-aviso{margin-top:28px;font-size:.88rem;color:var(--text-muted)}
/* realce de código (Pygments) */
.nb-entrada .k,.nb-entrada .kn,.nb-entrada .kd,.nb-entrada .kc,.nb-entrada .ow{color:#c084fc}
.nb-entrada .s,.nb-entrada .s1,.nb-entrada .s2,.nb-entrada .sa,.nb-entrada .sd,.nb-entrada .si,.nb-entrada .se,.nb-entrada .sb{color:#86efac}
.nb-entrada .c,.nb-entrada .c1,.nb-entrada .cm,.nb-entrada .ch{color:#94a3b8;font-style:italic}
.nb-entrada .mi,.nb-entrada .mf,.nb-entrada .m,.nb-entrada .mh{color:#fdba74}
.nb-entrada .nf,.nb-entrada .fm{color:#7dd3fc}
.nb-entrada .nb,.nb-entrada .bp{color:#5eead4}
.nb-entrada .nc,.nb-entrada .nn{color:#fcd34d}
.nb-entrada .o,.nb-entrada .p{color:#cbd5e1}
.nb-entrada .nd{color:#f9a8d4}
[data-theme="terminal"] .nb-entrada{background:#020b03;border-color:#0f3d17}
[data-theme="terminal"] .nb-figura{border-radius:6px}
@media (max-width:560px){.nb-entrada pre{font-size:.8rem;padding:32px 12px 12px}.nb-saidas{padding-left:8px}.nb-navega{grid-template-columns:1fr}.nb-navega .prox{grid-column:1}.nb-md{font-size:1rem}}
"""

JS_NB = r"""
(function(){
  document.querySelectorAll('.nb-copiar').forEach(function(b){
    b.addEventListener('click', function(){
      var pre = b.parentElement.querySelector('pre');
      var t = pre ? pre.innerText : '';
      var ok = function(){ b.textContent = 'Copiado'; setTimeout(function(){ b.textContent = 'Copiar'; }, 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(ok, function(){});
    });
  });
  var figs = document.querySelectorAll('.nb-plotly');
  if (figs.length) {
    var carregado = null;
    var carregar = function(){
      if (!carregado) carregado = new Promise(function(ok, falha){
        var s = document.createElement('script'); s.src = 'assets/plotly.min.js'; s.onload = ok; s.onerror = falha; document.head.appendChild(s);
      });
      return carregado;
    };
    var desenhar = function(fig){
      if (fig.dataset.ok) return; fig.dataset.ok = '1';
      carregar().then(function(){
        var dados = JSON.parse(document.getElementById(fig.dataset.fig).textContent);
        var alvo = fig.querySelector('.nb-plotly-alvo'); alvo.innerHTML = ''; alvo.style.display = 'block';
        var lay = dados.layout || {}; lay.autosize = true; delete lay.width;
        window.Plotly.newPlot(alvo, dados.data, lay, {responsive:true, displaylogo:false, modeBarButtonsToRemove:['sendDataToCloud','lasso2d','select2d']});
      });
    };
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function(es){ es.forEach(function(en){ if (en.isIntersecting) { io.unobserve(en.target); desenhar(en.target); } }); }, {rootMargin:'400px'});
      figs.forEach(function(f){ io.observe(f); });
    } else figs.forEach(desenhar);
  }
  var links = Array.prototype.slice.call(document.querySelectorAll('.nb-indice a'));
  if (links.length && 'IntersectionObserver' in window) {
    var marca = new IntersectionObserver(function(es){ es.forEach(function(en){ if (en.isIntersecting) {
      links.forEach(function(a){ a.classList.toggle('ativo', a.getAttribute('href') === '#' + en.target.id); }); } }); }, {rootMargin:'-20% 0px -70% 0px'});
    document.querySelectorAll('.nb-md h2[id]').forEach(function(h){ marca.observe(h); });
  }
  var det = document.querySelector('.nb-indice details');
  if (det && window.matchMedia('(max-width:1099px)').matches) det.removeAttribute('open');
})();
"""

JS_KATEX = (f'<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/{KATEX}/katex.min.css">'
            f'<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/{KATEX}/katex.min.js"></script>'
            f'<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/{KATEX}/contrib/auto-render.min.js" '
            'onload="document.querySelectorAll(\'.nb-mat\').forEach(function(el){renderMathInElement(el,{delimiters:[{left:\'\\\\[\',right:\'\\\\]\',display:true},{left:\'\\\\(\',right:\'\\\\)\',display:false}],throwOnError:false});});"></script>')


def pagina_notebook(m, anterior, proximo):
    nb, slug = m["nb"], m["slug"]
    linguagem = nb.metadata.get("kernelspec", {}).get("language", "python").lower()
    lexer = get_lexer_by_name("r") if linguagem == "r" else LEXER
    pasta_img = os.path.join(IMGS, slug)
    if os.path.isdir(pasta_img):
        shutil.rmtree(pasta_img)
    cont = {"fig": 0, "img": 0}
    usados, indice, partes = set(), [], []
    tem_mat = False
    prereq = ""
    n_cod = 0
    primeira = True
    for c in nb.cells:
        if "selo" in c.metadata.get("tags", []):
            continue
        if c.cell_type == "markdown":
            fonte = c.source
            if primeira and fonte.lstrip().startswith("# "):
                linhas = fonte.lstrip().splitlines()[1:]
                resto = []
                for ln in linhas:
                    mm = re.match(r"\s*\*\*Nível:\*\*.*", ln)
                    if mm:
                        p = re.search(r"\*\*Pré-requisitos?:\*\*\s*(.+)$", ln)
                        if p:
                            prereq = p.group(1).strip()
                        continue
                    resto.append(ln)
                fonte = "\n".join(resto)
                primeira = False
            h, mat = md_para_html(fonte)
            tem_mat = tem_mat or mat

            def poe_id(mh):
                a = ancora(mh.group(2), usados)
                if mh.group(1) == "2":
                    indice.append((a, re.sub(r"<[^>]+>", "", mh.group(2))))
                return f'<h{mh.group(1)} id="{a}">{mh.group(2)}</h{mh.group(1)}>'

            h = re.sub(r'<h([23]) id="[^"]*">(.*?)</h\1>', poe_id, h, flags=re.S)
            partes.append(f'<div class="nb-md">{h}</div>')
        elif c.cell_type == "code":
            n_cod += 1
            cod = highlight(c.source, lexer, FORMATADOR)
            num = c.get("execution_count") or n_cod
            extra_cls = " nb-dados" if "dados" in c.metadata.get("tags", []) else ""
            partes.append(f'<div class="nb-cod{extra_cls}"><div class="nb-entrada"><span class="nb-rot">[{num}]</span>'
                          f'<button type="button" class="nb-copiar" aria-label="Copiar o código">Copiar</button>'
                          f'<pre><code>{cod}</code></pre></div>'
                          f'<div class="nb-saidas">{render_saidas(c, slug, cont)}</div></div>')
    tr = TRILHAS[m["trilha"]]
    ferr = "".join(f'<span class="tag">{e(x)}</span>' for x in m.get("ferramentas", []))
    meta = [f'<li><i class="far fa-clock" aria-hidden="true"></i>{e(m.get("tempo", ""))}</li>',
            f'<li><i class="fas fa-signal" aria-hidden="true"></i>{e(m["nivel"])}</li>']
    if prereq:
        meta.append(f'<li><i class="fas fa-list-check" aria-hidden="true"></i>Pré-requisito: {e(re.sub(r"[*_`]", "", prereq))}</li>')
    nav = '<div class="nb-navega" role="navigation" aria-label="Notebooks da trilha">'
    if anterior:
        nav += f'<a href="{anterior["slug"]}.html"><small>← Anterior</small><b>{e(anterior["num"])} · {e(anterior["titulo"])}</b></a>'
    if proximo:
        nav += f'<a class="prox" href="{proximo["slug"]}.html"><small>Próximo →</small><b>{e(proximo["num"])} · {e(proximo["titulo"])}</b></a>'
    else:
        nav += f'<a class="prox" href="./#{m["trilha"]}"><small>Fim da trilha →</small><b>Voltar a Práticas</b></a>'
    nav += "</div>"
    ind = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in indice)
    corpo = f"""
<section class="pg-hero nb-hero">
  <div class="container">
    <div class="nb-migalha" role="navigation" aria-label="Caminho"><a href="./">Práticas</a> › <a href="./#{m['trilha']}">{e(tr['nome'])}</a></div>
    <span class="badge"><i class="fas {tr['ic']}" aria-hidden="true"></i>Notebook {e(m['num'])}</span>
    <h1>{e(m['num'])} · <span>{e(m['titulo'])}</span></h1>
    <p class="lead">{e(m.get('resumo', ''))}</p>
    <ul class="nb-meta">{''.join(meta)}</ul>
    <div class="nb-ferr">{ferr}</div>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="{url_colab(slug)}" target="_blank" rel="noopener" data-acao="colab"><i class="fas fa-play" aria-hidden="true"></i><span>Abrir no Colab</span></a>
      <a class="btn btn-outline" href="notebooks/{slug}.ipynb" download><i class="fas fa-download" aria-hidden="true"></i><span>Baixar o notebook</span></a>
      <a class="btn btn-outline" href="{url_github(slug)}" target="_blank" rel="noopener"><i class="fab fa-github" aria-hidden="true"></i><span>Ver no GitHub</span></a>
    </div>
  </div>
</section>
<section class="pg-secao nb-secao">
  <div class="container nb-grade">
    <aside class="nb-indice"><details open><summary>Nesta página</summary><ol>{ind}</ol></details></aside>
    <article class="nb-corpo">
      {''.join(partes)}
      <p class="nb-aviso"><i class="fas fa-circle-info" aria-hidden="true"></i> Esta página mostra o notebook já executado. Para mudar o código e rodar de novo, use o botão Abrir no Colab (é gratuito, basta uma conta Google). Os dados são públicos ou sintéticos.</p>
      {nav}
    </article>
  </div>
</section>
"""
    js = JS_NB + """
document.querySelectorAll('[data-acao="colab"]').forEach(function(a){a.addEventListener('click',function(){try{gtag('event','abrir_colab',{notebook:'%s'});}catch(e){}});});
""" % slug
    pg = moldura(f"{m['num']} · {m['titulo']} | Práticas | Serufo", m.get("resumo", ""),
                 f"praticas/{slug}.html", "praticas", corpo, CSS_NB, js)
    pg = corrigir_relativos(pg)
    if tem_mat:
        pg = pg.replace("</head>", JS_KATEX + "\n</head>", 1)
    with open(os.path.join(PASTA, f"{slug}.html"), "w", encoding="utf-8") as f:
        f.write(pg)
    return cont


def corrigir_relativos(pg):
    """A moldura supõe páginas em pasta/index.html; aqui as páginas são praticas/x.html,
    o que dá no mesmo para links ../. Só o item ativo do menu muda."""
    return pg


# ---------------------------------------------------------------- página principal
CSS_INDEX = CSS_COMUM + r"""
.pr-hero{padding-bottom:40px}
.pr-como{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:16px}
.pr-passo{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:20px;box-shadow:var(--shadow)}
.pr-passo i{font-size:1.3rem;color:var(--secondary)}
.pr-passo h3{font-size:1.05rem;margin:10px 0 6px;color:var(--text)}
.pr-passo p{font-size:.92rem;color:var(--text-muted);margin:0}
.pr-ir{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.pr-ir a{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:8px 14px;border-radius:999px;border:1px solid var(--border);background:var(--bg-card);color:var(--text);font-size:.9rem;font-weight:600}
.pr-ir a:hover{border-color:var(--secondary);color:var(--secondary)}
.pr-nivel{display:flex;align-items:center;gap:10px;margin:34px 0 14px;font-size:1.05rem;color:var(--text)}
.pr-nivel:first-of-type{margin-top:8px}
.pr-nivel span{font-size:.8rem;color:var(--text-muted);font-weight:500}
.pr-grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:16px}
.pr-card{position:relative;display:flex;flex-direction:column;gap:10px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:18px;box-shadow:var(--shadow);transition:var(--transition);min-width:0;cursor:pointer}
.pr-card:focus-within{outline:3px solid var(--secondary);outline-offset:2px}
.pr-card h3 a::after{content:"";position:absolute;inset:0}
.pr-card .pr-acoes a:not(:first-child),.pr-card .pr-acoes button{position:relative;z-index:1}
.pg-secao.alt .pr-card{background:var(--bg)}
.pr-card:hover{border-color:rgba(var(--tint),.45);transform:translateY(-2px)}
.pr-topo{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.pr-num{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.25rem;color:var(--secondary);min-width:2.2ch}
.pr-tempo{margin-left:auto;font-size:.8rem;color:var(--text-muted);white-space:nowrap}
.pr-card h3{font-size:1.08rem;line-height:1.35;margin:0}
.pr-card h3 a{color:var(--text)}
.pr-card h3 a:hover{color:var(--secondary)}
.pr-card p{font-size:.92rem;color:var(--text-muted);margin:0}
.pr-topicos{list-style:none;display:flex;flex-wrap:wrap;gap:2px 0;margin:0;padding:0}
.pr-topicos li{font-size:.78rem;color:var(--text-muted)}
.pr-topicos li:not(:last-child)::after{content:" · ";white-space:pre}
.pr-acoes{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:auto;padding-top:6px;font-size:.9rem;font-weight:600}
.pr-acoes a:not(.btn){color:var(--secondary)}
.pr-acoes a.colab{color:var(--text-muted)}
.pr-acoes a.colab:hover{color:var(--secondary)}
.pr-trilha-cab{display:flex;gap:14px;align-items:flex-start;margin-bottom:22px}
.pr-trilha-cab .ic{flex:0 0 52px;height:52px;border-radius:14px;display:grid;place-items:center;font-size:1.3rem;color:var(--secondary);background:rgba(var(--tint),.1);border:1px solid rgba(var(--tint),.2)}
.pr-trilha-cab h2{margin:0 0 4px}
.pr-trilha-cab .sub{margin-bottom:0}
.pr-app .pr-num{font-size:1.1rem}
.pr-app .pr-acoes a.btn{font-size:.88rem;color:#fff}
[data-theme="terminal"] .pr-app .pr-acoes a.btn{color:#031a07}
.pr-nota{font-size:.82rem!important}
.pr-explica{margin-top:22px;padding:16px 18px;border:1px dashed rgba(var(--tint),.4);border-radius:var(--radius);font-size:.92rem;color:var(--text-muted)}
.pr-explica b{color:var(--text)}
@media (max-width:560px){.pr-trilha-cab .ic{flex-basis:42px;height:42px;font-size:1.1rem}}
"""


def card_nb(m):
    top = "".join(f"<li>{e(t)}</li>" for t in m.get("topicos", [])[:5])
    return (f'<article class="pr-card"><div class="pr-topo"><span class="pr-num">{e(m["num"])}</span>'
            f'<span class="tag">{e(m["nivel"])}</span><span class="pr-tempo"><i class="far fa-clock" aria-hidden="true"></i> {e(m.get("tempo", ""))}</span></div>'
            f'<h3><a href="{m["slug"]}.html">{e(m["titulo"])}</a></h3><p>{e(m.get("resumo", ""))}</p>'
            f'<ul class="pr-topicos">{top}</ul>'
            f'<div class="pr-acoes"><a href="{m["slug"]}.html">Ver o notebook →</a>'
            f'<a class="colab" href="{url_colab(m["slug"])}" target="_blank" rel="noopener">Abrir no Colab</a></div></article>')


def cards_fases_iaz(ms):
    """Um card por fase traduzida do curso IA do zero, em vez de um card por aula."""
    traduzidas = _iaz_slug_map(ms)
    html = ""
    for i, (pasta, nome, ic, desc, titulos) in enumerate(IAZ.FASES):
        aulas = sorted((nb for (f, _), nb in traduzidas.items() if f == i), key=lambda m: m["ordem"])
        if not aulas:
            continue
        exemplos = "".join(f"<li>{e(t)}</li>" for t in titulos[:4])
        html += (f'<article class="pr-card"><div class="pr-topo"><span class="pr-num"><i class="fas {ic}" aria-hidden="true"></i></span>'
                 f'<span class="tag">Fase {i}</span><span class="pr-tempo">{len(aulas)} aulas</span></div>'
                 f'<h3><a href="ia-do-zero.html#fase-{i}">{e(nome)}</a></h3><p>{e(desc)}</p>'
                 f'<ul class="pr-topicos">{exemplos}</ul>'
                 f'<div class="pr-acoes"><a href="ia-do-zero.html#fase-{i}">Ver as aulas →</a>'
                 f'<a class="colab" href="{aulas[0]["slug"]}.html">Começar pela F{i}.01</a></div></article>')
    return html


def url_app(a):
    if a["tipo"] == "externo":
        return a["url"]
    if a["tipo"] == "site":
        return "https://serufo.github.io/" + posixpath.normpath("praticas/" + a["url"])
    return "https://serufo.github.io/praticas/apps/" + a["id"] + ".html"


def botao_compartilhar(a):
    return (f'<button type="button" class="pr-comp" data-compartilhar data-url="{e(url_app(a))}" data-titulo="{e(a["nome"])}">'
            '<i class="fas fa-share-nodes" aria-hidden="true"></i> Compartilhar</button>')


def card_app(a, por_slug):
    if a["tipo"] == "externo":
        botao = f'<a class="btn btn-primary" href="{e(a["url"])}" target="_blank" rel="noopener"><i class="fas fa-up-right-from-square" aria-hidden="true"></i><span>Abrir o app</span></a>'
        tag = "Streamlit Cloud"
    elif a["tipo"] == "site":
        botao = f'<a class="btn btn-primary" href="{e(a["url"])}"><i class="fas fa-play" aria-hidden="true"></i><span>Abrir o app</span></a>'
        tag = "No site"
    else:
        botao = f'<a class="btn btn-primary" href="apps/{a["id"]}.html"><i class="fas fa-play" aria-hidden="true"></i><span>Abrir o app</span></a>'
        tag = "No navegador"
    extra = ""
    if a.get("trilha") and a["trilha"] in por_slug:
        t = por_slug[a["trilha"]]
        extra = f'<a href="{t["slug"]}.html">Ver o notebook {e(t["num"])}</a>'
    if a["tipo"] == "stlite":
        extra += f'<a class="colab" href="apps/{a["arquivo"]}" download>Baixar o código</a>'
    if a.get("repo"):
        extra += f'<a class="colab" href="{e(a["repo"])}" target="_blank" rel="noopener">Repositório no GitHub</a>'
    selo = '<span class="tag">Streamlit</span>' if a["tipo"] != "site" else ""
    return (f'<article class="pr-card pr-app"><div class="pr-topo"><span class="pr-num"><i class="fas {a["ic"]}" aria-hidden="true"></i></span>'
            f'{selo}<span class="tag">{tag}</span></div>'
            f'<h3>{e(a["nome"])}</h3><p>{e(a["desc"])}</p><p class="pr-nota">{e(a["nota"])}</p>'
            f'<div class="pr-acoes">{botao}{extra}{botao_compartilhar(a)}</div></article>')


def pagina_index(lista):
    por_slug = {m["slug"]: m for m in lista}
    base = [m for m in lista if m["trilha"] == "base"]
    blocos_base = ""
    for nv in NIVEIS:
        ms = [m for m in base if m["nivel"] == nv]
        if ms:
            blocos_base += (f'<h3 class="pr-nivel">{nv} <span>{len(ms)} notebooks</span></h3>'
                            f'<div class="pr-grade">{"".join(card_nb(m) for m in ms)}</div>')

    def secao_trilha(chave, alt):
        tr = TRILHAS[chave]
        ms = [m for m in lista if m["trilha"] == chave]
        if chave == "base":
            conteudo = blocos_base
        elif chave == "ia-do-zero":
            conteudo = f'<div class="pr-grade">{cards_fases_iaz(ms)}</div>'
        elif chave == "saude":
            conteudo = ""
            for rot, nota, faixa in GRUPOS_SAUDE:
                gm = [m for m in ms if faixa[0] <= m["ordem"] <= faixa[1]]
                if gm:
                    conteudo += (f'<h3 class="pr-nivel">{e(rot)} <span>{e(nota)}</span></h3>'
                                 f'<div class="pr-grade">{"".join(card_nb(m) for m in gm)}</div>')
        else:
            conteudo = f'<div class="pr-grade">{"".join(card_nb(m) for m in ms)}</div>'
        pre = ""
        if chave == "ia-do-zero":
            pre = (f'<p class="sub">Tradução e adaptação do curso de Rohit Ghumare (licença MIT), com figuras novas em cada aula: {len(ms)} aulas em português, '
                   'em seis fases. <a href="ia-do-zero.html">Veja o catálogo das 20 fases e 453 aulas</a>.</p>')
        elif chave == "r":
            pre = '<p class="sub">Notebooks em R, que abrem no Colab com o ambiente de execução R. Não exigem a trilha base. Todos usam dados públicos ou sintéticos.</p>'
        elif chave == "saude":
            pre = ('<p class="sub">Estudos de caso para fazer depois do notebook 08 da trilha base, laboratórios de IA generativa e práticas das disciplinas do professor. '
                   'Todos usam dados públicos ou sintéticos. Para quem ensina, há um <a href="avaliacao-final.html">modelo de avaliação final</a> com rubrica.</p>')
        elif chave != "base":
            pre = '<p class="sub">Estudos de caso para fazer depois do notebook 08 da trilha base. Todos usam dados públicos ou sintéticos.</p>'
        return (f'<section class="pg-secao{" alt" if alt else ""}" id="{chave}"><div class="container">'
                f'<div class="pr-trilha-cab"><span class="ic" aria-hidden="true"><i class="fas {tr["ic"]}"></i></span>'
                f'<div><h2>{e(tr["nome"])}</h2><p class="sub">{e(tr["desc"])}</p></div></div>{pre}{conteudo}</div></section>')

    n = len(lista)
    apps_html = "".join(card_app(a, por_slug) for a in APPS)
    n_curso = sum(len(its) for mod in CURSO.MODULOS for _, its in mod["grupos"])
    n_mod_curso = len(CURSO.MODULOS)
    primeiro = base[0]["slug"] if base else ""
    corpo = f"""
<section class="pg-hero pr-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-laptop-code" aria-hidden="true"></i>Práticas</span>
    <h1>Ciência de dados e IA <span>na prática</span></h1>
    <p class="lead">{n} notebooks em Python e R, do primeiro comando ao modelo avaliado e ao painel interativo, com explicação em português a cada passo. Leia aqui com o código já executado ou abra no Google Colab e rode você mesmo, de graça.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="{primeiro}.html"><i class="fas fa-flag-checkered" aria-hidden="true"></i><span>Começar pelo 01</span></a>
      <a class="btn btn-outline" href="#apps"><i class="fas fa-window-maximize" aria-hidden="true"></i><span>Ver os apps</span></a>
    </div>
    <div class="numeros">
      <div class="numero"><b>{len(base)}</b><span>notebooks na trilha base</span></div>
      <div class="numero"><b>{len([m for m in lista if m["trilha"] == "saude"])}</b><span>notebooks de saúde</span></div>
      <div class="numero"><b>{len([m for m in lista if m["trilha"] == "empresarial"])}</b><span>estudos de caso em empresas</span></div>
      <div class="numero"><b>{len(APPS)}</b><span>apps e jogos</span></div>
    </div>
    <div class="pr-ir" role="navigation" aria-label="Ir para">
      <a href="#base"><i class="fas fa-route" aria-hidden="true"></i>Trilha base</a>
      <a href="#saude"><i class="fas fa-heart-pulse" aria-hidden="true"></i>Saúde</a>
      <a href="#empresarial"><i class="fas fa-briefcase" aria-hidden="true"></i>Empresarial</a>
      <a href="#r"><i class="fas fa-chart-area" aria-hidden="true"></i>Em R</a>
      <a href="#ia-do-zero"><i class="fas fa-microchip" aria-hidden="true"></i>IA do zero</a>
      <a href="#apps"><i class="fas fa-window-maximize" aria-hidden="true"></i>Apps</a>
      <a href="#professores"><i class="fas fa-clipboard-check" aria-hidden="true"></i>Para professores</a>
      <a href="curso-ciencia-de-dados.html"><i class="fas fa-chalkboard-teacher" aria-hidden="true"></i>Curso completo</a>
    </div>
  </div>
</section>
<section class="pg-secao" id="como">
  <div class="container">
    <h2>Como usar</h2>
    <p class="sub">Cada notebook mistura texto, código e resultado. Você escolhe como estudar.</p>
    <div class="pr-como">
      <div class="pr-passo"><i class="fas fa-book-open" aria-hidden="true"></i><h3>Leia aqui</h3><p>A página do notebook mostra o código já executado, com tabelas e gráficos. Os gráficos interativos respondem ao mouse e ao toque.</p></div>
      <div class="pr-passo"><i class="fas fa-play" aria-hidden="true"></i><h3>Rode no Colab</h3><p>O botão Abrir no Colab abre o mesmo notebook no Google Colab. Rode as células com Shift+Enter e mude o que quiser. Para guardar, use Arquivo › Salvar uma cópia no Drive.</p></div>
      <div class="pr-passo"><i class="fas fa-window-maximize" aria-hidden="true"></i><h3>Use os apps</h3><p>Os painéis em Streamlit mostram a análise virando interface: filtros, indicadores e gráficos, abertos direto no navegador.</p></div>
    </div>
  </div>
</section>
<section class="pg-secao" id="curso">
  <div class="container">
    <div class="pr-trilha-cab"><span class="ic" aria-hidden="true"><i class="fas fa-chalkboard-teacher"></i></span>
      <div><h2>Curso de ciência de dados</h2><p class="sub">Quer ir além das trilhas? O curso completo reúne {n_curso} notebooks em {n_mod_curso} módulos, dos pré-requisitos de Python e matemática ao machine learning, às séries temporais e à engenharia de dados, e cada módulo aponta para os notebooks de Práticas sobre o mesmo tema.</p></div></div>
    <div class="pg-acoes"><a class="btn btn-primary" href="curso-ciencia-de-dados.html"><i class="fas fa-book-open" aria-hidden="true"></i><span>Ver o curso completo</span></a></div>
  </div>
</section>
{secao_trilha("base", True)}
{secao_trilha("saude", False)}
{secao_trilha("empresarial", True)}
{secao_trilha("r", False)}
{secao_trilha("ia-do-zero", True)}
<section class="pg-secao" id="apps">
  <div class="container">
    <div class="pr-trilha-cab"><span class="ic" aria-hidden="true"><i class="fas fa-window-maximize"></i></span>
      <div><h2>Apps</h2><p class="sub">Interfaces em Streamlit construídas com o que se aprende nos notebooks. Abra, mexa nos filtros e veja o código.</p></div></div>
    <div class="pr-grade">{apps_html}</div>
    <p class="pr-explica"><b>Por que o Streamlit não abre direto no Colab?</b> O Streamlit precisa de um servidor rodando o app. Nos notebooks, o app é escrito e testado ali mesmo, e há três formas de abrir a interface: no seu computador (<code>streamlit run app.py</code>), publicado de graça no Streamlit Community Cloud, ou no navegador sem servidor com o stlite, que é como os painéis desta página funcionam. O notebook 14 explica as três.</p>
  </div>
</section>
<section class="pg-secao alt" id="professores">
  <div class="container">
    <div class="pr-trilha-cab"><span class="ic" aria-hidden="true"><i class="fas fa-clipboard-check"></i></span>
      <div><h2>Para professores</h2><p class="sub">Material para quem ensina IA na saúde: uma avaliação que pontua o processo crítico com a IA, não só o resultado.</p></div></div>
    <div class="pr-grade">
      <article class="pr-card"><div class="pr-topo"><span class="pr-num"><i class="fas fa-clipboard-check" aria-hidden="true"></i></span><span class="tag">Modelo</span><span class="pr-tempo">100 pontos</span></div>
        <h3><a href="avaliacao-final.html">Modelo de avaliação final: IA na pesquisa em saúde</a></h3>
        <p>Portfólio com diário de prompts, revisão da literatura com IA e um experimento no Colab, com rubrica de 100 pontos. Pronto para adaptar.</p>
        <ul class="pr-topicos"><li>diário de prompts</li><li>PRISMA</li><li>dados sintéticos</li><li>rubrica</li></ul>
        <div class="pr-acoes"><a href="avaliacao-final.html">Ver o modelo →</a><a class="colab" href="modelos/avaliacao-final-modelo.md" download>Baixar (.md)</a></div></article>
    </div>
  </div>
</section>
<section class="cta-final">
  <div class="container">
    <h2>Quer receber os próximos notebooks?</h2>
    <p>Novos notebooks, apps e estudos de caso entram no resumo semanal gratuito.</p>
    <div class="pg-acoes"><a class="btn btn-primary" href="../#captura"><i class="fas fa-envelope" aria-hidden="true"></i><span>Assinar o resumo semanal</span></a>
    <a class="btn btn-outline" href="../aulas/"><i class="fas fa-chalkboard-teacher" aria-hidden="true"></i><span>Ver as aulas</span></a></div>
  </div>
</section>
"""
    pg = moldura("Práticas: ciência de dados e IA em notebooks | Serufo",
                 f"{n} notebooks em Python e R, do básico ao avançado, com trilhas de saúde e empresarial e apps em Streamlit. Leia já executado ou abra no Google Colab.",
                 "praticas/", "praticas", corpo, CSS_INDEX,
                 "var sc=document.createElement('script');sc.src='/assets/compartilhar.js';sc.defer=true;document.body.appendChild(sc);")
    with open(os.path.join(PASTA, "index.html"), "w", encoding="utf-8") as f:
        f.write(pg)


# ---------------------------------------------------------------- apps no navegador (stlite)
def pagina_app(a):
    titulo = e(a["nome"])
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} | Apps | Práticas | Serufo</title>
<meta name="description" content="{e(a['desc'])}">
<link rel="canonical" href="https://serufo.github.io/praticas/apps/{a['id']}.html">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@{STLITE}/build/stlite.css">
<style>
body{{margin:0;font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif}}
.barra{{position:fixed;left:12px;bottom:12px;z-index:100000;display:flex;align-items:center;gap:12px;padding:8px 14px;background:#0f172a;color:#e2e8f0;font-size:.85rem;border-radius:999px;box-shadow:0 4px 16px rgba(0,0,0,.25);max-width:calc(100vw - 24px)}}
.barra a{{color:#93c5fd;text-decoration:none;font-weight:600}}
.barra b{{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.espera{{max-width:640px;margin:48px auto;padding:0 20px;color:#334155;line-height:1.6}}
.espera h1{{font-size:1.4rem;margin:0 0 8px}}
.giro{{width:36px;height:36px;border:4px solid #cbd5e1;border-top-color:#2563eb;border-radius:50%;animation:g 1s linear infinite;margin:18px 0}}
@keyframes g{{to{{transform:rotate(360deg)}}}}
</style>
</head>
<body>
<div class="barra"><a href="../#apps">← Práticas</a><b>{titulo}</b><a href="{a['arquivo']}" download>Código</a><button type="button" class="barra-comp" data-compartilhar>Compartilhar</button></div>
<div id="root"><div class="espera"><h1>{titulo}</h1><p>{e(a['desc'])}</p><div class="giro" aria-hidden="true"></div>
<p>Carregando o Python no seu navegador. Na primeira vez leva uns 20 a 40 segundos; depois fica mais rápido. Nada é enviado a servidor: o app roda no seu aparelho.</p></div></div>
<script type="module">
import {{ mount }} from "https://cdn.jsdelivr.net/npm/@stlite/browser@{STLITE}/build/stlite.js";
mount({{
  requirements: {json.dumps(a['requisitos'])},
  entrypoint: "app.py",
  files: {{ "app.py": {{ url: "./{a['arquivo']}" }} }}
}}, document.getElementById("root"));
</script>
<script src="/assets/compartilhar.js" defer></script>
</body>
</html>
"""


def gerar_apps():
    pasta = os.path.join(PASTA, "apps")
    os.makedirs(pasta, exist_ok=True)
    for a in APPS:
        if a["tipo"] != "stlite":
            continue
        if not os.path.exists(os.path.join(pasta, a["arquivo"])):
            print("faltando:", a["arquivo"])
            continue
        with open(os.path.join(pasta, f"{a['id']}.html"), "w", encoding="utf-8") as f:
            f.write(pagina_app(a))


# ---------------------------------------------------------------- principal

# ---------------------------------------------------------------- curso de ciência de dados (repositório datascience_course)
from urllib.parse import quote as _quote
import curso_ciencia_de_dados as CURSO

CSS_CURSO = CSS_INDEX + r"""
.cd-mod{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow);margin-bottom:22px}
.pg-secao.alt .cd-mod{background:var(--bg)}
.cd-mod-cab{display:flex;gap:14px;align-items:flex-start}
.cd-mod-cab .ic{flex:0 0 48px;height:48px;border-radius:14px;display:grid;place-items:center;font-size:1.2rem;color:var(--secondary);background:rgba(var(--tint),.1);border:1px solid rgba(var(--tint),.2)}
.cd-mod-cab h2{font-size:1.3rem;margin:0 0 4px}
.cd-mod-cab h2 span{font-family:'Space Grotesk',sans-serif;color:var(--secondary);margin-right:8px}
.cd-mod-cab p{margin:0;color:var(--text-muted);font-size:.95rem}
.cd-grupo{margin-top:18px}
.cd-grupo h3{font-size:.95rem;margin:0 0 8px;color:var(--text);text-transform:none}
.cd-lista{list-style:none;margin:0;padding:0;border-top:1px solid var(--border)}
.cd-lista li{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;padding:10px 0;border-bottom:1px solid var(--border)}
.cd-tit{flex:1 1 260px;min-width:0;color:var(--text);font-size:.95rem}
.cd-tipo{font-size:.72rem;padding:2px 8px;border-radius:999px;border:1px solid var(--border);color:var(--text-muted);white-space:nowrap}
.cd-tipo.exercicio{border-color:rgba(var(--tint),.45);color:var(--secondary)}
.cd-dados{font-size:.78rem;color:var(--text-muted);white-space:nowrap}
.cd-links{display:flex;gap:14px;font-size:.88rem;font-weight:600;white-space:nowrap}
.cd-links a{color:var(--secondary)}
.cd-links a.gh{color:var(--text-muted)}
.cd-links a.gh:hover{color:var(--secondary)}
.cd-pratique{margin-top:16px;padding-top:14px;border-top:1px dashed rgba(var(--tint),.35);display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:.9rem}
.cd-pratique b{color:var(--text);margin-right:4px}
.cd-pratique a{display:inline-flex;align-items:center;min-height:34px;padding:5px 12px;border-radius:999px;border:1px solid var(--border);background:var(--bg);color:var(--text);font-size:.85rem;font-weight:600}
.cd-pratique a:hover{border-color:var(--secondary);color:var(--secondary)}
.cd-credito{font-size:.88rem;color:var(--text-muted)}
@media (max-width:560px){.cd-mod{padding:16px}.cd-links{gap:12px}}
"""


def _url_curso(caminho, modo="colab"):
    p = _quote(caminho)
    if modo == "colab":
        return f"https://colab.research.google.com/github/{CURSO.REPO}/blob/{CURSO.RAMO}/{p}"
    return f"https://github.com/{CURSO.REPO}/blob/{CURSO.RAMO}/{p}"


def _pasta_curso(caminho):
    return f"https://github.com/{CURSO.REPO}/tree/{CURSO.RAMO}/{_quote(os.path.dirname(caminho))}"


def pagina_curso(lista):
    por_slug = {m["slug"]: m for m in lista}
    total = sum(len(its) for mod in CURSO.MODULOS for _, its in mod["grupos"])
    nav = "".join(f'<a href="#{mod["id"]}"><i class="fas {mod["ic"]}" aria-hidden="true"></i>{e(mod["num"])} · {e(mod["curto"])}</a>'
                  for mod in CURSO.MODULOS)
    secoes = ""
    for i, mod in enumerate(CURSO.MODULOS):
        n_mod = sum(len(its) for _, its in mod["grupos"])
        grupos = ""
        for nome_g, its in mod["grupos"]:
            linhas = ""
            for it in its:
                caminho, titulo, tipo = it[0], it[1], it[2]
                dados = len(it) > 3 and it[3]
                classe = "exercicio" if tipo in ("exercício", "solução") else ""
                aviso = (f'<a class="cd-dados" href="{_pasta_curso(caminho)}" target="_blank" rel="noopener" title="Abre a pasta do notebook no GitHub">'
                         f'<i class="fas fa-database" aria-hidden="true"></i> usa arquivos da pasta</a>') if dados else ""
                linhas += (f'<li><span class="cd-tit">{e(titulo)}</span><span class="cd-tipo {classe}">{e(tipo.capitalize())}</span>{aviso}'
                           f'<span class="cd-links"><a href="{_url_curso(caminho)}" target="_blank" rel="noopener">Abrir no Colab</a>'
                           f'<a class="gh" href="{_url_curso(caminho, "github")}" target="_blank" rel="noopener">Ver no GitHub</a></span></li>')
            grupos += f'<div class="cd-grupo"><h3>{e(nome_g)}</h3><ul class="cd-lista">{linhas}</ul></div>'
        prat = "".join(f'<a href="{s}.html">{e(por_slug[s]["num"])} · {e(por_slug[s]["titulo"].split(":")[0])}</a>'
                       for s in mod["praticas"] if s in por_slug)
        pratique = f'<div class="cd-pratique"><b>Pratique com a versão atual em Práticas:</b>{prat}</div>' if prat else ""
        secoes += (f'<section class="pg-secao{" alt" if i % 2 == 0 else ""}" id="{mod["id"]}"><div class="container">'
                   f'<article class="cd-mod"><div class="cd-mod-cab"><span class="ic" aria-hidden="true"><i class="fas {mod["ic"]}"></i></span>'
                   f'<div><h2><span>{e(mod["num"])}</span>{e(mod["nome"])}</h2><p>{e(mod["desc"])} {n_mod} notebooks.</p></div></div>'
                   f'{grupos}{pratique}</article></div></section>')
    corpo = f"""
<section class="pg-hero pr-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-chalkboard-teacher" aria-hidden="true"></i>Aula · Práticas</span>
    <h1>Curso de ciência de dados <span>em notebooks</span></h1>
    <p class="lead">Um curso completo em {total} notebooks, dos pré-requisitos de Python e matemática à estatística, ao machine learning, às séries temporais, à visualização e à engenharia de dados. Cada notebook abre no Google Colab com um clique.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="#{CURSO.MODULOS[0]["id"]}"><i class="fas fa-flag-checkered" aria-hidden="true"></i><span>Começar pelos pré-requisitos</span></a>
      <a class="btn btn-outline" href="https://github.com/{CURSO.REPO}" target="_blank" rel="noopener"><i class="fab fa-github" aria-hidden="true"></i><span>Repositório no GitHub</span></a>
    </div>
    <div class="numeros">
      <div class="numero"><b>{len(CURSO.MODULOS)}</b><span>módulos</span></div>
      <div class="numero"><b>{total}</b><span>notebooks</span></div>
      <div class="numero"><b>{len(lista)}</b><span>notebooks atuais em Práticas</span></div>
    </div>
    <div class="pr-ir" role="navigation" aria-label="Módulos do curso">{nav}</div>
  </div>
</section>
<section class="pg-secao" id="como">
  <div class="container">
    <h2>Como usar</h2>
    <p class="sub">O curso é a base teórica e os notebooks de Práticas são a versão atual, com explicação passo a passo.</p>
    <div class="pr-como">
      <div class="pr-passo"><i class="fas fa-list-ol" aria-hidden="true"></i><h3>Siga os módulos</h3><p>A ordem vai do 00 ao 98. Em cada módulo, comece pelas aulas e depois faça os exercícios. As soluções vêm logo abaixo.</p></div>
      <div class="pr-passo"><i class="fas fa-play" aria-hidden="true"></i><h3>Rode no Colab</h3><p>Abrir no Colab carrega o notebook direto do GitHub. Os marcados com “usa arquivos da pasta” leem dados que estão junto do notebook: baixe a pasta no GitHub e envie os arquivos no painel Arquivos do Colab antes de rodar.</p></div>
      <div class="pr-passo"><i class="fas fa-laptop-code" aria-hidden="true"></i><h3>Pratique a versão atual</h3><p>O material é de 2018 a 2020 e algumas bibliotecas mudaram desde então. No fim de cada módulo há os notebooks de Práticas sobre o mesmo tema, já atualizados e executados.</p></div>
    </div>
  </div>
</section>
{secoes}
<section class="pg-secao" id="creditos">
  <div class="container">
    <h2>Créditos</h2>
    <p class="cd-credito">Material do repositório <a href="https://github.com/{CURSO.REPO}" target="_blank" rel="noopener">{CURSO.REPO}</a>, baseado no curso de ciência de dados de Marcos Silva, publicado sob a licença MIT (Copyright © 2019 Marcos Silva). Os títulos em português e a organização desta página são da seção Práticas.</p>
  </div>
</section>
<section class="cta-final">
  <div class="container">
    <h2>Continue praticando</h2>
    <p>Os {len(lista)} notebooks de Práticas levam os mesmos temas para casos de saúde e de empresas, com apps em Streamlit.</p>
    <div class="pg-acoes"><a class="btn btn-primary" href="index.html"><i class="fas fa-laptop-code" aria-hidden="true"></i><span>Ver as Práticas</span></a>
    <a class="btn btn-outline" href="../aulas/"><i class="fas fa-chalkboard-teacher" aria-hidden="true"></i><span>Ver as aulas</span></a></div>
  </div>
</section>
"""
    pg = moldura("Curso de ciência de dados em notebooks | Práticas | Serufo",
                 f"Curso de ciência de dados em {total} notebooks do Google Colab: Python, estatística, machine learning, séries temporais, visualização e dados.",
                 "praticas/curso-ciencia-de-dados.html", "praticas", corpo, CSS_CURSO, "")
    with open(os.path.join(PASTA, "curso-ciencia-de-dados.html"), "w", encoding="utf-8") as f:
        f.write(pg)
    return total



# ---------------------------------------------------------------- catálogo "Engenharia de IA do zero"
import ia_do_zero_catalogo as IAZ
import praticas_avaliacao as AVAL

CSS_IAZ = CSS_CURSO + r"""
.iaz-fases{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.iaz-fase{min-width:0;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);box-shadow:var(--shadow)}
.iaz-fase summary{list-style:none;cursor:pointer;display:flex;gap:14px;align-items:center;padding:16px 18px}
.iaz-fase summary::-webkit-details-marker{display:none}
.iaz-fase summary .ic{flex:0 0 44px;height:44px;border-radius:12px;display:grid;place-items:center;color:var(--secondary);background:rgba(var(--tint),.1);border:1px solid rgba(var(--tint),.2)}
.iaz-fase summary h2{font-size:1.1rem;margin:0}
.iaz-fase summary h2 span{font-family:'Space Grotesk',sans-serif;color:var(--secondary);margin-right:8px}
.iaz-fase summary p{margin:2px 0 0;font-size:.88rem;color:var(--text-muted)}
.iaz-fase summary .cont{margin-left:auto;font-size:.8rem;color:var(--text-muted);white-space:nowrap}
.iaz-fase .cd-lista{margin:0 18px 16px}
.iaz-fase summary>div{min-width:0;flex:1 1 0}
.cd-tit{overflow-wrap:anywhere}
@media (max-width:560px){.iaz-fase summary{flex-wrap:wrap;padding:14px}.iaz-fase summary .cont{margin-left:0;flex:1 0 100%;padding-left:58px}.iaz-fase .cd-lista{margin:0 14px 14px}.cd-links{white-space:normal;flex-wrap:wrap}}
.cd-tipo.pt{border-color:rgba(var(--tint),.45);color:var(--secondary)}
"""


def _iaz_slug_map(lista):
    m = {}
    for nb in lista:
        if nb["trilha"] == "ia-do-zero":
            mm = re.match(r"ia-f(\d\d)-(\d\d)-", nb["slug"])
            if mm:
                m[(int(mm.group(1)), int(mm.group(2)))] = nb
    return m


def pagina_ia_do_zero(lista):
    traduzidas = _iaz_slug_map(lista)
    total = sum(len(f[4]) for f in IAZ.FASES)
    fases_html = ""
    for i, (pasta, nome, ic, desc, titulos) in enumerate(IAZ.FASES):
        linhas = ""
        n_pt = 0
        for j, titulo in enumerate(titulos, start=1):
            nb = traduzidas.get((i, j))
            num = f"F{i}.{j:02d}"
            if nb:
                n_pt += 1
                linhas += (f'<li><span class="cd-tit"><a href="{nb["slug"]}.html">{num} · {e(titulo)}</a></span>'
                           f'<span class="cd-tipo pt">Em português</span>'
                           f'<span class="cd-links"><a href="{nb["slug"]}.html">Ver a aula</a>'
                           f'<a class="gh" href="{url_colab(nb["slug"])}" target="_blank" rel="noopener">Abrir no Colab</a></span></li>')
            else:
                url = f"https://github.com/{IAZ.REPO}/blob/{IAZ.RAMO}/phases/{pasta}/{IAZ.PASTAS[pasta][j - 1]}/docs/en.md"
                linhas += (f'<li><span class="cd-tit">{num} · {e(titulo)}</span><span class="cd-tipo">Original em inglês</span>'
                           f'<span class="cd-links"><a class="gh" href="{url}" target="_blank" rel="noopener">Ver no GitHub</a></span></li>')
        cont = f"{len(titulos)} aulas" + (f" · {n_pt} em português" if n_pt else "")
        aberto = " open" if n_pt and i == 1 else ""
        fases_html += (f'<details class="iaz-fase" id="fase-{i}"{aberto}><summary><span class="ic" aria-hidden="true"><i class="fas {ic}"></i></span>'
                       f'<div><h2><span>{i:02d}</span>{e(nome)}</h2><p>{e(desc)}</p></div><span class="cont">{cont}</span></summary>'
                       f'<ul class="cd-lista">{linhas}</ul></details>')
    n_trad = len(traduzidas)
    primeira = min(traduzidas.values(), key=lambda m: m["ordem"])["slug"] if traduzidas else ""
    corpo = f"""
<section class="pg-hero pr-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-microchip" aria-hidden="true"></i>Aula · Práticas</span>
    <h1>Engenharia de IA <span>do zero</span></h1>
    <p class="lead">Um currículo completo de engenharia de IA em {len(IAZ.FASES)} fases e {total} aulas, da álgebra linear aos agentes autônomos. Cada algoritmo é construído primeiro com matemática pura e depois usado na biblioteca de verdade. Esta é a versão em português, com figuras novas para explicar cada conceito.</p>
    <div class="pg-acoes">
      {"<a class='btn btn-primary' href='" + primeira + ".html'><i class='fas fa-flag-checkered' aria-hidden='true'></i><span>Começar pela primeira aula</span></a>" if primeira else ""}
      <a class="btn btn-outline" href="https://github.com/{IAZ.REPO}" target="_blank" rel="noopener"><i class="fab fa-github" aria-hidden="true"></i><span>Repositório no GitHub</span></a>
    </div>
    <div class="numeros">
      <div class="numero"><b>{len(IAZ.FASES)}</b><span>fases</span></div>
      <div class="numero"><b>{total}</b><span>aulas no curso</span></div>
      <div class="numero"><b>{n_trad}</b><span>já em português</span></div>
    </div>
  </div>
</section>
<section class="pg-secao" id="como">
  <div class="container">
    <h2>Como o curso funciona</h2>
    <p class="sub">As fases se apoiam umas nas outras: a matemática é o chão e os agentes e a produção são o telhado.</p>
    <div class="pr-como">
      <div class="pr-passo"><i class="fas fa-hammer" aria-hidden="true"></i><h3>Construa, depois use</h3><p>Cada aula implementa o algoritmo do zero e só então mostra a mesma coisa em NumPy, scikit-learn ou PyTorch.</p></div>
      <div class="pr-passo"><i class="fas fa-play" aria-hidden="true"></i><h3>Rode no Colab</h3><p>As aulas em português são notebooks prontos para o Google Colab, com o código executado e figuras explicativas.</p></div>
      <div class="pr-passo"><i class="fas fa-box-open" aria-hidden="true"></i><h3>Leve um artefato</h3><p>Toda aula termina com algo reutilizável: um prompt, uma skill, um agente ou um servidor MCP.</p></div>
    </div>
  </div>
</section>
<section class="pg-secao alt" id="fases">
  <div class="container">
    <h2>As {len(IAZ.FASES)} fases</h2>
    <p class="sub">Títulos em português. As aulas marcadas como "Em português" já têm a versão traduzida; as demais levam ao original em inglês no GitHub.</p>
    <div class="iaz-fases">{fases_html}</div>
  </div>
</section>
<section class="pg-secao" id="creditos">
  <div class="container">
    <h2>Créditos</h2>
    <p class="cd-credito">Curso original <i>AI Engineering from Scratch</i>, de Rohit Ghumare, publicado sob a licença MIT (Copyright © 2026 Rohit Ghumare), a partir da cópia em <a href="https://github.com/{IAZ.REPO}" target="_blank" rel="noopener">{IAZ.REPO}</a>. A tradução, a adaptação e as figuras desta versão são da seção Práticas.</p>
  </div>
</section>
"""
    pg = moldura("Engenharia de IA do zero | Práticas | Serufo",
                 f"Versão em português do curso AI Engineering from Scratch: {len(IAZ.FASES)} fases e {total} aulas, da matemática aos agentes de IA.",
                 "praticas/ia-do-zero.html", "praticas", corpo, CSS_IAZ, "")
    with open(os.path.join(PASTA, "ia-do-zero.html"), "w", encoding="utf-8") as f:
        f.write(pg)


def gerar():
    os.makedirs(PASTA, exist_ok=True)
    assets = os.path.join(PASTA, "assets")
    os.makedirs(assets, exist_ok=True)
    plotly_js = os.path.join(assets, "plotly.min.js")
    if not os.path.exists(plotly_js):
        import plotly
        shutil.copy(os.path.join(os.path.dirname(plotly.__file__), "package_data", "plotly.min.js"), plotly_js)
    lista = carregar()
    por_trilha = {}
    for m in lista:
        por_trilha.setdefault(m["trilha"], []).append(m)
    figs = imgs = 0
    for ms in por_trilha.values():
        for i, m in enumerate(ms):
            c = pagina_notebook(m, ms[i - 1] if i else None, ms[i + 1] if i + 1 < len(ms) else None)
            figs += c["fig"]
            imgs += c["img"]
    pagina_index(lista)
    n_curso = pagina_curso(lista)
    pagina_ia_do_zero(lista)
    gerar_apps()
    AVAL.gerar(PASTA, moldura, CSS_NB)
    print(f"praticas/: {len(lista)} notebooks, {imgs} imagens, {figs} gráficos interativos, {len(APPS)} apps, curso com {n_curso} notebooks")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "importar":
        importar(sys.argv[2])
    gerar()
