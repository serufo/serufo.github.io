# Prompts que acertam e gastam menos: guias oficiais de Anthropic, OpenAI e Google

25 de dez. de 2026 · @Serufo

## Resumo

Anthropic, OpenAI e Google concordam em cinco regras que acertam mais e gastam menos:

1. **Contexto completo e claro:** papel, tarefa, motivo e formato da resposta, como se fosse para um colega novo.
2. **Exemplos:** de 3 a 5, variados e no mesmo formato.
3. **Prender ao material:** documentos dentro de tags, trechos citados antes da análise e permissão para dizer “não sei”.
4. **Fixo primeiro, variável no fim:** assim o cache cobra de 2,5% a 10% do preço pela parte repetida.
5. **Lote e modelo menor:** o que pode esperar sai pela metade do preço, e tarefas simples vão para o modelo mais barato que der conta.

No vídeo, a regra que mais economiza créditos no Flow é testar em 360p e ampliar só o clipe escolhido.

## Fluxo: criar e testar um prompt

*Diagram: Teste barato, confira, mude uma coisa por vez e só então escale (como criar e testar um prompt · 6 etapas, 1 decisão)*

Escrever · papel e formato\
Testar barato · modelo menor, 360p\
Acertou?\
Fixar o modelo · fixo no início\
Escalar · cache e lote\
Ajustar · exemplo ou contexto\
confira trechos e fontes\
sim\
não\
uma mudança por vez

Comece barato (modelo menor no texto, 360p no vídeo), confira contra o material e mude uma coisa por vez. Só depois de acertar fixe o prompt-modelo e escale com cache e lote.

## Estrutura de um bom prompt

Os três guias montam o prompt com as mesmas peças: quem o modelo é, o que fazer, exemplos, o material de apoio e o formato da resposta. Muda só a ordem recomendada.

| Peça | Anthropic (Claude) | OpenAI | Google (Gemini) |
| --- | --- | --- | --- |
| Papel | Uma frase de papel no prompt de sistema já muda tom e foco | Identidade no início da mensagem de desenvolvedor | Instrução de sistema com papel e regras |
| Instruções | Claras e diretas; passos numerados quando a ordem importa | Precisas para modelos GPT; metas de alto nível para modelos de raciocínio | Claras e específicas, com limites (por exemplo, tamanho do resumo) |
| Motivo | Explicar o porquê de cada regra; o modelo generaliza a partir dele | Não destaca | Não destaca |
| Exemplos | 3 a 5 exemplos variados, dentro de `<example>` | Alguns pares entrada e saída variados | “Sempre” incluir exemplos, todos no mesmo formato, poucos para não viciar |
| Separadores | Tags XML (`<instrucoes>`, `<documento>`) | Markdown para seções, XML para material de apoio | Tags XML ou títulos Markdown, sempre os mesmos |
| Documentos longos | No topo, com a pergunta no fim (até 30% melhor em testes) | Perto do fim do prompt | Contexto primeiro, instrução no fim |
| Formato da saída | Dizer o que fazer, não o que evitar; o estilo do prompt puxa o da resposta | Descrever a saída exata | Dizer o formato (tabela, lista, parágrafo) ou dar o começo da resposta |

**O teste da Anthropic:** mostre o prompt a um colega que não conhece a tarefa. Se ele ficar confuso, o modelo também vai ficar.

**Sobre a ordem:** a OpenAI prefere material de apoio perto do fim, enquanto Anthropic e Google pedem documentos longos antes da pergunta. Para cache (próxima seção), o que vale nos três é deixar o que não muda no começo e o que muda por último.

## Acertar mais: o que os guias pedem

A maior parte dos erros vem de falta de contexto ou de liberdade demais para inventar. Estas técnicas aparecem nos guias oficiais:

