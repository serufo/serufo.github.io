# -*- coding: utf-8 -*-
"""Página "Modelo de avaliação final" de Práticas (material para professores).

Adaptado da "Estrutura de Avaliação Final - IA aplicado a saúde", da disciplina
Inteligência Artificial Aplicada à Pesquisa e à Saúde (pós-graduação da Faculdade
de Medicina da UFMG), do professor Serufo. Gera praticas/avaliacao-final.html e os
modelos para baixar em praticas/modelos/.
"""
import html
import os

e = html.escape
SLUG = "avaliacao-final"
TITULO = "Modelo de avaliação final: IA na pesquisa em saúde"
RESUMO = ("Portfólio com diário de prompts, revisão da literatura com IA e um experimento no Colab, "
          "com rubrica de 100 pontos. Pronto para adaptar à sua disciplina.")

RUBRICA = [
    ("Diário de prompts (processo iterativo)", 35,
     "Os prompts estão bem documentados? O aluno demonstrou senso crítico ao avaliar as respostas da IA? "
     "Houve refinamento claro entre o prompt inicial e o ajustado para corrigir erros ou melhorar a qualidade?"),
    ("Revisão de literatura (Parte 1)", 25,
     "Uso adequado de IA para criar strings de busca. O texto gerado é coerente, está fundamentado na literatura "
     "(sem alucinações) e segue princípios estruturais adequados (PRISMA)?"),
    ("Execução técnica no Colab (Parte 2)", 25,
     "O dataset sintético faz sentido para a área da saúde? As análises descritivas estão corretas? "
     "O modelo preditivo roda sem erros e apresenta métricas adequadas para o problema?"),
    ("Reflexão crítica final", 15,
     "Um breve parágrafo, escrito pelo próprio aluno, refletindo sobre os limites da IA nas tarefas executadas "
     "(vieses, alucinações, facilidades e dificuldades técnicas)."),
]

DIARIO = [
    ("Objetivo da tarefa", "Ex.: gerar código para criar dados sintéticos de pacientes com diabetes."),
    ("Ferramenta utilizada", "Ex.: ChatGPT, Claude, Gemini, Elicit, Perplexity."),
    ("Prompt inicial", "O texto exato enviado para a IA."),
    ("Avaliação do resultado inicial", "O que a IA acertou? O que faltou? Houve alucinação ou erro de código?"),
    ("Ajuste ou refinamento (prompt secundário)", "Como o prompt foi reescrito para consertar o erro."),
    ("Resultado final", "Atingiu o objetivo? Qual foi o aprendizado?"),
]

EXEMPLO = [
    ("Objetivo da tarefa", "Gerar um conjunto sintético de 500 pacientes com hipertensão para treinar um modelo de risco."),
    ("Ferramenta utilizada", "Um chat de LLM de uso geral, com temperatura padrão."),
    ("Prompt inicial", "\"Crie um código Python que gere dados de pacientes hipertensos.\""),
    ("Avaliação do resultado inicial", "O código rodou, mas criou idades de 0 a 100 anos sorteadas por igual, "
     "pressão sistólica sem relação com a idade e um desfecho sorteado ao acaso. Os dados não servem para modelar nada."),
    ("Ajuste ou refinamento", "\"Gere 500 pacientes adultos (30 a 85 anos) com semente fixa. A pressão sistólica deve "
     "subir com a idade e o IMC. O desfecho 'evento cardiovascular em 5 anos' deve depender da pressão, do tabagismo e da idade, "
     "com prevalência perto de 15%. Explique em comentários cada relação e não use dados reais.\""),
    ("Resultado final", "Os dados passaram a ter relações plausíveis e o desfecho ficou com 14,8% de eventos. "
     "Aprendizado: o primeiro prompt não dizia que relações eu esperava; a IA preencheu o vazio com ruído."),
]

PRATICAS_LIGADAS = [
    ("s1-dados-de-saude-e-ia-responsavel", "S1 · Dados sintéticos e IA responsável", "para a geração de dados sintéticos"),
    ("03-visualizacao-de-dados", "03 · Visualização de dados", "para os gráficos da análise descritiva"),
    ("07-classificacao-e-metricas", "07 · Classificação e métricas", "para o modelo e as métricas"),
    ("s8-extracao-estruturada-de-evolucao-clinica", "S8 a S12 · Laboratórios de IA generativa", "para treinar a arquitetura dos prompts"),
]

