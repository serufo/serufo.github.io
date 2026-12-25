# Modelo de avaliação final: IA na pesquisa em saúde

Adaptado da avaliação final da disciplina Inteligência Artificial Aplicada à Pesquisa e à Saúde (pós-graduação da Faculdade de Medicina da UFMG), do professor Serufo. Fonte: https://serufo.github.io/praticas/avaliacao-final.html

## Objetivo geral

Avaliar a capacidade do aluno de integrar ferramentas de IA generativa nas etapas fundamentais da pesquisa em saúde, da revisão da literatura à análise preditiva de dados. O foco principal não é apenas o resultado final, mas o processo crítico de iteração e refinamento de prompts com as ferramentas de IA.

## Formato de entrega: portfólio de projeto

1. Relatório técnico: introdução ou revisão (Parte 1) e o link para o notebook (Parte 2).
2. Diário de prompts (obrigatório): anexo com todas as interações com a IA, no formato abaixo.

## Parte 1: busca da literatura, revisão e escrita

Tema: o tema de pesquisa em saúde proposto pelo aluno durante o semestre.

1. Estratégia de busca: usar IA para formular strings de busca avançadas (descritores MeSH, operadores booleanos) para PubMed e Scopus, a partir da pergunta de pesquisa no formato PICO.
2. Triagem e extração: usar ferramentas de IA para literatura (como Elicit, Consensus, Perplexity ou fluxos próprios) para buscar, selecionar e extrair dados dos principais artigos.
3. Escrita assistida: usar a IA para estruturar um rascunho da Introdução ou da Revisão da Literatura (no máximo 2 páginas). A IA deve ser orientada a citar as fontes reais encontradas no passo 2, e o aluno deve revisar criticamente para evitar referências inventadas.

## Parte 2: experimentação no Google Colab

1. Dados sintéticos: pedir à IA um script em Python (pandas, numpy, faker) que crie um conjunto sintético realista com pelo menos 5 variáveis ligadas ao tema (ex.: idade, pressão arterial, biomarcadores, desfecho clínico).
2. Estatística descritiva e visualização: tabelas descritivas e pelo menos 2 gráficos relevantes (boxplot, dispersão, histograma), mais um relatório automático de análise exploratória (ydata-profiling).
3. Modelo de predição simples: um pipeline básico de machine learning (scikit-learn) para prever um desfecho clínico, com divisão treino e teste e métricas de avaliação (acurácia, precisão, recall ou RMSE).

## Diário de prompts (repita o bloco para cada passo crítico)

**Objetivo da tarefa:** 
<!-- Ex.: gerar código para criar dados sintéticos de pacientes com diabetes. -->

**Ferramenta utilizada:** 
<!-- Ex.: ChatGPT, Claude, Gemini, Elicit, Perplexity. -->

**Prompt inicial:** 
<!-- O texto exato enviado para a IA. -->

**Avaliação do resultado inicial:** 
<!-- O que a IA acertou? O que faltou? Houve alucinação ou erro de código? -->

**Ajuste ou refinamento (prompt secundário):** 
<!-- Como o prompt foi reescrito para consertar o erro. -->

**Resultado final:** 
<!-- Atingiu o objetivo? Qual foi o aprendizado? -->

## Rubrica (100 pontos)

| Critério | Descrição | Pontos |
|---|---|---|
| Diário de prompts (processo iterativo) | Os prompts estão bem documentados? O aluno demonstrou senso crítico ao avaliar as respostas da IA? Houve refinamento claro entre o prompt inicial e o ajustado para corrigir erros ou melhorar a qualidade? | 35 |
| Revisão de literatura (Parte 1) | Uso adequado de IA para criar strings de busca. O texto gerado é coerente, está fundamentado na literatura (sem alucinações) e segue princípios estruturais adequados (PRISMA)? | 25 |
| Execução técnica no Colab (Parte 2) | O dataset sintético faz sentido para a área da saúde? As análises descritivas estão corretas? O modelo preditivo roda sem erros e apresenta métricas adequadas para o problema? | 25 |
| Reflexão crítica final | Um breve parágrafo, escrito pelo próprio aluno, refletindo sobre os limites da IA nas tarefas executadas (vieses, alucinações, facilidades e dificuldades técnicas). | 15 |
| **Total** | | **100** |