1. **Deixe o modelo dizer “não sei”.** A Anthropic diz que dar essa permissão explícita reduz muito as informações falsas. Exemplo: “Se o documento não trouxer a informação, responda: Não há informação suficiente.”
2. **Peça trechos literais antes da análise.** Em documentos longos, o modelo primeiro copia as frases relevantes e só depois analisa com base nelas.
3. **Exija fonte para cada afirmação.** Depois do rascunho, o modelo procura um trecho que sustente cada frase e apaga o que não tiver apoio.
4. **Limite ao material fornecido.** “Use apenas os documentos abaixo, não o seu conhecimento geral.”
5. **Para fatos recentes, use ferramentas.** O Google recomenda ligar a busca (grounding) para fatos novos ou raros e a execução de código para contas e contagens.
6. **Diga o que fazer, não o que evitar.** Em vez de “não use listas”, escreva “responda em parágrafos corridos”.
7. **Peça uma autoverificação.** “Antes de terminar, confira a resposta contra estes critérios.” A Anthropic avisa que nos modelos mais novos isso pode ser desnecessário e gastar tokens.
8. **Rode duas ou três vezes e compare.** Respostas que mudam entre as rodadas indicam invenção (técnica “best-of-N” da Anthropic).
9. **Quebre tarefas grandes.** Um prompt por etapa, com a saída de uma alimentando a próxima (Google e Anthropic).
10. **Teste antes de confiar.** A OpenAI recomenda fixar a versão do modelo e manter um conjunto de casos de teste para notar quando uma mudança piora o resultado.

Nenhuma dessas técnicas zera o erro. A Anthropic pede para sempre validar informações críticas, principalmente em decisões de alto risco.

## Gastar menos

Nas APIs, as três maiores economias são as mesmas nos três fornecedores: cache do início fixo do prompt, processamento em lote pela metade do preço e modelo menor quando ele dá conta. Preços lidos nas páginas oficiais em 25/12/2026; eles mudam.

| Recurso | Anthropic | OpenAI | Google Gemini |
| --- | --- | --- | --- |
| Cache do prompt | Leitura custa de 0,025x a 0,1x da entrada; gravar custa 1,25x (5 min) ou 2x (1 h). Compensa a partir da 1ª leitura (5 min) | Automático a partir de 1.024 tokens; desconto de até 95% na entrada repetida | Implícito e automático; tabela oficial fala em 90% de desconto |
| Lote (resposta depois) | 50% mais barato; a maioria termina em menos de 1 hora | 50% mais barato, prazo de até 24 horas | 50% mais barato, alvo de 24 horas |
| Fila lenta | Não tem | Flex, ao preço do lote, sendo descontinuado | Flex, 50% mais barato, de 1 a 15 minutos |
| Modelo menor | Começar no Opus e testar Sonnet ou Haiku, comparando o custo por tarefa concluída | Usar modelos que mantenham a precisão com menor custo | Flash e Flash-Lite para tarefas simples |
| Contar tokens | Endpoint de contagem antes de enviar | Medir o uso por requisição | 1 token é cerca de 4 caracteres |

Na prática, cinco hábitos cortam custo em qualquer um deles:

- **Fixo primeiro, variável por último.** Instruções, exemplos e documentos de referência no começo; o caso do dia no fim. É o que faz o cache funcionar (OpenAI e Anthropic).
- **Peça saída curta.** A saída custa de 4 a 5 vezes a entrada nos modelos da Anthropic. Diga o tamanho: “até 5 linhas”, “somente a tabela”.
- **Junte o que pode esperar.** Triagem de artigos, classificação de chamados e relatórios noturnos vão para o lote.
- **Menos chamadas.** A OpenAI recomenda limitar o número de requisições por tarefa.
- **Não peça o raciocínio por escrito quando não precisa.** O Google diz que os modelos novos raciocinam internamente; escrever os passos na resposta só aumenta a saída.

