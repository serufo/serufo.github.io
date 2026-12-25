"""Gera aulas/bert/bert-na-pratica.ipynb (notebook da aula BERT na prática).

Uso: python3 -I gerar_notebook.py <saida.ipynb>
"""
import sys
import nbformat as nbf

C = []  # células


def md(t):
    C.append(nbf.v4.new_markdown_cell(t.strip()))


def code(t):
    C.append(nbf.v4.new_code_cell(t.strip()))


md("""
# BERT na prática

Notebook da aula **BERT na prática** do Prof. Serufo: <https://serufo.github.io/aulas/bert/>

Você vai:

1. Ver como o BERT corta o texto em pedaços (tokenização WordPiece).
2. Pedir ao BERT para adivinhar uma palavra escondida.
3. Ajustar o BERT para dizer se uma crítica de filme é positiva ou negativa.
4. Testar modelos em português, inclusive um treinado com textos clínicos.

**Antes de começar:** no menu *Ambiente de execução › Alterar o tipo de ambiente de execução*, escolha **GPU T4**. Sem GPU tudo funciona, mas o ajuste fino fica bem mais lento.

Aula baseada em *A Complete Guide to BERT with Code*, de Bradney Smith (Towards Data Science, 2024). Código próprio.
""")

code("""
# O Colab já traz o transformers e o torch. Esta linha garante o datasets.
!pip -q install datasets
""")

code("""
import numpy as np
import torch
from transformers import AutoTokenizer

dispositivo = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Rodando em:", dispositivo)
""")

md("""
## 1. Do texto aos números: o tokenizador

O BERT não lê letras. Ele lê **tokens**: palavras inteiras ou pedaços de palavras.
Pedaços que continuam uma palavra começam com `##`.
""")

code("""
tok = AutoTokenizer.from_pretrained("google-bert/bert-base-uncased")

frase = "The patient has dyspnea and chest pain."
codificado = tok(frase)
print(tok.convert_ids_to_tokens(codificado["input_ids"]))
print(codificado["input_ids"])
""")

md("""
Repare em três coisas:

- `[CLS]` abre e `[SEP]` fecha a frase. Esses tokens especiais são postos sozinhos.
- *dyspnea* virou quatro pedaços (`d`, `##ys`, `##p`, `##nea`), porque não está no vocabulário de 30.522 tokens.
- Cada token vira um número (o seu ID no vocabulário).
""")

code("""
print("Tamanho do vocabulário:", len(tok))
for t in tok.all_special_tokens:
    print(t, tok.convert_tokens_to_ids(t))
""")

md("""
### Duas frases de uma vez

Para tarefas com pares (pergunta e resposta, por exemplo), o BERT recebe duas frases.
`token_type_ids` diz a qual frase cada token pertence (0 = primeira, 1 = segunda).
`attention_mask` marca com 1 os tokens reais e com 0 o enchimento `[PAD]`.
""")

code("""
par = tok("Is it raining?", "Take an umbrella.", padding="max_length", max_length=14)
print(tok.convert_ids_to_tokens(par["input_ids"]))
print("token_type_ids:", par["token_type_ids"])
print("attention_mask:", par["attention_mask"])
""")

md("""
## 2. Adivinhar a palavra escondida

No pré-treino o BERT aprendeu a preencher lacunas marcadas com `[MASK]`.
O `pipeline` do Hugging Face faz isso em uma linha.
""")

code("""
from transformers import pipeline

preencher = pipeline("fill-mask", model="google-bert/bert-base-uncased", device=dispositivo)
for r in preencher("A man was [MASK] on the river."):
    print(f"{r['token_str']:>12}  {r['score']:.3f}")
""")

md("""
Agora em português, com o **BERTimbau** (BERT treinado com textos brasileiros, da NeuralMind).
""")

code("""
preencher_pt = pipeline("fill-mask", model="neuralmind/bert-base-portuguese-cased", device=dispositivo)
for r in preencher_pt("Um homem estava [MASK] no rio."):
    print(f"{r['token_str']:>12}  {r['score']:.3f}")
""")