CSS = r"""
.av-grade{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:16px}
.av-cartao{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:20px;box-shadow:var(--shadow);min-width:0}
.av-cartao h3{font-size:1.08rem;margin:0 0 8px;color:var(--text)}
.av-cartao p,.av-cartao li{font-size:.95rem;color:var(--text-muted)}
.av-cartao ol,.av-cartao ul{padding-left:20px;margin:0}
.av-cartao li{margin:6px 0}
.av-fluxo{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:14px;overflow-x:auto}
.av-fluxo svg{display:block;width:100%;min-width:640px;height:auto}
.av-fluxo .cx{fill:rgba(var(--tint),.08);stroke:rgba(var(--tint),.55);stroke-width:1.5}
.av-fluxo .cx2{fill:rgba(var(--tint),.18);stroke:var(--secondary);stroke-width:2}
.av-fluxo text{fill:var(--text);font:600 13px 'Inter',system-ui,sans-serif}
.av-fluxo .rot{fill:var(--text-muted);font:700 12px 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.04em}
.av-fluxo .seta{stroke:var(--secondary);stroke-width:1.8;fill:none}
.av-fluxo .ponta{fill:var(--secondary)}
.av-tabela{overflow-x:auto;margin:10px 0}
.av-tabela table{border-collapse:collapse;width:100%;font-size:.94rem}
.av-tabela th,.av-tabela td{border:1px solid var(--border);padding:10px 12px;text-align:left;vertical-align:top;color:var(--text)}
.av-tabela th{background:rgba(var(--tint),.08)}
.av-tabela td.pts{text-align:center;font-weight:700;white-space:nowrap;color:var(--secondary)}
.av-tabela tfoot td{font-weight:700}
.av-barra{display:flex;height:16px;border-radius:999px;overflow:hidden;margin:14px 0 6px;border:1px solid var(--border)}
.av-barra span{display:block;height:100%}
.av-legenda{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:.85rem;color:var(--text-muted)}
.av-legenda i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:middle}
.av-aviso{margin-top:14px;padding:14px 16px;border-left:4px solid var(--secondary);background:rgba(var(--tint),.06);border-radius:0 10px 10px 0;font-size:.94rem;color:var(--text)}
.av-baixar{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
"""

CORES = ["#0ea5e9", "#22c55e", "#f59e0b", "#a855f7"]


def _svg_fluxo():
    caixas_p1 = ["Pergunta PICO", "Strings de busca (MeSH, booleanos)", "Triagem e extração com IA", "Rascunho da introdução", "Conferência das referências"]
    caixas_p2 = ["Dados sintéticos", "Estatística descritiva e gráficos", "Relatório de EDA", "Modelo com treino e teste", "Métricas e leitura crítica"]
    w, h = 980, 330
    partes = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="av-fluxo-t">'
              '<title id="av-fluxo-t">Fluxo da avaliação: a Parte 1 vai da pergunta PICO à conferência das referências, a Parte 2 vai dos dados '
              'sintéticos às métricas, e as duas alimentam o diário de prompts e a reflexão crítica.</title>'
              '<defs><marker id="av-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
              '<path class="ponta" d="M0,0 L10,5 L0,10 z"/></marker></defs>']

    def linha(y, rotulo, caixas):
        partes.append(f'<text class="rot" x="10" y="{y - 32}">{e(rotulo)}</text>')
        larg, gap, x0 = 168, 22, 10
        for i, t in enumerate(caixas):
            x = x0 + i * (larg + gap)
            partes.append(f'<rect class="cx" x="{x}" y="{y - 22}" width="{larg}" height="54" rx="10"/>')
            palavras, l1, l2 = t.split(), "", ""
            for p in palavras:
                if len((l1 + " " + p).strip()) <= 20 and not l2:
                    l1 = (l1 + " " + p).strip()
                else:
                    l2 = (l2 + " " + p).strip()
            if l2:
                partes.append(f'<text x="{x + larg / 2}" y="{y}" text-anchor="middle">{e(l1)}</text>'
                              f'<text x="{x + larg / 2}" y="{y + 17}" text-anchor="middle">{e(l2)}</text>')
            else:
                partes.append(f'<text x="{x + larg / 2}" y="{y + 9}" text-anchor="middle">{e(l1)}</text>')
            if i < len(caixas) - 1:
                partes.append(f'<line class="seta" x1="{x + larg + 2}" y1="{y + 5}" x2="{x + larg + gap - 2}" y2="{y + 5}" marker-end="url(#av-p)"/>')
        return x0 + len(caixas) * (larg + gap) - gap

    fim = linha(62, "PARTE 1 · LITERATURA COM IA", caixas_p1)
    linha(182, "PARTE 2 · EXPERIMENTO NO COLAB", caixas_p2)
    # faixa do diário
    partes.append(f'<rect class="cx2" x="10" y="262" width="{fim - 10}" height="54" rx="12"/>')
    partes.append(f'<text x="{(fim + 10) / 2}" y="285" text-anchor="middle">Diário de prompts: cada passo crítico registrado (prompt, avaliação, ajuste, resultado)</text>')
    partes.append(f'<text x="{(fim + 10) / 2}" y="304" text-anchor="middle">e, no fim, a reflexão crítica escrita pelo próprio aluno</text>')
    for x in (94, 474, 854):
        partes.append(f'<line class="seta" x1="{x}" y1="219" x2="{x}" y2="258" marker-end="url(#av-p)"/>')
    partes.append("</svg>")
    return "".join(partes)