Nos aplicativos por assinatura (Claude, ChatGPT, Gemini), não há cache nem lote para ligar. O que rende mais o limite é o mesmo hábito: prompt completo na primeira vez, resposta curta e modelo rápido para tarefas simples.

## Saúde: cuidados e prompts prontos

Na saúde, o prompt precisa prender o modelo ao documento e deixar a decisão com o profissional. Os cuidados abaixo vêm dos guias; os dois últimos são acréscimos meus para o contexto brasileiro.

- **Só o que está no documento, com citação** (Anthropic): análise baseada em trechos literais, e “não sei” quando faltar dado.
- **Doses de medicamento** (Anthropic): o guia oficial traz um bloco pronto para aplicações que podem receber perguntas de dose. Com busca, o modelo confere a bula antes de responder; sem busca, encaminha para a bula, o farmacêutico ou o médico, sem dar número de memória.
- **Lote e retenção** (Anthropic): o processamento em lote guarda os resultados por 29 dias e não entra no regime de retenção zero. Leve isso em conta antes de mandar dados de pacientes em lote.
- **Validação humana** (Anthropic): as técnicas reduzem, mas não eliminam, erros; decisões clínicas exigem conferência.
- **LGPD (acréscimo meu):** retire nome, CPF, endereço, datas exatas e número de prontuário antes de colar o texto, e use só contas com contrato que cubra dados de saúde.
- **Papel claro (acréscimo meu):** o modelo apoia; quem decide é o profissional. Escreva isso no prompt.

**1. Resumo clínico a partir de uma evolução (texto já anonimizado)**

```text
Você apoia médicos de clínica geral resumindo evoluções para passagem de plantão. O resumo será lido em 30 segundos, por isso precisa ser curto e fiel.

<evolucao>
{{TEXTO_ANONIMIZADO}}
</evolucao>

1. Copie entre <trechos> as frases da evolução que tratam de diagnóstico, medicações, exames alterados e pendências.
2. Usando só esses trechos, escreva o resumo em até 6 linhas: problema principal, conduta atual, pendências.
3. Se algo importante não estiver no texto, escreva "Não informado" no item.
Não sugira diagnóstico nem conduta nova.
```

**2. Triagem de artigos para revisão (ótimo para lote)**

```text
Você é revisor de uma revisão sistemática sobre IA para triagem em atenção primária.

<criterios>
Inclusão: estudo com pacientes reais; avalia modelo de IA; atenção primária; desfecho clínico ou de acurácia.
Exclusão: editorial, protocolo sem resultados, só simulação.
</criterios>

<exemplos>
<exemplo>Título e resumo: ... -> {"decisao": "incluir", "criterio": "todos atendidos", "trecho": "..."}</exemplo>
<exemplo>Título e resumo: ... -> {"decisao": "excluir", "criterio": "só simulação", "trecho": "..."}</exemplo>
<exemplo>Título e resumo: ... -> {"decisao": "duvida", "criterio": "cenário não informado", "trecho": "..."}</exemplo>
</exemplos>

<artigo>
{{TITULO_E_RESUMO}}
</artigo>

Responda só com o JSON, no mesmo formato dos exemplos. Use "duvida" quando o resumo não permitir decidir.
```

**3. Extração de dados de prontuário para planilha**

```text
Extraia os campos abaixo do texto. Use apenas o que está escrito; não deduza.

<texto>
{{TEXTO_ANONIMIZADO}}
</texto>

Responda só em JSON com estas chaves: idade_anos, sexo, diagnosticos (lista), medicamentos (lista com dose), alergias (lista), exames_alterados (lista).
Campo sem informação: null. Não invente valores.
```

**4. Explicação em linguagem simples para o paciente**

```text
Você ajuda uma equipe de saúde a explicar orientações para pacientes com baixa escolaridade. O texto será lido em voz alta, então use frases curtas e palavras do dia a dia.

<orientacao_do_medico>
{{ORIENTACAO}}
</orientacao_do_medico>

Reescreva em até 8 frases, sem mudar nenhuma dose, horário ou alerta. Termine com: "Em caso de dúvida, fale com a sua equipe de saúde."
```

