# OKF: para que serve o Open Knowledge Format e como ele pode ajudar

## 1. O OKF em uma frase

O Open Knowledge Format (OKF) é uma especificação aberta, criada pela equipe de dados do Google Cloud, para guardar o conhecimento de uma equipe ou organização em arquivos Markdown simples, de um jeito que pessoas e agentes de IA conseguem ler.

Não é um programa, um banco de dados nem um modelo. É um combinado sobre como escrever arquivos: uma pasta, um arquivo `.md` para cada conceito, um pequeno cabeçalho em YAML no topo de cada arquivo e links comuns de Markdown ligando um conceito ao outro. Quem segue o combinado pode trocar esse conhecimento entre ferramentas, equipes e agentes sem tradução.

A primeira versão saiu em 12 de junho de 2026, assinada por Sam McVeety e Amir Hormati, do Google Cloud. A versão atual é a 0.3, de 18 de novembro de 2026, e o projeto passou a ter uma organização própria no GitHub, separada da do Google.

## 2. O problema que ele tenta resolver

Quem já colocou um agente de IA para trabalhar com dados de verdade conhece o problema. O modelo até sabe escrever SQL ou resumir um documento, mas não sabe o que a sua equipe sabe: o que cada coluna significa, qual tabela é a oficial, qual fórmula de indicador foi abandonada no ano passado, quem aprovou aquela definição.

Esse conhecimento costuma estar espalhado em catálogos de dados, wikis, comentários no código, planilhas e na cabeça de poucas pessoas. Cada equipe que constrói um agente monta esse contexto do zero, do seu jeito. Arquivos como AGENTS.md, CLAUDE.md, cofres do Obsidian e o padrão "LLM wiki" popularizado por Andrej Karpathy resolvem parte disso, mas cada um em formato próprio, sem conversar entre si.

A aposta do Google é que falta um formato, não mais um serviço. Nas palavras do anúncio, o valor de um formato de conhecimento vem de quantos o usam, não de quem é o dono.

## 3. Como é um pacote OKF

Um pacote OKF (bundle) é só uma pasta. Cada conceito vira um arquivo: uma tabela, um indicador, um procedimento, uma API, um protocolo. O caminho do arquivo é a identidade do conceito.

@@DIAGRAMA@@

Cada arquivo começa com um cabeçalho em YAML. O único campo obrigatório é `type`, que diz que tipo de coisa o arquivo descreve. Todo o resto é opcional: título, descrição, link para o recurso original, etiquetas. Depois do cabeçalho vem o texto em Markdown, e os links entre arquivos formam uma rede de relações mais rica do que a árvore de pastas.

Dois nomes de arquivo têm papel reservado. O `index.md` lista o que há em uma pasta, para o agente começar por ele e abrir só o que precisa, sem carregar o pacote inteiro no contexto. O `log.md` registra as mudanças em ordem cronológica.

Um exemplo inventado, de um estudo clínico, para mostrar o formato:

```markdown
---
type: Variável do estudo
title: Hemoglobina glicada na inclusão
description: HbA1c medida na consulta de inclusão, em porcentagem.
tags: [diabetes, laboratório]
generated: { by: agente-dicionario/1.0, at: 2026-12-15T10:00:00Z }
verified:
  - { by: "human:coordenacao-do-estudo", at: 2026-12-18T14:00:00Z }
status: stable
stale_after: 2027-06-30
sources:
  - id: protocolo
    resource: /documentos/protocolo-v3.md
    title: Protocolo do estudo, versão 3
---

# Definição

Coletada uma única vez, na inclusão. Valores acima de 6,5% entram no
critério da [definição de diabetes](/criterios/diabetes.md). [^protocolo]
```

Qualquer editor de texto abre esse arquivo. O GitHub mostra ele formatado. Um agente lê o cabeçalho para decidir se vale abrir o resto.

## 4. O que mudou de junho a novembro

| Versão | Data | O que trouxe |
|---|---|---|
| 0.1 | 12/06/2026 | O formato básico: pasta, um arquivo por conceito, cabeçalho YAML com `type` obrigatório, `index.md` e `log.md`. Saiu com um agente que gera pacotes a partir do BigQuery e um visualizador em HTML. |
| 0.2 | 24/07/2026 | Sinais de confiança, todos opcionais: de onde veio (`sources`), quem gerou (`generated`), quem conferiu (`verified`), situação (`status`: rascunho, estável, descontinuado) e data de validade (`stale_after`). Criou o tipo "Computação atestada". |
| 0.3 | 18/11/2026 | Regras formais de conformidade, metadados do pacote no `index.md` da raiz (descrição, licença, versão), campo `superseded_by` e duas mudanças que quebram compatibilidade: caminhos relativos ao arquivo e níveis de confiança que só contam revisões atuais. |

A versão 0.2 é a que mais interessa a quem trabalha com IA responsável. Ela responde a uma pergunta simples: quando agentes começam a escrever no repositório de conhecimento, dá para confiar no que está lá? A partir do campo `verified`, quem lê o pacote calcula um de três níveis:

- **Não verificado:** ninguém conferiu.
- **Confirmado por máquina:** só ferramentas ou processos automáticos conferiram.
- **Revisado por humano:** uma pessoa, identificada como `human:<id>`, conferiu.

A versão 0.3 deixou essa regra mais rígida. Uma revisão só vale se for posterior à última mudança no conteúdo. Se um agente edita um conceito que uma pessoa tinha aprovado, ele cai para "confirmado por máquina" até alguém revisar de novo. A aprovação antiga fica no histórico.

A "Computação atestada" resolve outro problema. Em vez de deixar o agente escrever a consulta que calcula um indicador importante, o pacote guarda a consulta aprovada. O agente só preenche os parâmetros permitidos, como o ano. Um verificador sem IA compara a consulta executada com a aprovada e confere se o número mostrado é o que saiu da execução. Se alguém trocou a tabela ou tirou um filtro, o valor não é mostrado.