def _modelo_md():
    linhas = [f"# {TITULO}", "",
              "Adaptado da avaliação final da disciplina Inteligência Artificial Aplicada à Pesquisa e à Saúde "
              "(pós-graduação da Faculdade de Medicina da UFMG), do professor Serufo. Fonte: https://serufo.github.io/praticas/avaliacao-final.html", "",
              "## Objetivo geral", "",
              "Avaliar a capacidade do aluno de integrar ferramentas de IA generativa nas etapas fundamentais da pesquisa em saúde, "
              "da revisão da literatura à análise preditiva de dados. O foco principal não é apenas o resultado final, mas o "
              "processo crítico de iteração e refinamento de prompts com as ferramentas de IA.", "",
              "## Formato de entrega: portfólio de projeto", "",
              "1. Relatório técnico: introdução ou revisão (Parte 1) e o link para o notebook (Parte 2).",
              "2. Diário de prompts (obrigatório): anexo com todas as interações com a IA, no formato abaixo.", "",
              "## Parte 1: busca da literatura, revisão e escrita", "",
              "Tema: o tema de pesquisa em saúde proposto pelo aluno durante o semestre.", "",
              "1. Estratégia de busca: usar IA para formular strings de busca avançadas (descritores MeSH, operadores booleanos) para PubMed e Scopus, a partir da pergunta de pesquisa no formato PICO.",
              "2. Triagem e extração: usar ferramentas de IA para literatura (como Elicit, Consensus, Perplexity ou fluxos próprios) para buscar, selecionar e extrair dados dos principais artigos.",
              "3. Escrita assistida: usar a IA para estruturar um rascunho da Introdução ou da Revisão da Literatura (no máximo 2 páginas). A IA deve ser orientada a citar as fontes reais encontradas no passo 2, e o aluno deve revisar criticamente para evitar referências inventadas.", "",
              "## Parte 2: experimentação no Google Colab", "",
              "1. Dados sintéticos: pedir à IA um script em Python (pandas, numpy, faker) que crie um conjunto sintético realista com pelo menos 5 variáveis ligadas ao tema (ex.: idade, pressão arterial, biomarcadores, desfecho clínico).",
              "2. Estatística descritiva e visualização: tabelas descritivas e pelo menos 2 gráficos relevantes (boxplot, dispersão, histograma), mais um relatório automático de análise exploratória (ydata-profiling).",
              "3. Modelo de predição simples: um pipeline básico de machine learning (scikit-learn) para prever um desfecho clínico, com divisão treino e teste e métricas de avaliação (acurácia, precisão, recall ou RMSE).", "",
              "## Diário de prompts (repita o bloco para cada passo crítico)", ""]
    for campo, dica in DIARIO:
        linhas += [f"**{campo}:** ", f"<!-- {dica} -->", ""]
    linhas += ["## Rubrica (100 pontos)", "", "| Critério | Descrição | Pontos |", "|---|---|---|"]
    for nome, pts, desc in RUBRICA:
        linhas.append(f"| {nome} | {desc} | {pts} |")
    linhas += ["| **Total** | | **100** |", ""]
    return "\n".join(linhas)


def _diario_md():
    linhas = ["# Diário de prompts", "", "Nome:  ", "Tema da pesquisa:  ", "",
              "Repita o bloco abaixo para cada passo crítico. Cole os prompts exatamente como enviou.", ""]
    for i in (1, 2, 3):
        linhas += [f"## Passo {i}", ""]
        for campo, dica in DIARIO:
            linhas += [f"**{campo}:** ", f"<!-- {dica} -->", ""]
    linhas += ["## Reflexão crítica final", "", "<!-- Um parágrafo seu sobre os limites da IA nas tarefas: vieses, alucinações, facilidades e dificuldades técnicas. -->", ""]
    return "\n".join(linhas)