## Empresas: prompts prontos

Nas empresas, o ganho maior vem de um prompt-modelo fixo, reaproveitado todo dia com só a parte variável trocada. Isso aproveita o cache e deixa o resultado previsível.

**1. E-mail de resposta a cliente**

```text
Você escreve e-mails da equipe comercial da {{EMPRESA}}. Tom cordial e direto, sem promessas que não estão na política abaixo, porque o e-mail vale como compromisso da empresa.

<politica>
{{POLITICA_DE_PRAZOS_E_TROCAS}}
</politica>

<email_do_cliente>
{{EMAIL}}
</email_do_cliente>

Escreva a resposta em até 5 frases. Se o pedido não estiver coberto pela política, diga que vai consultar a equipe e não prometa nada.
```

**2. Relatório executivo a partir de vários documentos**

```text
<documentos>
<documento indice="1"><fonte>{{NOME_1}}</fonte><conteudo>{{TEXTO_1}}</conteudo></documento>
<documento indice="2"><fonte>{{NOME_2}}</fonte><conteudo>{{TEXTO_2}}</conteudo></documento>
</documentos>

Você prepara relatórios para a diretoria, que lê em 2 minutos.
1. Copie os trechos com números e decisões, citando o documento.
2. Com base só nesses trechos, escreva: 3 pontos principais, 2 riscos e 1 decisão pendente.
Cada afirmação termina com [documento N]. Se não achar apoio, apague a afirmação.
```

**3. Análise de planilha**

```text
Você é analista financeiro. Abaixo está a planilha de vendas do trimestre em CSV.

<planilha>
{{CSV}}
</planilha>

Faça as contas com execução de código, não de cabeça. Responda com uma tabela: produto, receita, variação sobre o trimestre anterior. Depois, em até 3 frases, o que mais explica a variação.
```

**4. Triagem de atendimento (bom para lote)**

```text
Classifique a mensagem do cliente em uma categoria: cobranca, entrega, defeito, cancelamento, elogio, outro.

<exemplos>
<exemplo>"Meu boleto veio com valor errado" -> {"categoria": "cobranca", "urgente": false}</exemplo>
<exemplo>"O produto chegou quebrado e preciso hoje" -> {"categoria": "defeito", "urgente": true}</exemplo>
<exemplo>"Quero cancelar o plano" -> {"categoria": "cancelamento", "urgente": false}</exemplo>
</exemplos>

<mensagem>{{MENSAGEM}}</mensagem>

Responda só com o JSON.
```

Nos modelos 1 e 4, a parte fixa (papel, regras, exemplos) fica no início e a mensagem do dia no fim, como pedem OpenAI e Anthropic para o cache funcionar. A planilha usa execução de código porque o Google recomenda essa ferramenta para contas.

## Vídeo: Veo, Flow e Kling

A economia maior no Flow é testar em 360p e só ampliar o clipe escolhido: em 360p o Omni Flash 1.2 gasta 1 crédito por segundo, e ampliar para 720p ou 1080p é grátis até 10 segundos para assinantes. Créditos lidos na ajuda oficial do Flow em 25/12/2026.

| Opção no Flow | Custo | Clipes de 8 s com os 1.000 créditos do Pro |
| --- | --- | --- |
| Omni Flash 1.2 em 360p | 1 crédito por segundo | cerca de 125 |
| Omni Flash 1.2 em 720p | 3 créditos por segundo | cerca de 41 |
| Veo 3.1 Lite em 720p | 10 créditos por clipe | cerca de 100 |
| Ampliar para 720p ou 1080p | grátis até 10 s | sem limite de créditos |
| Estender um clipe | 1 (360p) ou 3 (720p) créditos por segundo a mais | depende da duração |
| Editar parte do vídeo | mesmo custo por segundo de gerar | depende da duração |

