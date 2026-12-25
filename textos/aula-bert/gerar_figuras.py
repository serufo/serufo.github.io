"""Gera as figuras SVG da aula BERT na prática (aulas/bert/img/).

Uso: python3 -I gerar_figuras.py <pasta_saida>
Figuras próprias, no tema escuro da seção Aulas. Largura 480 para ler bem no celular.
"""
import os
import sys
from html import escape

FUNDO = "#1e293b"
BORDA = "#334155"
TEXTO = "#f1f5f9"
SUAVE = "#94a3b8"
VERDE = "#15803d"
VERDE_CLARO = "#86efac"
AZUL = "#338ced"
LARANJA = "#e76624"
AQUA = "#00a888"
VIOLETA = "#9887ef"
CAIXA = "#0f172a"
W = 480


def svg(h, corpo, titulo):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{escape(titulo)}" font-family="Inter, system-ui, sans-serif">
<title>{escape(titulo)}</title>
<defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{SUAVE}"/></marker></defs>
<rect x="0" y="0" width="{W}" height="{h}" rx="14" fill="{FUNDO}"/>
{corpo}
</svg>
'''


def t(x, y, s, size=15, cor=TEXTO, peso=400, anc="middle", mono=False):
    fam = ' font-family="JetBrains Mono, monospace"' if mono else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{cor}" font-weight="{peso}" text-anchor="{anc}"{fam}>{escape(s)}</text>'


def cor_alfa(fill):
    """#rrggbbaa vira fill + fill-opacity (alguns leitores de SVG não aceitam 8 dígitos)."""
    if fill.startswith("#") and len(fill) == 9:
        return f'fill="{fill[:7]}" fill-opacity="{int(fill[7:], 16) / 255:.2f}"'
    return f'fill="{fill}"'


def caixa(x, y, w, h, fill=CAIXA, stroke=BORDA, rx=10, sw=1.5, tracejado=False):
    d = ' stroke-dasharray="5 4"' if tracejado else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {cor_alfa(fill)} stroke="{stroke}" stroke-width="{sw}"{d}/>'


def seta(x1, y1, x2, y2, cor=SUAVE):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cor}" stroke-width="2" marker-end="url(#seta)"/>'


def curva(d, cor=SUAVE):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="2" marker-end="url(#seta)"/>'


FIG = {}

# 1. A família Transformer
c = [t(W / 2, 32, "Uma família, três desenhos", 17, peso=700)]
cols = [
    ("Transformer", "2017, tradução", [("Codificador", AZUL), ("Decodificador", LARANJA)], "lê e escreve"),
    ("GPT", "jun. 2018, OpenAI", [("Decodificador", LARANJA)], "escreve texto"),
    ("BERT", "out. 2018, Google", [("Codificador", AZUL)], "entende texto"),
]
for i, (nome, quando, blocos, faz) in enumerate(cols):
    x = 14 + i * 152
    c.append(caixa(x, 52, 144, 250, fill=CAIXA))
    c.append(t(x + 72, 80, nome, 17, peso=700))
    c.append(t(x + 72, 100, quando, 12.5, SUAVE))
    n = len(blocos)
    for j, (b, cor) in enumerate(blocos):
        bh = 120 if n == 1 else 56
        by = 118 + j * 64
        c.append(caixa(x + 14, by, 116, bh, fill=cor + "33", stroke=cor))
        c.append(t(x + 72, by + bh / 2 + 5, b, 13.5, peso=600))
    c.append(t(x + 72, 278, faz, 14.5, VERDE_CLARO, 600))
c.append(t(W / 2, 330, "Codificador = entende o contexto. Decodificador = gera a próxima palavra.", 12.5, SUAVE))
FIG["familia"] = svg(350, "\n".join(c), "Transformer usa codificador e decodificador; GPT usa só o decodificador; BERT usa só o codificador")

# 2. Ler nos dois sentidos
c = [t(W / 2, 32, "GPT lê só para a frente. BERT olha os dois lados.", 16, peso=700)]
# GPT
c.append(t(24, 66, "GPT: prever a próxima palavra", 14, LARANJA, 700, "start"))
pal = ["Um", "homem", "estava", "?"]
xs = [24, 84, 172, 262]
ws = [50, 78, 80, 44]
for p, x, w in zip(pal, xs, ws):
    dest = p == "?"
    c.append(caixa(x, 120, w, 38, fill=(LARANJA + "33") if dest else CAIXA, stroke=LARANJA if dest else BORDA))
    c.append(t(x + w / 2, 145, p, 15, peso=700 if dest else 400))
for k, (x, w) in enumerate(zip(xs[:3], ws[:3])):
    c.append(curva(f"M{x + w / 2} 120 Q {(x + w / 2 + 284) / 2} {84 + k * 8} {270 + k * 8} 118", LARANJA))
c.append(t(318, 145, "só vê o que veio antes", 12.5, SUAVE, anc="start"))
# BERT
c.append(t(24, 192, "BERT: adivinhar a palavra escondida", 14, AZUL, 700, "start"))
pal = ["Um", "homem", "estava", "[MASK]", "no", "rio"]
ws = [46, 70, 70, 82, 40, 44]
xs, x = [], 20
for w in ws:
    xs.append(x)
    x += w + 8
for p, x, w in zip(pal, xs, ws):
    dest = p == "[MASK]"
    c.append(caixa(x, 252, w, 38, fill=(AZUL + "33") if dest else CAIXA, stroke=AZUL if dest else BORDA))
    c.append(t(x + w / 2, 277, p, 14, peso=700 if dest else 400, mono=dest))
mx = xs[3] + ws[3] / 2
for x, w, p in zip(xs, ws, pal):
    if p == "[MASK]":
        continue
    cx = x + w / 2
    off = (cx - mx) / 12
    c.append(curva(f"M{cx} 252 Q {(cx + mx) / 2} {236 - abs(cx - mx) / 4:.1f} {mx + off:.1f} 250", AZUL))
c.append(seta(mx, 292, mx, 320, AZUL))
c.append(caixa(mx - 62, 322, 124, 36, fill=AZUL + "33", stroke=AZUL))
c.append(t(mx, 346, "pescando", 15, peso=700))
c.append(t(24, 392, "Cada palavra é lida à luz das vizinhas da esquerda e da direita.", 12.5, SUAVE, anc="start"))
FIG["bidirecional"] = svg(414, "\n".join(c), "GPT prevê a próxima palavra olhando só para trás; BERT preenche uma lacuna olhando os dois lados")

# 3. Pré-treino uma vez, ajuste fino muitas vezes
c = [t(W / 2, 32, "Treinar uma vez, ajustar muitas", 17, peso=700)]
c.append(caixa(60, 50, 360, 54, fill=CAIXA))
c.append(t(240, 73, "Texto enorme sem rótulo", 15, peso=600))
c.append(t(240, 93, "Wikipédia em inglês + 11 mil livros (3,3 bilhões de palavras)", 12, SUAVE))
c.append(seta(240, 104, 240, 128))
c.append(caixa(60, 130, 360, 58, fill=AZUL + "33", stroke=AZUL))
c.append(t(240, 154, "Pré-treino: lacunas (MLM) e próxima frase (NSP)", 14, peso=700))
c.append(t(240, 175, "caro: cerca de 4 dias em dezenas de chips TPU", 12.5, SUAVE))
c.append(seta(240, 188, 240, 212))
c.append(caixa(130, 214, 220, 46, fill=VERDE + "55", stroke=VERDE_CLARO))
c.append(t(240, 243, "BERT pré-treinado", 15.5, peso=700))
tarefas = [("Sentimento", "positiva ou", "negativa"), ("Entidades", "remédio, dose,", "doença"), ("Perguntas", "achar a resposta", "no texto"), ("Triagem", "classificar", "notas clínicas")]
for i, (a, b1, b2) in enumerate(tarefas):
    x = 14 + i * 115
    c.append(curva(f"M240 260 Q {x + 53} 272 {x + 53} 300"))
    c.append(caixa(x, 302, 106, 64, fill=CAIXA, stroke=LARANJA))
    c.append(t(x + 53, 328, a, 14, peso=700))
    c.append(t(x + 53, 346, b1, 11.5, SUAVE))
    c.append(t(x + 53, 360, b2, 11.5, SUAVE))
c.append(t(W / 2, 394, "Ajuste fino: rápido, com poucos milhares de exemplos rotulados", 12.5, VERDE_CLARO, 600))
FIG["pre-treino-ajuste"] = svg(414, "\n".join(c), "Um pré-treino caro gera o BERT base, que é ajustado rapidamente para várias tarefas")

# 4. Arquitetura: pilha de codificadores
c = [t(W / 2, 32, "Por dentro do BERT", 17, peso=700)]
c.append(t(W / 2, 56, "a frase sobe pela pilha, de baixo para cima", 12.5, SUAVE))
# saída
c.append(caixa(40, 72, 400, 50, fill=VERDE + "55", stroke=VERDE_CLARO))
c.append(t(240, 94, "Um vetor por token (768 números no Base)", 14.5, peso=700))
c.append(t(240, 113, "o vetor de [CLS] resume a frase para classificar", 12, SUAVE))
c.append(seta(240, 150, 240, 124))
# bloco repetido
c.append(caixa(40, 152, 400, 196, fill="none", stroke=AZUL, tracejado=True))
c.append(t(56, 172, "bloco codificador", 13, AZUL, 700, "start"))
c.append(t(424, 172, "×12 no Base · ×24 no Large", 13, AZUL, 700, "end"))
sub = [("Somar e normalizar", BORDA), ("Rede feedforward (3.072 neurônios no Base)", AQUA), ("Somar e normalizar", BORDA), ("Autoatenção multicabeça (12 cabeças no Base)", LARANJA)]
for i, (s, cor) in enumerate(sub):
    y = 184 + i * 40
    c.append(caixa(64, y, 352, 32, fill=CAIXA if cor == BORDA else cor + "33", stroke=cor))
    c.append(t(240, y + 21, s, 13.5, peso=600 if cor != BORDA else 400))
c.append(seta(240, 378, 240, 350))
# embeddings
c.append(caixa(40, 380, 400, 50, fill=VIOLETA + "33", stroke=VIOLETA))
c.append(t(240, 402, "Embeddings: token + segmento + posição", 14.5, peso=700))
c.append(t(240, 421, "cada token vira um vetor de 768 números", 12, SUAVE))
c.append(seta(240, 462, 240, 432))
toks = ["[CLS]", "o", "paciente", "tem", "febre", "[SEP]"]
ws = [62, 34, 86, 48, 64, 62]
xs, x = [], (W - (sum(ws) + 8 * 5)) / 2
for w in ws:
    xs.append(x)
    x += w + 8
for p, x, w in zip(toks, xs, ws):
    esp = p.startswith("[")
    c.append(caixa(x, 464, w, 34, fill=CAIXA, stroke=VERDE_CLARO if esp else BORDA))
    c.append(t(x + w / 2, 486, p, 13.5, VERDE_CLARO if esp else TEXTO, 600 if esp else 400, mono=esp))
c.append(t(W / 2, 526, "Atenção: cada token olha todos os outros e decide quais importam.", 12.5, SUAVE))
FIG["arquitetura"] = svg(546, "\n".join(c), "Pilha de blocos codificadores do BERT, dos embeddings de entrada aos vetores de saída")

# 5. Tokenização WordPiece e embeddings
c = [t(W / 2, 32, "Do texto aos números", 17, peso=700)]
etapas = []
c.append(t(24, 66, "1. Frase", 14, VERDE_CLARO, 700, "start"))
c.append(caixa(24, 76, 432, 38))
c.append(t(240, 101, "O paciente tem dispneia", 15))
c.append(seta(240, 116, 240, 136))
c.append(t(24, 154, "2. Pedaços (WordPiece) + tokens especiais", 14, VERDE_CLARO, 700, "start"))
toks = ["[CLS]", "O", "paciente", "tem", "disp", "##ne", "##ia", "[SEP]"]
ids = ["101", "231", "10268", "376", "4267", "514", "151", "102"]
ws = [54, 30, 70, 40, 46, 46, 42, 54]
xs, x = [], (W - (sum(ws) + 6 * 7)) / 2
for w in ws:
    xs.append(x)
    x += w + 6
for p, i_, x, w in zip(toks, ids, xs, ws):
    esp = p.startswith("[")
    peda = p.startswith("##") or p == "disp"
    cor = VERDE_CLARO if esp else (LARANJA if peda else BORDA)
    c.append(caixa(x, 166, w, 34, fill=CAIXA, stroke=cor))
    c.append(t(x + w / 2, 188, p, 12.5, TEXTO, 600 if esp or peda else 400, mono=True))
    c.append(seta(x + w / 2, 202, x + w / 2, 222))
    c.append(t(x + w / 2, 240, i_, 12, SUAVE, mono=True))
c.append(t(24, 270, "3. IDs no vocabulário (tokenizador do BERTimbau)", 14, VERDE_CLARO, 700, "start"))
c.append(t(24, 292, "“dispneia” não está inteira no vocabulário: virou 3 pedaços.", 12.5, LARANJA, anc="start"))
c.append(seta(240, 304, 240, 324))
c.append(t(24, 342, "4. Embedding de cada token = soma de três vetores", 14, VERDE_CLARO, 700, "start"))
lin = [("Token", "o que é a palavra", VIOLETA), ("Segmento", "frase A ou frase B", AQUA), ("Posição", "1º, 2º, 3º... até 512", LARANJA)]
for i, (a, b, cor) in enumerate(lin):
    y = 356 + i * 44
    c.append(caixa(24, y, 112, 34, fill=cor + "33", stroke=cor))
    c.append(t(80, y + 22, a, 13.5, peso=700))
    for k in range(8):
        c.append(f'<rect x="{150 + k * 22}" y="{y + 7}" width="16" height="20" rx="3" fill="{cor}" opacity="{0.35 + (k * 37 % 60) / 100:.2f}"/>')
    c.append(t(332, y + 22, b, 12.5, SUAVE, anc="start"))
    if i < 2:
        c.append(t(240 - 92, y + 41, "+", 15, SUAVE, 700))
c.append(t(W / 2, 506, "= um vetor de 768 números que entra no primeiro bloco", 13, TEXTO, 600))
FIG["tokenizacao"] = svg(526, "\n".join(c), "A frase vira pedaços WordPiece, depois IDs, depois a soma dos embeddings de token, segmento e posição")

# 6. MLM: 15% e 80/10/10
c = [t(W / 2, 32, "Pré-treino 1: preencher lacunas (MLM)", 17, peso=700)]
c.append(t(W / 2, 56, "o BERT sorteia 15% dos tokens de cada frase para prever", 12.5, SUAVE))
# barra de 100 tokens com 15 destacados
for k in range(20):
    cor = AZUL if k in (3, 9, 16) else "#475569"
    c.append(f'<rect x="{30 + k * 21}" y="72" width="17" height="22" rx="3" fill="{cor}"/>')
c.append(t(W / 2, 116, "3 de cada 20 tokens (15%) são escolhidos", 13, AZUL, 600))
c.append(t(24, 150, "O que acontece com cada token escolhido:", 14, peso=700, anc="start"))
c.append(t(24, 172, "Frase: “Um homem estava pescando no rio”", 12.5, SUAVE, anc="start"))
opc = [(80, "vira [MASK]", "Um homem estava [MASK] no rio", AZUL),
       (10, "vira outra palavra", "Um homem estava cantando no rio", LARANJA),
       (10, "fica igual", "Um homem estava pescando no rio", AQUA)]
x0, larg = 24, 432
x = x0
for pct, nome, ex, cor in opc:
    w = larg * pct / 100
    c.append(f'<rect x="{x + 1}" y="186" width="{w - 2}" height="34" rx="4" fill="{cor}"/>')
    c.append(t(x + w / 2, 208, f"{pct}%", 14, CAIXA if cor != AZUL else TEXTO, 700))
    x += w
for i, (pct, nome, ex, cor) in enumerate(opc):
    y = 244 + i * 50
    c.append(f'<rect x="24" y="{y}" width="14" height="14" rx="3" fill="{cor}"/>')
    c.append(t(46, y + 12, f"{pct}% {nome}", 14, peso=700, anc="start"))
    c.append(t(46, y + 33, ex, 13, SUAVE, anc="start", mono=True))
c.append(caixa(24, 396, 432, 58, fill=VERDE + "33", stroke=VERDE_CLARO))
c.append(t(240, 420, "Nos três casos o modelo precisa dizer: “pescando”.", 13.5, peso=700))
c.append(t(240, 441, "Por que não 100% [MASK]? Porque [MASK] não aparece no uso real.", 12, SUAVE))
FIG["mlm"] = svg(474, "\n".join(c), "Masked language modelling: 15% dos tokens são escolhidos; 80% viram MASK, 10% outra palavra, 10% ficam iguais")

# 7. NSP
c = [t(W / 2, 32, "Pré-treino 2: a frase B vem depois da A? (NSP)", 16, peso=700)]
pares = [("O paciente chegou com febre alta.", "Foi colhida hemocultura.", "É a próxima", VERDE_CLARO, "50% dos pares: a frase seguinte de verdade"),
         ("O paciente chegou com febre alta.", "Pinguins vivem no hemisfério sul.", "Não é", LARANJA, "50% dos pares: uma frase sorteada")]
for i, (a, b, r, cor, nota) in enumerate(pares):
    y = 54 + i * 132
    c.append(t(24, y + 14, nota, 12.5, SUAVE, anc="start"))
    c.append(caixa(24, y + 24, 300, 34))
    c.append(t(36, y + 46, "A: " + a, 12.5, anc="start"))
    c.append(caixa(24, y + 64, 300, 34))
    c.append(t(36, y + 86, "B: " + b, 12.5, anc="start"))
    c.append(seta(328, y + 61, 350, y + 61))
    c.append(caixa(354, y + 40, 102, 42, fill=cor + "33", stroke=cor))
    c.append(t(405, y + 66, r, 14, peso=700))
c.append(t(24, 340, "Entrada real: [CLS] frase A [SEP] frase B [SEP]", 12.5, TEXTO, anc="start", mono=True))
c.append(t(24, 364, "Objetivo: ajudar em tarefas com pares, como pergunta e resposta.", 12.5, SUAVE, anc="start"))
c.append(t(24, 384, "Depois (RoBERTa, 2019) viu-se que tirar o NSP não piora o modelo.", 12.5, SUAVE, anc="start"))
FIG["nsp"] = svg(404, "\n".join(c), "Next sentence prediction: o BERT diz se a frase B segue a frase A")

# 8. Ajuste fino
c = [t(W / 2, 32, "Ajuste fino: uma camada nova em cima", 17, peso=700)]
c.append(caixa(24, 52, 432, 44))
c.append(t(240, 79, "[CLS] Que filme maravilhoso, adorei! [SEP]", 13.5, mono=True))
c.append(seta(240, 98, 240, 118))
c.append(caixa(24, 120, 432, 56, fill=AZUL + "33", stroke=AZUL))
c.append(t(240, 144, "BERT pré-treinado (12 blocos)", 14.5, peso=700))
c.append(t(240, 164, "todos os pesos ajustam um pouco, com taxa pequena", 12, SUAVE))
c.append(seta(240, 178, 240, 198))
c.append(t(240, 216, "vetor de [CLS]: 768 números", 13, VERDE_CLARO, 600))
for k in range(16):
    c.append(f'<rect x="{112 + k * 16}" y="226" width="12" height="18" rx="2" fill="{VERDE_CLARO}" opacity="{0.3 + (k * 41 % 70) / 100:.2f}"/>')
c.append(seta(240, 248, 240, 268))
c.append(caixa(90, 270, 300, 46, fill=LARANJA + "33", stroke=LARANJA))
c.append(t(240, 291, "Camada linear nova: 768 → 2", 14.5, peso=700))
c.append(t(240, 308, "começa aleatória, aprende a tarefa", 12, SUAVE))
c.append(seta(240, 318, 240, 338))
c.append(t(240, 356, "softmax: transforma em probabilidades", 12.5, SUAVE))
barras = [("positiva", 0.93, AQUA), ("negativa", 0.07, LARANJA)]
for i, (n, v, cor) in enumerate(barras):
    y = 372 + i * 34
    c.append(t(112, y + 17, n, 13.5, anc="end"))
    c.append(f'<rect x="122" y="{y + 2}" width="{260 * v:.0f}" height="22" rx="4" fill="{cor}"/>')
    c.append(t(130 + 260 * v, y + 18, f"{v:.0%}".replace(".", ","), 13.5, TEXTO, 700, "start"))
c.append(t(W / 2, 460, "Valores ilustrativos. Para 10 classes, a camada teria 10 saídas.", 12, SUAVE))
FIG["ajuste-fino"] = svg(480, "\n".join(c), "No ajuste fino, o vetor do token CLS passa por uma camada linear nova e um softmax")

# 9. Fluxograma de uso
c = [t(W / 2, 32, "Vou usar BERT? Um roteiro rápido", 17, peso=700)]


def losango(cx, cy, w, h, l1, l2=""):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    s = f'<polygon points="{pts}" fill="{AZUL}" fill-opacity="0.2" stroke="{AZUL}" stroke-width="1.5"/>'
    s += t(cx, cy + (0 if l2 else 5), l1, 12.5, peso=700)
    if l2:
        s += t(cx, cy + 16, l2, 12.5, peso=700)
    return s


def fim(x, y, w, l1, l2="", cor=VERDE_CLARO):
    s = caixa(x, y, w, 46 if l2 else 34, fill=cor + "22", stroke=cor)
    s += t(x + w / 2, y + 21, l1, 12.5, peso=600)
    if l2:
        s += t(x + w / 2, y + 37, l2, 11.5, SUAVE)
    return s


c.append(losango(170, 92, 230, 70, "A tarefa é gerar", "texto novo?"))
c.append(seta(285, 92, 318, 92))
c.append(t(300, 84, "sim", 12, SUAVE))
c.append(fim(320, 70, 146, "Use um LLM", "gerador (GPT etc.)", LARANJA))
c.append(seta(170, 127, 170, 156))
c.append(t(184, 145, "não", 12, SUAVE, anc="start"))
c.append(caixa(40, 158, 400, 68, fill=VERDE + "33", stroke=VERDE_CLARO))
c.append(t(240, 182, "Escolha o modelo de partida", 13.5, peso=700))
c.append(t(240, 201, "português: BERTimbau · texto clínico: BioBERTpt", 12, SUAVE))
c.append(t(240, 217, "inglês: bert-base", 12, SUAVE))
c.append(seta(170, 228, 170, 264))
c.append(losango(170, 302, 230, 70, "Já existe modelo", "ajustado no Hub?"))
c.append(seta(285, 302, 318, 302))
c.append(t(300, 294, "sim", 12, SUAVE))
c.append(fim(320, 280, 146, "Use direto", "com o pipeline"))
c.append(seta(170, 337, 170, 366))
c.append(t(184, 355, "não", 12, SUAVE, anc="start"))
c.append(losango(170, 402, 250, 76, "Tem centenas de", "exemplos rotulados?"))
c.append(seta(295, 402, 318, 402))
c.append(t(300, 394, "sim", 12, SUAVE))
c.append(fim(320, 380, 146, "Faça o ajuste fino", "como no notebook"))
c.append(seta(170, 437, 170, 466))
c.append(t(184, 455, "não", 12, SUAVE, anc="start"))
c.append(fim(60, 468, 220, "Rotule mais exemplos", "ou teste um LLM com instruções", LARANJA))
c.append(caixa(24, 534, 432, 50, fill=VERDE + "33", stroke=VERDE_CLARO))
c.append(t(240, 555, "Em todos os caminhos: valide com dados seus", 13, peso=700))
c.append(t(240, 573, "e confira o desempenho por grupo antes de usar.", 12, SUAVE))
FIG["fluxograma-uso"] = svg(600, "\n".join(c), "Fluxograma de decisão para usar BERT na prática")

# Gráfico A: tamanho dos modelos
c = [t(24, 32, "Tamanho em milhões de parâmetros", 16, peso=700, anc="start")]
dados = [("DistilBERT", 66), ("BERT Base", 110), ("BERTimbau Base", 110), ("BERT Large", 340)]
esc = 270 / 340
for i, (n, v) in enumerate(dados):
    y = 56 + i * 44
    c.append(t(130, y + 21, n, 13.5, anc="end"))
    c.append(f'<rect x="140" y="{y + 4}" width="{v * esc:.0f}" height="24" rx="4" fill="{AZUL}"/>')
    c.append(t(148 + v * esc, y + 21, str(v), 13.5, TEXTO, 700, "start"))
c.append(f'<line x1="140" y1="52" x2="140" y2="{56 + 4 * 44}" stroke="{BORDA}" stroke-width="1.5"/>')
c.append(t(24, 256, "Fontes: artigo do BERT (2019), DistilBERT (2019), cartão do BERTimbau.", 11.5, SUAVE, anc="start"))
FIG["grafico-tamanho"] = svg(276, "\n".join(c), "Parâmetros: DistilBERT 66 milhões, BERT Base 110, BERTimbau Base 110, BERT Large 340")

# Gráfico B: tokens da mesma nota clínica
c = [t(24, 32, "Quantos tokens tem a mesma nota clínica?", 16, peso=700, anc="start")]
c.append(t(24, 54, "“Paciente hipertensa, em uso de losartana, refere", 12, SUAVE, anc="start"))
c.append(t(24, 72, "dispneia e dor torácica há dois dias.”", 12, SUAVE, anc="start"))
dados = [("BERT em inglês", 33, LARANJA), ("BioBERTpt", 27, AZUL), ("BERTimbau", 26, AZUL)]
esc = 260 / 33
for i, (n, v, cor) in enumerate(dados):
    y = 88 + i * 44
    c.append(t(138, y + 21, n, 13.5, anc="end"))
    c.append(f'<rect x="148" y="{y + 4}" width="{v * esc:.0f}" height="24" rx="4" fill="{cor}"/>')
    c.append(t(156 + v * esc, y + 21, str(v), 13.5, TEXTO, 700, "start"))
c.append(f'<line x1="148" y1="84" x2="148" y2="{88 + 3 * 44}" stroke="{BORDA}" stroke-width="1.5"/>')
c.append(t(24, 246, "Contado com os tokenizadores de cada modelo (dez. 2026).", 11.5, SUAVE, anc="start"))
c.append(t(24, 264, "O modelo em inglês ainda tira os acentos: “há” vira “ha”.", 11.5, SUAVE, anc="start"))
FIG["grafico-tokens"] = svg(284, "\n".join(c), "A mesma nota clínica: 33 tokens no BERT em inglês, 27 no BioBERTpt e 26 no BERTimbau")

if __name__ == "__main__":
    saida = sys.argv[1]
    os.makedirs(saida, exist_ok=True)
    for nome, conteudo in FIG.items():
        with open(os.path.join(saida, nome + ".svg"), "w", encoding="utf-8") as f:
            f.write(conteudo)
    print("ok", len(FIG), "figuras")