def gerar(pasta, moldura, css_comum):
    """Grava praticas/avaliacao-final.html e os modelos .md. Devolve o caminho da página."""
    pasta_mod = os.path.join(pasta, "modelos")
    os.makedirs(pasta_mod, exist_ok=True)
    with open(os.path.join(pasta_mod, "avaliacao-final-modelo.md"), "w", encoding="utf-8") as f:
        f.write(_modelo_md())
    with open(os.path.join(pasta_mod, "diario-de-prompts.md"), "w", encoding="utf-8") as f:
        f.write(_diario_md())

    barra = "".join(f'<span style="width:{pts}%;background:{CORES[i]}"></span>' for i, (_, pts, _) in enumerate(RUBRICA))
    legenda = "".join(f'<span><i style="background:{CORES[i]}"></i>{e(n)}: {pts}</span>' for i, (n, pts, _) in enumerate(RUBRICA))
    linhas_rub = "".join(f'<tr><th scope="row">{e(n)}</th><td>{e(d)}</td><td class="pts">{pts}</td></tr>' for n, pts, d in RUBRICA)
    linhas_diario = "".join(f'<tr><th scope="row">{e(c)}</th><td>{e(d)}</td></tr>' for c, d in DIARIO)
    linhas_ex = "".join(f'<tr><th scope="row">{e(c)}</th><td>{e(d)}</td></tr>' for c, d in EXEMPLO)
    ligadas = "".join(f'<li><a href="{s}.html">{e(t)}</a>, {e(p)}</li>' for s, t, p in PRATICAS_LIGADAS)

    corpo = f"""
<section class="pg-hero nb-hero">
  <div class="container">
    <div class="nb-migalha" role="navigation" aria-label="Caminho"><a href="./">Práticas</a> › <a href="./#professores">Para professores</a></div>
    <span class="badge"><i class="fas fa-clipboard-check" aria-hidden="true"></i>Para professores</span>
    <h1>Modelo de avaliação final: <span>IA na pesquisa em saúde</span></h1>
    <p class="lead">Uma avaliação que pontua o processo, não só o produto: o aluno usa IA generativa para revisar a literatura e para montar um experimento no Colab, e registra cada prompt, cada erro da IA e cada correção num diário. Adaptado da disciplina Inteligência Artificial Aplicada à Pesquisa e à Saúde, da pós-graduação da Faculdade de Medicina da UFMG.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="modelos/avaliacao-final-modelo.md" download><i class="fas fa-download" aria-hidden="true"></i><span>Baixar o modelo (.md)</span></a>
      <a class="btn btn-outline" href="modelos/diario-de-prompts.md" download><i class="fas fa-file-lines" aria-hidden="true"></i><span>Baixar o diário de prompts</span></a>
    </div>
  </div>
</section>
<section class="pg-secao">
  <div class="container">
    <h2>Objetivo geral</h2>
    <p class="sub">Avaliar a capacidade do aluno de integrar ferramentas de IA generativa nas etapas fundamentais da pesquisa em saúde, da revisão da literatura à análise preditiva de dados. O foco principal não é apenas o resultado final, mas o <b>processo crítico de iteração e refinamento de prompts</b>.</p>
    <div class="av-fluxo" aria-label="Fluxo da avaliação">{_svg_fluxo()}</div>
  </div>
</section>
<section class="pg-secao alt">
  <div class="container">
    <h2>Formato de entrega</h2>
    <p class="sub">O aluno entrega um portfólio de projeto com dois elementos.</p>
    <div class="av-grade">
      <div class="av-cartao"><h3><i class="fas fa-file-alt" aria-hidden="true"></i> 1. Relatório técnico</h3><p>A introdução ou revisão da literatura (Parte 1) e o link para o notebook no Colab (Parte 2).</p></div>
      <div class="av-cartao"><h3><i class="fas fa-list-check" aria-hidden="true"></i> 2. Diário de prompts (obrigatório)</h3><p>Um anexo com <b>todas</b> as interações com a IA, na estrutura abaixo, para cada passo crítico.</p></div>
    </div>
    <div class="av-tabela"><table><thead><tr><th scope="col">Campo</th><th scope="col">O que registrar</th></tr></thead><tbody>{linhas_diario}</tbody></table></div>
    <h3>Um exemplo de passo preenchido</h3>
    <p class="sub">Exemplo escrito para esta página, para mostrar o nível de detalhe esperado.</p>
    <div class="av-tabela"><table><tbody>{linhas_ex}</tbody></table></div>
  </div>
</section>
<section class="pg-secao">
  <div class="container">
    <h2>As duas partes do trabalho</h2>
    <div class="av-grade">
      <div class="av-cartao"><h3><i class="fas fa-magnifying-glass" aria-hidden="true"></i> Parte 1 · Busca da literatura, revisão e escrita</h3>
        <p><b>Tema:</b> o tema de pesquisa em saúde proposto pelo aluno durante o semestre. <b>Objetivo:</b> usar IA para otimizar a busca, a triagem e a escrita de uma introdução estruturada, inspirada nas diretrizes PRISMA.</p>
        <ol>
          <li><b>Estratégia de busca:</b> usar IA para formular strings avançadas (descritores MeSH, operadores booleanos) para PubMed e Scopus, a partir da pergunta no formato PICO.</li>
          <li><b>Triagem e extração:</b> usar ferramentas de IA para literatura (como Elicit, Consensus, Perplexity ou fluxos próprios) para buscar, selecionar e extrair dados dos principais artigos.</li>
          <li><b>Escrita assistida:</b> usar a IA para estruturar um rascunho da Introdução ou da Revisão da Literatura, com no máximo 2 páginas.</li>
        </ol>
        <p class="av-aviso"><b>Atenção:</b> a IA deve ser orientada a citar as fontes reais encontradas no passo 2. O aluno revisa cada referência para evitar citações inventadas.</p>
      </div>
      <div class="av-cartao"><h3><i class="fas fa-laptop-code" aria-hidden="true"></i> Parte 2 · Experimentação no Google Colab</h3>
        <p><b>Objetivo:</b> usar LLMs como assistentes de programação para gerar e analisar dados sobre o tema. Toda a execução acontece no Colab.</p>
        <ol>
          <li><b>Dados sintéticos:</b> um script em Python (pandas, numpy, faker) que crie um conjunto realista com pelo menos 5 variáveis do tema, como idade, pressão arterial, biomarcadores e desfecho clínico.</li>
          <li><b>Estatística descritiva e visualização:</b> tabelas descritivas, pelo menos 2 gráficos relevantes (boxplot, dispersão, histograma) e um relatório automático de análise exploratória (ydata-profiling).</li>
          <li><b>Modelo de predição simples:</b> um pipeline básico em scikit-learn para prever um desfecho clínico, com divisão treino e teste e métricas (acurácia, precisão, recall ou RMSE).</li>
        </ol>
        <p>Notebooks de Práticas que ajudam a preparar a turma:</p>
        <ul>{ligadas}</ul>
      </div>
    </div>
  </div>
</section>
<section class="pg-secao alt" id="rubrica">
  <div class="container">
    <h2>Rubrica de avaliação: 100 pontos</h2>
    <p class="sub">Mais de um terço da nota vai para o diário de prompts: é ali que aparece o senso crítico diante das respostas da IA.</p>
    <div class="av-barra" role="img" aria-label="Distribuição dos 100 pontos: 35, 25, 25 e 15">{barra}</div>
    <div class="av-legenda">{legenda}</div>
    <div class="av-tabela"><table><thead><tr><th scope="col">Critério</th><th scope="col">Descrição</th><th scope="col">Pontos</th></tr></thead>
      <tbody>{linhas_rub}</tbody><tfoot><tr><td colspan="2">Total</td><td class="pts">100</td></tr></tfoot></table></div>
    <div class="av-baixar">
      <a class="btn btn-primary" href="modelos/avaliacao-final-modelo.md" download><i class="fas fa-download" aria-hidden="true"></i><span>Baixar o modelo completo</span></a>
      <a class="btn btn-outline" href="./#saude"><i class="fas fa-heart-pulse" aria-hidden="true"></i><span>Ver os laboratórios de saúde</span></a>
    </div>
    <p class="nb-aviso"><i class="fas fa-circle-info" aria-hidden="true"></i> Os modelos estão em Markdown: abrem em qualquer editor de texto e podem ser colados no Google Docs, no Word ou no Moodle. Adapte o tema, os pesos e as ferramentas à sua turma.</p>
  </div>
</section>
"""
    pg = moldura(f"{TITULO} | Práticas | Serufo", RESUMO, f"praticas/{SLUG}.html", "praticas", corpo, css_comum + CSS, "")
    caminho = os.path.join(pasta, f"{SLUG}.html")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(pg)
    return caminho