Os créditos do mês não passam para o mês seguinte, e os 50 diários também não acumulam.

**Estrutura do prompt de vídeo**

- **Google (blog oficial do Veo 3.1):** câmera + sujeito + ação + contexto + estilo e ambiente. Áudio em linhas próprias: `SFX:` para efeitos e `Ambient noise:` para o som de fundo.
- **Kling (guia oficial):** sujeito com descrição + movimento + cena, depois câmera, luz e atmosfera. Palavras simples, uma ação que caiba em 5 a 10 segundos.
- **Um evento por clipe** (Google): várias ações num vídeo curto saem embaralhadas. Para mais de uma cena, use marcação de tempo (`[00:00-00:04]`) ou clipes separados.
- **Fala:** o guia mais recente do Google sugere escrever a fala com dois-pontos, sem aspas (`O robô diz: Aprenda IA de graça.`), para o modelo não escrever a frase na tela. O blog do Veo 3.1 usa aspas; teste as duas.
- **Prompt negativo:** descreva o que quer ver no lugar do que não quer (“um estúdio vazio, só com o robô” em vez de “sem pessoas”).
- **Personagem igual em todos os vídeos:** use ingredientes (imagens de referência) em fundo liso; no Flow, seu avatar entra com `@me`. O texto do prompt deve completar a imagem, nunca contradizê-la.
- **Texto na tela:** o modelo ainda erra letras. Endereço de site e logotipo saem mais certos se colocados na edição.
- **Reaproveite:** salve um quadro bom (“Save frame”) e use como quadro inicial ou ingrediente do próximo clipe. A edição não apaga o original.

**Modelo pronto: robô de divulgação do site (9:16)**

Envie a imagem do robô como ingrediente e cole:

```text
Vídeo vertical 9:16, 8 segundos.
Câmera: plano médio, aproximação lenta (dolly in) até o rosto do robô.
Sujeito: o robô da imagem de referência, sem mudar cores nem formato.
Ação: o robô olha para a câmera e abre a mão; um único painel holográfico azul aparece sobre a palma.
Contexto: estúdio escuro e vazio, luz azul suave atrás do robô.
Estilo: comercial de tecnologia limpo, cores frias, foco nítido no robô.
Fala (português do Brasil, voz calma, sincronizada com a boca de LED): O robô diz: Aprenda IA para saúde e trabalho, de graça, todo dia.
SFX: zumbido suave quando o painel acende.
Ambient noise: música eletrônica leve, baixa, sob a fala.
O painel fica sem texto; o endereço entra na edição.
```

Rode primeiro em 360p, duas ou três vezes, e só amplie o melhor. Se a voz sair em outro idioma, repita “português do Brasil” logo antes da fala.

## Fontes

Todas oficiais, lidas em 25/12/2026. Preços e créditos mudam: confira antes de orçar.

- Anthropic: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- OpenAI: [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering), [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching.md), [Batch API](https://developers.openai.com/api/docs/guides/batch), [Flex processing](https://developers.openai.com/api/docs/guides/flex-processing), [Cost optimization](https://developers.openai.com/api/docs/guides/cost-optimization)
- Google: [Prompt design strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies), [Gemini API optimization](https://ai.google.dev/gemini-api/docs/optimization), [Ultimate prompting guide for Veo 3.1](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) (15/10/2025), [Best practices for Veo on Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)
- Google Flow (ajuda): [créditos](https://support.google.com/flow/answer/16526234?hl=en), [criar vídeos](https://support.google.com/flow/answer/16353334?hl=en), [editar e montar cenas](https://support.google.com/flow/answer/16935718?hl=en), [avatar](https://support.google.com/flow/answer/17102997?hl=en)
- Kling: [Text to video prompt guide](https://kling.ai/quickstart/text-to-video-prompt-guide)