md("""
## 3. Ajuste fino: crítica positiva ou negativa?

Vamos usar críticas de filmes do IMDb, como no artigo original.
Para caber em poucos minutos, usamos 2.000 críticas para treinar e 500 para validar.

### 3.1 Dados
""")

code("""
from datasets import load_dataset

imdb = load_dataset("stanfordnlp/imdb")
treino = imdb["train"].shuffle(seed=42).select(range(2000))
valid = imdb["test"].shuffle(seed=42).select(range(500))

def limpar(exemplo):
    # As críticas trazem quebras de linha em HTML. Tiramos e deixamos o resto.
    exemplo["text"] = " ".join(exemplo["text"].replace("<br />", " ").split())
    return exemplo

treino = treino.map(limpar)
valid = valid.map(limpar)
print(treino[0]["text"][:300], "...")
print("Rótulo:", treino[0]["label"], "(0 = negativa, 1 = positiva)")
""")

md("""
### 3.2 Tokenizar e montar os lotes

Cortamos cada crítica em 256 tokens (o máximo do BERT é 512) para treinar mais rápido.
""")

code("""
from torch.utils.data import DataLoader

TAMANHO = 256

def tokenizar(lote):
    return tok(lote["text"], truncation=True, padding="max_length", max_length=TAMANHO)

colunas = ["input_ids", "token_type_ids", "attention_mask", "label"]
treino_tok = treino.map(tokenizar, batched=True).with_format("torch", columns=colunas)
valid_tok = valid.map(tokenizar, batched=True).with_format("torch", columns=colunas)

carregador_treino = DataLoader(treino_tok, batch_size=16, shuffle=True)
carregador_valid = DataLoader(valid_tok, batch_size=32)
""")

md("""
### 3.3 O modelo: BERT + uma camada de classificação

`BertForSequenceClassification` pega o vetor do token `[CLS]` e passa por uma camada linear
com uma saída por classe. Essa camada nasce com pesos aleatórios. O aviso que aparece
ao carregar diz exatamente isso: ela ainda precisa ser treinada.
""")

code("""
from transformers import BertForSequenceClassification, get_linear_schedule_with_warmup

torch.manual_seed(42)
modelo = BertForSequenceClassification.from_pretrained("google-bert/bert-base-uncased", num_labels=2)
modelo.to(dispositivo)

EPOCAS = 2
otimizador = torch.optim.AdamW(modelo.parameters(), lr=2e-5)  # taxa pequena: o BERT já sabe muito
passos = len(carregador_treino) * EPOCAS
agenda = get_linear_schedule_with_warmup(otimizador, num_warmup_steps=int(0.1 * passos), num_training_steps=passos)
""")

md("""
> **Por que `lr=2e-5`?** O artigo original deixa a taxa padrão do `AdamW` (0,001).
> Para ajustar o BERT, o artigo do BERT recomenda taxas entre 2e-5 e 5e-5. Com 0,001 o treino costuma desandar.

### 3.4 Treinar e validar
""")

code("""
def avaliar(modelo, carregador):
    modelo.eval()
    acertos, total = 0, 0
    with torch.no_grad():
        for lote in carregador:
            lote = {k: v.to(dispositivo) for k, v in lote.items()}
            rotulos = lote.pop("label")
            logits = modelo(**lote).logits
            acertos += (logits.argmax(dim=-1) == rotulos).sum().item()
            total += len(rotulos)
    return acertos / total

historico = []
for epoca in range(EPOCAS):
    modelo.train()
    for passo, lote in enumerate(carregador_treino):
        lote = {k: v.to(dispositivo) for k, v in lote.items()}
        saida = modelo(**{k: v for k, v in lote.items() if k != "label"}, labels=lote["label"])
        saida.loss.backward()
        torch.nn.utils.clip_grad_norm_(modelo.parameters(), 1.0)  # evita passos grandes demais
        otimizador.step()
        agenda.step()
        otimizador.zero_grad()
        historico.append(saida.loss.item())
        if passo % 25 == 0:
            print(f"época {epoca + 1}, passo {passo:3d}, perda {saida.loss.item():.3f}")
    print(f"Acurácia na validação depois da época {epoca + 1}: {avaliar(modelo, carregador_valid):.1%}")
""")