## 5. Para que serve, na prática

- **Dar contexto a agentes de dados:** o caso que originou o formato. O agente aprende o que cada tabela e cada indicador significam antes de escrever uma consulta.
- **Documentação como código:** o conhecimento fica no Git, ao lado do código que ele descreve, com histórico, revisão por pull request e diferença linha a linha.
- **Levar conhecimento de uma ferramenta para outra:** o mesmo pacote serve para um visualizador, um índice de busca e agentes de fabricantes diferentes.
- **Separar o que foi gerado do que foi conferido:** com os campos de confiança, um painel pode mostrar só definições revisadas por humanos, e um agente pode avisar quando usou algo que ninguém conferiu.
- **Aposentar definições sem apagar:** um indicador descontinuado continua no pacote para reproduzir análises antigas, mas aponta com `superseded_by` para o que o substituiu.

## 6. Como ele pode te ajudar

**Se você pesquisa:** o dicionário de dados de um estudo é o exemplo perfeito. Cada variável vira um conceito com definição, unidade, origem e quem aprovou. Quando um agente ajudar a montar análises, ele lê a definição oficial em vez de adivinhar pelo nome da coluna, e cada mudança fica registrada. Isso conversa diretamente com reprodutibilidade e com a documentação que comitês e financiadores pedem.

**Se você ensina:** um pacote OKF pode reunir conceitos de uma disciplina, com links entre eles e fontes citadas. O mesmo material serve para estudantes lerem no GitHub e para um assistente de IA responder dúvidas sem sair do que foi ensinado.

**Se você trabalha em saúde:** protocolos, fluxos e definições de indicadores ganham dono, data de validade e marca de revisão humana. O campo `stale_after` lembra quando uma definição precisa ser revista. A regra da versão 0.3 garante que um ajuste feito por agente não herde a aprovação de quem revisou a versão anterior.

**Se você constrói agentes:** em vez de inventar um formato de memória ou de base de conhecimento, você usa um que outros também leem. O projeto publicou duas habilidades no formato aberto de Agent Skills: `okf-generate`, que escreve e valida pacotes citando a fonte de cada afirmação, e `okf-consume`, que responde perguntas a partir de um pacote informando o nível de confiança e a validade de cada conceito usado.

Um cuidado importante: o OKF descreve conhecimento, não guarda dados de pacientes. Um pacote fica em arquivos de texto, muitas vezes num repositório Git. Nada de dados pessoais ou sensíveis ali, e vale tratar o pacote com as mesmas regras de acesso de qualquer documento interno.

## 7. O que o OKF não é, e os limites de hoje

- **Não substitui a busca por similaridade (RAG) nem bancos vetoriais.** A própria especificação deixa armazenamento, servidor e consulta fora do escopo. Pacotes grandes ainda precisam de uma camada de busca.
- **Níveis de confiança são indicativos, não controle de acesso.** O formato diz quem revisou, mas quem lê é que decide o que fazer com isso. Bloquear o uso de algo não revisado é tarefa de quem constrói o sistema.
- **Não há lista oficial de tipos.** Uma equipe pode chamar de "Tabela" o que outra chama de "BigQuery Table". Os links também não dizem que tipo de relação existe entre dois conceitos; relações tipadas ficaram para depois.
- **Ainda é versão 0.x.** Até a 1.0, versões menores podem quebrar compatibilidade, como a 0.3 fez com caminhos e níveis de confiança, sempre documentando alternativas.
- **A adoção é inicial.** Os anúncios do Google não citam adotantes externos. Já há projetos que geram pacotes OKF, como o OpenWiki, do LangChain, que produz pacotes na versão 0.2 e discute a mudança para a 0.3. Do lado do Google, o Knowledge Catalog consegue importar pacotes OKF e servi-los a agentes.

## 8. Como começar em uma tarde

1. Escolha um assunto pequeno que você explica sempre: o dicionário de dados de um projeto, os indicadores de um serviço, os conceitos de uma aula.
2. Crie uma pasta com um `index.md` na raiz, com `okf_version: "0.3"` e uma frase dizendo para que serve o pacote.
3. Escreva um arquivo por conceito, começando só com `type`, `title` e `description`. Ligue os conceitos com links comuns.
4. Marque o que você mesmo revisou com `verified` e o seu identificador `human:`. Deixe sem marca o que foi gerado por IA e ainda não foi conferido.
5. Coloque a pasta num repositório Git e teste com um agente: peça para ele responder perguntas a partir do pacote e dizer qual conceito usou.

## 9. Fontes

- Google Cloud Blog, "Introducing the Open Knowledge Format", Sam McVeety e Amir Hormati, 12/06/2026: [cloud.google.com](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing)
- Google Cloud Blog, "OKF v0.2 adds trust signals", 24/07/2026: [cloud.google.com](https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals)
- Google Cloud Blog, "Introducing OKF v0.3", 18/11/2026: [cloud.google.com](https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3)
- Repositório atual da especificação: [github.com/open-knowledge-format](https://github.com/open-knowledge-format/open-knowledge-format)
- Repositório original, hoje descontinuado: [github.com/GoogleCloudPlatform](https://github.com/GoogleCloudPlatform/open-knowledge-format)
- LangChain OpenWiki, discussão sobre adotar a versão 0.3, 29/11/2026: [github.com/langchain-ai](https://github.com/langchain-ai/openwiki/issues/1205)
- IT Brief, "Google updates Open Knowledge Format with v0.3 rules", 23/11/2026: [itbrief.news](https://itbrief.news/story/google-updates-open-knowledge-format-with-v0-3-rules)