code("""
import matplotlib.pyplot as plt

media = np.convolve(historico, np.ones(10) / 10, mode="valid")
plt.figure(figsize=(7, 3.5))
plt.plot(historico, alpha=0.3, label="perda em cada lote")
plt.plot(range(9, len(historico)), media, linewidth=2, label="média de 10 lotes")
plt.xlabel("passo de treino")
plt.ylabel("perda")
plt.title("A perda cai enquanto o BERT aprende a tarefa")
plt.legend()
plt.show()
""")

md("""
### 3.5 Usar o modelo ajustado
""")

code("""
def prever(textos):
    modelo.eval()
    entrada = tok(textos, truncation=True, padding=True, max_length=TAMANHO, return_tensors="pt").to(dispositivo)
    with torch.no_grad():
        probs = torch.softmax(modelo(**entrada).logits, dim=-1)
    for texto, p in zip(textos, probs):
        print(f"positiva {p[1]:.0%} | {texto}")

prever([
    "One of the best films I have seen this year. The cast is wonderful.",
    "A boring, predictable story. I almost left the cinema.",
    "It was fine, nothing special.",
])
""")

md("""
## 4. Na saúde: BERT em português clínico

Um modelo treinado em inglês corta palavras em português em muitos pedaços.
Modelos treinados com textos em português (BERTimbau) e com textos clínicos (BioBERTpt, da PUCPR) cortam menos
e conhecem melhor o vocabulário.
""")

code("""
tok_pt = AutoTokenizer.from_pretrained("neuralmind/bert-base-portuguese-cased")
tok_bio = AutoTokenizer.from_pretrained("pucpr/biobertpt-all")

nota = "Paciente hipertensa, em uso de losartana, refere dispneia e dor torácica há dois dias."
for nome, t in [("BERT em inglês", tok), ("BERTimbau", tok_pt), ("BioBERTpt", tok_bio)]:
    pedacos = t.tokenize(nota)
    print(f"{nome:15} {len(pedacos):2d} tokens: {pedacos}")
""")

md("""
O BioBERTpt também preenche lacunas. As frases abaixo são as do exemplo oficial do modelo.

> O BioBERTpt tem licença **CC BY-NC 4.0**: uso livre para ensino e pesquisa, sem uso comercial.
""")

code("""
preencher_bio = pipeline("fill-mask", model="pucpr/biobertpt-all", device=dispositivo)
for frase in ["O paciente recebeu [MASK] do hospital.", "O médico receitou a medicação para controlar a [MASK]."]:
    print(frase)
    for r in preencher_bio(frase):
        print(f"   {r['token_str']:>14}  {r['score']:.3f}")
""")

md("""
### Antes de usar com dados reais

- Prontuário é dado pessoal sensível (LGPD). Anonimize e tenha aprovação do comitê de ética.
- Valide com dados do seu serviço, não só com o conjunto público.
- Notas longas passam de 512 tokens: corte em partes ou use um modelo para textos longos.
- Meça o desempenho por grupo (idade, sexo, unidade) para achar vieses.

## Para ir além

- Aula completa, com figuras: <https://serufo.github.io/aulas/bert/>
- Artigo original do BERT: Devlin et al., 2019, <https://arxiv.org/abs/1810.04805>
- Artigo que inspirou esta aula: Bradney Smith, *A Complete Guide to BERT with Code*, Towards Data Science, 2024.
""")

nb = nbf.v4.new_notebook()
nb["cells"] = C
nb["metadata"] = {
    "colab": {"provenance": [], "gpuType": "T4"},
    "accelerator": "GPU",
    "kernelspec": {"name": "python3", "display_name": "Python 3"},
    "language_info": {"name": "python"},
}
nbf.write(nb, sys.argv[1])
print("ok", len(C), "células")
