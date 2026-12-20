## Como usar este guia

Um agente de IA é um modelo de linguagem que, num laço, escolhe ferramentas, age e observa o resultado até terminar uma tarefa. Este guia parte dessa definição e chega aos padrões que equipes usam em produção. Não é preciso ter construído um agente antes: basta já ter conversado com um assistente como Claude, ChatGPT ou Gemini.

O guia acompanha a série *Além do prompt*, cuja ideia é sair do “dar comandos” para “construir o sistema em volta do modelo”. Cada parte responde a uma pergunta.

| Parte | Pergunta que responde |
| --- | --- |
| 1. O que é um agente | Qual a diferença entre um chatbot, um fluxo de trabalho e um agente? |
| 2. Anatomia | Quais peças todo agente tem? |
| 3. Primeiro agente | Como fica o código mínimo, linha a linha? |
| 4. Padrões de fluxo | Quais receitas resolvem a maioria dos casos sem autonomia total? |
| 5. Contexto | Como evitar que o agente “esqueça” ou se confunda em tarefas longas? |
| 6. Multiagente | Quando dividir o trabalho entre vários agentes compensa? |
| 7. Produção | Como avaliar, proteger, observar e pagar a conta? |
| 8. Casos reais | O que empresas já colocaram para rodar, e o que aprenderam? |
| 9. Frameworks | Qual ferramenta usar em dezembro de 2026? |
| 10. Roteiro | Por onde começar a praticar? |

Quem tem pressa pode ler as partes 1, 4 e 9. Quem vai construir deve ler tudo, na ordem.

## Parte 1. O que é um agente, afinal?

Um agente é um modelo de linguagem que usa ferramentas em um laço até atingir um objetivo. Essa é a definição curta que se firmou na comunidade em 2025, registrada por [Simon Willison](https://simonwillison.net/2025/Sep/18/agents/). O ponto decisivo é quem escolhe o próximo passo: num agente, é o modelo, não o programador.

A Anthropic separa dois tipos de sistema, numa distinção que virou referência no texto [Building effective agents](https://anthropic.com/engineering/building-effective-agents) (dez. 2024):

- **Fluxo de trabalho (workflow):** o modelo e as ferramentas seguem caminhos definidos antes, no código.
- **Agente:** o modelo dirige o próprio processo e decide quais ferramentas usar, e em que ordem.

### Três degraus de autonomia

| Degrau | Quem decide o próximo passo | Exemplo em saúde |
| --- | --- | --- |
| Chamada única | Ninguém: uma pergunta, uma resposta | Resumir um sumário de alta colado no chat |
| Fluxo de trabalho | O programador, em código fixo | Extrair campos de um laudo, validar, gravar numa planilha |
| Agente | O modelo, a cada passo | “Levante a literatura sobre IA na triagem de sepse”: o modelo decide o que buscar, lê, busca de novo e escreve o relatório |

### Os quatro ingredientes

1. **Modelo:** o componente que lê o contexto e decide o que fazer.
2. **Ferramentas:** funções que o modelo pode pedir para executar, como buscar na web, ler um arquivo ou rodar código.
3. **Laço:** o código simples que executa o pedido do modelo, devolve o resultado e pergunta “e agora?”.
4. **Ambiente:** o lugar onde as ações acontecem e de onde vem o retorno, como uma pasta de arquivos, um navegador ou um banco de dados.

O modelo sozinho só produz texto. É o laço que transforma esse texto em ação: quando o modelo escreve “quero chamar a ferramenta buscar\_artigos com o termo X”, o programa executa a busca de verdade e devolve o resultado.

### Quando não usar um agente

Comece pelo mais simples. Agentes custam mais, demoram mais e podem acumular erros ao longo dos passos. A recomendação da Anthropic é usar uma única chamada bem feita sempre que der, um fluxo de trabalho quando os passos são previsíveis, e um agente só quando o número e a ordem dos passos não podem ser definidos antes.

Uma boa pergunta de partida: *eu conseguiria desenhar um fluxograma fixo para essa tarefa?* Se sim, provavelmente um fluxo de trabalho basta.

## Parte 2. Anatomia de um agente

Todo agente, do protótipo ao sistema em produção, tem as mesmas sete peças. O que muda entre um e outro é o cuidado com cada uma delas.

### O harness é o produto

Tudo o que envolve o modelo (o laço, as ferramentas, o contexto, as barreiras e a verificação) é chamado em inglês de *harness*, literalmente “arreio”. Num artigo da Towards AI, Shrashti Singhal resume a ideia numa imagem: o modelo é o motor, mas o harness é o carro ([The harness is the product](https://pub.towardsai.net/the-harness-is-the-product-an-end-to-end-guide-to-harnessing-in-agentic-ai-fcc0a9931526), ago. 2026). Com o mesmo modelo, uma equipe entrega um agente que corrige falhas num código de 100 mil arquivos; outra, um chatbot que esquece o que ouviu três mensagens antes. A diferença está no harness.

*Diagram: O harness envolve o modelo antes e depois de cada decisão (anatomia do harness · modelo no centro, peças antes e depois de cada decisão)*

O desenho reúne as peças descritas abaixo e acrescenta duas que a Parte 7 detalha: a verificação, que confere o trabalho com testes e avaliadores, e a observabilidade, que registra tudo o que o agente fez.

### 1. Instruções

O prompt de sistema diz ao modelo qual é o papel dele, qual o objetivo, que regras seguir e quando parar. Ele é lido em toda chamada, por isso precisa ser claro e enxuto.

### 2. Ferramentas

Cada ferramenta tem três partes: um nome, uma descrição em linguagem natural e um esquema dos parâmetros (em geral no formato JSON Schema). O modelo nunca executa a ferramenta: ele pede, e o seu programa executa. Por isso a descrição é o manual que o modelo lê.

A Anthropic chama esse cuidado de projetar a *interface agente-computador*. Num agente de programação, a equipe viu o modelo errar caminhos relativos de arquivo; exigir caminhos absolutos eliminou o erro ([fonte](https://anthropic.com/engineering/building-effective-agents)).

```json
{
  "name": "buscar_artigos",
  "description": "Busca artigos no PubMed. Use termos em inglês. Retorna até 10 resultados com título, ano e PMID.",
  "input_schema": {
    "type": "object",
    "properties": {
      "termo": {"type": "string"},
      "ano_minimo": {"type": "integer"}
    },
    "required": ["termo"]
  }
}
```

Três padrões abertos organizam hoje o mundo das ferramentas:

- **MCP (Model Context Protocol):** protocolo para ligar ferramentas e dados a qualquer agente. Desde dezembro de 2025 é mantido pela Agentic AI Foundation, ligada à Linux Foundation, e somava mais de 97 milhões de downloads mensais de SDKs e 10 mil servidores ativos ([fonte](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/)). A revisão de julho de 2026 tornou o protocolo sem estado e acrescentou autorização corporativa e tarefas longas ([VentureBeat](https://venturebeat.com/infrastructure/mcp-just-got-its-biggest-update-ever-heres-what-changes-for-ai-agents)).
- **Agent Skills:** uma pasta com um arquivo SKILL.md que ensina ao agente uma tarefa, com scripts e referências. Foi doado à mesma fundação em 22 de outubro de 2026 e já está integrado a mais de 70 plataformas ([fonte](https://claude.com/changelog/agent-skills-agentic-ai-foundation)).
- **AGENTS.md:** um arquivo de instruções na raiz de um repositório, lido por agentes de código. Também é projeto fundador da fundação.

### 3. O laço de raciocínio e ação

O ciclo pensar, agir, observar foi formalizado no artigo [ReAct](https://arxiv.org/abs/2210.03629) (Yao e colegas, 2022). Hoje os grandes modelos já vêm treinados para chamar ferramentas, e o ciclo virou o motor de quase todo agente.

### 4. Contexto, a memória de curto prazo

Contexto é tudo o que o modelo vê numa chamada: instruções, histórico, resultados de ferramentas. Ele tem tamanho limitado e, quanto mais cheio, pior o modelo recupera detalhes. A Parte 5 trata disso.

### 5. Memória de longo prazo

O que precisa sobreviver entre sessões fica fora do contexto: arquivos de notas, listas de tarefas, um banco de dados ou um índice de busca. O agente lê e escreve nessa memória com ferramentas.

### 6. Critério de parada

O laço termina quando o modelo responde sem pedir ferramenta, quando atinge um limite de passos ou de custo, ou quando precisa de uma decisão humana. Sem limite explícito, um agente confuso pode girar sem fim e gastar muito.

### 7. Barreiras de proteção

Permissões por ferramenta, confirmação humana antes de ações irreversíveis e execução em ambiente isolado (sandbox). A Parte 7 aprofunda.

## Parte 3. O primeiro agente, passo a passo

Um agente funcional cabe em cerca de 40 linhas de Python, sem nenhum framework. Escrever essa versão mínima uma vez é a melhor forma de entender o que os frameworks escondem, e a própria Anthropic recomenda começar chamando a API diretamente ([fonte](https://anthropic.com/engineering/building-effective-agents)).

O exemplo usa a biblioteca oficial da Anthropic, mas a estrutura é a mesma em qualquer provedor que aceite chamada de ferramentas. Troque o nome do modelo pelo indicado na documentação atual do provedor.

```python
import anthropic, json

cliente = anthropic.Anthropic()          # lê a chave da variável ANTHROPIC_API_KEY
MODELO = "nome-do-modelo"                # consulte a documentação do provedor

# 1. As ferramentas: o que o modelo pode pedir
FERRAMENTAS = [{
    "name": "calcular_imc",
    "description": "Calcula o índice de massa corporal. Peso em kg, altura em metros.",
    "input_schema": {
        "type": "object",
        "properties": {"peso": {"type": "number"}, "altura": {"type": "number"}},
        "required": ["peso", "altura"],
    },
}]

# 2. O código que executa de verdade cada ferramenta
def executar(nome, args):
    if nome == "calcular_imc":
        return round(args["peso"] / args["altura"] ** 2, 1)
    return f"Ferramenta desconhecida: {nome}"

# 3. O laço
def agente(pedido, max_passos=10):
    mensagens = [{"role": "user", "content": pedido}]
    for passo in range(max_passos):                      # critério de parada por limite
        resposta = cliente.messages.create(
            model=MODELO, max_tokens=1024,
            system="Você é um assistente didático. Use ferramentas para cálculos.",
            tools=FERRAMENTAS, messages=mensagens,
        )
        mensagens.append({"role": "assistant", "content": resposta.content})

        if resposta.stop_reason != "tool_use":           # o modelo terminou
            return "".join(b.text for b in resposta.content if b.type == "text")

        resultados = []                                   # o modelo pediu ferramentas
        for bloco in resposta.content:
            if bloco.type == "tool_use":
                saida = executar(bloco.name, bloco.input)
                resultados.append({"type": "tool_result",
                                   "tool_use_id": bloco.id,
                                   "content": json.dumps(saida)})
        mensagens.append({"role": "user", "content": resultados})
    return "Parei: limite de passos atingido."

print(agente("Tenho 1,70 m e 72 kg. Qual meu IMC e em que faixa da OMS ele fica?"))
```

### O que acontece quando o código roda

1. O pedido vai ao modelo junto com a descrição da ferramenta `calcular_imc`.
2. O modelo percebe que precisa calcular e responde com um pedido de ferramenta, e não com texto: `calcular_imc(peso=72, altura=1.70)`.
3. O programa executa a função, obtém 24,9 e devolve o resultado ao modelo, identificado pelo mesmo `tool_use_id`.
4. O modelo lê o número, decide que já sabe responder e escreve o texto final. O laço termina.

### Três lições escondidas nesse exemplo

- **O histórico cresce a cada volta.** A lista `mensagens` guarda tudo, inclusive resultados de ferramentas. Em tarefas longas, é ela que estoura o contexto (Parte 5).
- **O limite de passos é obrigatório.** Sem `max_passos`, um modelo confuso pode pedir ferramentas para sempre.
- **Erros viram informação.** Se a ferramenta falhar, devolva a mensagem de erro como resultado. O modelo costuma corrigir o pedido na volta seguinte.

Todo framework da Parte 9 é, no fundo, esse laço com mais conforto: ferramentas prontas, memória, rastreamento, retomada após falha e controle de permissões.

## Parte 4. Cinco padrões que resolvem a maioria dos casos

A maior parte dos sistemas úteis não precisa de autonomia total: combinações de cinco padrões de fluxo de trabalho resolvem muita coisa com mais previsibilidade. Os nomes vêm do texto [Building effective agents](https://anthropic.com/engineering/building-effective-agents), da Anthropic, e hoje aparecem na documentação de quase todos os frameworks.

A base de todos é o **modelo aumentado**: um modelo com acesso a busca, ferramentas e memória. Os padrões dizem como encadear várias chamadas a ele.

| Padrão | Como funciona | Use quando | Exemplo em saúde e pesquisa |
| --- | --- | --- | --- |
| Encadeamento (prompt chaining) | Passos fixos em sequência; o código confere a saída entre um e outro | A tarefa se divide em etapas conhecidas | Extrair dados de um laudo, validar campos obrigatórios, gerar o resumo |
| Roteamento (routing) | Um classificador manda cada entrada para um tratamento especializado | Há categorias distintas e fáceis de reconhecer | Separar mensagens de pacientes entre agendamento, dúvida clínica e cobrança |
| Paralelização (parallelization) | Várias chamadas ao mesmo tempo: partes diferentes (divisão) ou a mesma tarefa várias vezes (votação) | Quer velocidade ou mais confiança pela concordância | Três avaliações independentes do risco de viés de um artigo, com voto da maioria |
| Orquestrador e trabalhadores (orchestrator-workers) | Um modelo central quebra a tarefa na hora, distribui e junta os resultados | As subtarefas só aparecem durante o trabalho | Revisão de escopo: o orquestrador decide quais bases e quais termos cada trabalhador pesquisa |
| Avaliador e otimizador (evaluator-optimizer) | Um modelo produz, outro critica, e o ciclo se repete | Os critérios de qualidade são claros e a crítica melhora o resultado | Rascunho de termo de consentimento revisado contra uma lista de legibilidade |

### Como escolher

1. Tente uma única chamada bem instruída.
2. Se não bastar, use o padrão mais simples que resolve: encadeamento ou roteamento.
3. Passe para orquestrador e trabalhadores, ou para um agente autônomo, só quando os passos não puderem ser previstos.
4. Meça cada mudança. Complexidade só se justifica se melhora o resultado de forma mensurável.

Na prática, os sistemas maduros misturam as duas coisas. A Stripe, por exemplo, roda seus agentes de código dentro de um fluxo fixo que alterna passos determinísticos (rodar o linter, enviar ao git) com passos do agente (implementar, corrigir falhas de teste), como mostra a Parte 8.

## Parte 5. Engenharia de contexto e compactação

Em tarefas longas, o limite de um agente deixa de ser a inteligência do modelo e passa a ser o que está no contexto dele. *Engenharia de contexto* é escolher, a cada chamada, o menor conjunto de informações que ainda permite acertar ([Anthropic, set. 2025](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

### Por que contexto cheio atrapalha

Modelos não usam o contexto de forma uniforme. Um estudo da Chroma com 18 modelos mostrou que o desempenho cai à medida que a entrada cresce, mesmo em tarefas simples, e que informações parecidas mas erradas (distratores) pioram a queda ([Chroma, jul. 2025](https://www.trychroma.com/research/context-rot)). Num dos testes, os modelos foram bem melhores com um texto focado de cerca de 300 tokens do que com o histórico completo de cerca de 113 mil tokens.

O fenômeno ganhou o nome de *context rot*, algo como “apodrecimento do contexto”. A metáfora útil é a de um orçamento de atenção: cada token a mais gasta um pouco dele.

### Cinco técnicas, da mais leve à mais pesada

| Técnica | O que faz | Cuidado |
| --- | --- | --- |
| Limpar resultados antigos de ferramentas | Troca saídas brutas já usadas por um aviso curto | Pode apagar algo que será preciso reler |
| Recuperação sob demanda | Guarda só referências (caminho do arquivo, consulta) e carrega o conteúdo na hora | Mais chamadas, mais lentidão |
| Notas fora do contexto | O agente escreve um arquivo de notas ou uma lista de tarefas e relê depois | Precisa de instrução para manter as notas em dia |
| Compactação | Resume o histórico perto do limite e recomeça a partir do resumo | Um resumo ruim perde decisões sutis |
| Subagentes | Delega uma busca a outro agente, que explora com contexto limpo e devolve um resumo de mil a 2 mil tokens | Custa mais tokens e exige boa delegação (Parte 6) |

As plataformas já oferecem parte disso pronto. A API da Anthropic, por exemplo, tem limpeza automática de resultados de ferramentas, compactação feita no servidor e uma ferramenta de memória em arquivos, ainda marcadas como beta ([documentação](https://platform.claude.com/docs/en/build-with-claude/context-editing)).

### Compactação na prática

A compactação é o equivalente a um plantão bem passado: quem chega não precisa ler o prontuário inteiro, mas precisa saber o que importa. Um resumo de compactação deve preservar:

- o objetivo original, nas palavras de quem pediu;
- as decisões tomadas e o motivo de cada uma;
- o estado atual: o que está pronto e o que falta;
- o que já foi tentado e falhou;
- arquivos, fontes ou registros que foram tocados.

```python
LIMITE = 100_000   # tokens; ajuste ao modelo

if contar_tokens(mensagens) > LIMITE:
    resumo = resumir(mensagens, instrucao=(
        "Resuma para quem vai continuar o trabalho. Preserve o objetivo, "
        "as decisões e seus motivos, o estado atual, as pendências e "
        "o que já falhou. Descarte saídas brutas de ferramentas."))
    mensagens = [mensagens[0],
                 {"role": "user", "content": "Resumo do trabalho até aqui:\n" + resumo}]
```

A Cognition, criadora do agente de programação Devin, chegou a treinar um modelo menor só para comprimir históricos, porque fazer isso bem é difícil ([fonte](https://cognition.com/blog/dont-build-multi-agents)).

### Tarefas que atravessam várias sessões

Quando o trabalho dura dias, nem a compactação basta: cada sessão nova começa sem lembrança. A Anthropic descreveu uma solução em duas peças para agentes que constroem aplicativos inteiros ([nov. 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)):

1. **Agente inicializador:** na primeira sessão, cria um script que liga o ambiente, um arquivo de progresso, uma lista de funcionalidades em JSON (todas marcadas como “não passa”) e o primeiro commit no git.
2. **Agente de trabalho:** em cada sessão seguinte, lê o progresso e o histórico do git, implementa uma funcionalidade, testa de ponta a ponta e termina com commit e atualização do progresso.

O desenho corrige falhas típicas: declarar vitória cedo demais, deixar o código quebrado para a próxima sessão e marcar como pronto o que não foi testado. A lição geral serve para qualquer área: a memória de um agente deve morar em arquivos que uma pessoa também consegue ler.

## Parte 6. Orquestração multiagente

Vários agentes valem a pena quando o trabalho pode ser dividido em partes independentes de leitura e pesquisa; para escrever ou agir, um único agente ainda é o mais seguro. Esse é o consenso que emergiu de dois anos de debate público entre as equipes que mais usam agentes.

### O debate em três momentos

- **Junho de 2025, a favor.** A Anthropic contou como construiu sua pesquisa multiagente: um agente líder planeja, cria subagentes que pesquisam em paralelo e junta os achados. Com o líder em Claude Opus 4 e subagentes em Claude Sonnet 4, o sistema superou um agente único em 90,2% numa avaliação interna de pesquisa ([fonte](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **Junho de 2025, contra.** A Cognition, criadora do Devin, publicou “Não construa multiagentes”. O argumento: toda ação carrega decisões implícitas, e agentes em paralelo tomam decisões que se contradizem. No exemplo deles, um subagente fez o cenário de um jogo no estilo errado e outro fez um pássaro que não combinava com ele ([fonte](https://cognition.com/blog/dont-build-multi-agents)).
- **Abril de 2026, a síntese.** A própria Cognition revisou a posição: alguns padrões funcionam, desde que as escritas fiquem num único fio e os agentes extras contribuam com inteligência, não com ações ([fonte](https://cognition.com/blog/multi-agents-working)).

### O que funciona e o que ainda não

| Padrão | Situação em 2026 | Por quê |
| --- | --- | --- |
| Líder com subagentes de pesquisa em paralelo | Funciona | Leitura não gera conflito; cada subagente explora com contexto limpo |
| Revisor separado do autor | Funciona | O revisor julga melhor sem o histórico de quem escreveu; o revisor do Devin acha em média 2 falhas por pull request |
| Consultar um modelo mais forte (“amigo esperto”) | Funciona com modelos fortes nas duas pontas | Um modelo fraco não sabe quando pedir ajuda |
| Gerente que divide e delega | Funciona, com ajustes | Gerentes tendem a dar ordens detalhadas demais e filhos têm dificuldade de devolver o que descobriram |
| Vários agentes escrevendo ao mesmo tempo | Ainda não | Decisões implícitas conflitantes fragmentam o resultado |
| Enxames que negociam entre si | Ainda não | A Cognition chama de “distração”, na maioria dos casos |

### O custo

Multiagente é caro. Pelas contas da Anthropic, um agente usa cerca de 4 vezes mais tokens do que um chat, e um sistema multiagente cerca de 15 vezes. Na mesma análise, a quantidade de tokens gastos explicou cerca de 80% da variação de desempenho num teste de busca ([fonte](https://www.anthropic.com/engineering/multi-agent-research-system)). Em resumo: boa parte do ganho vem de gastar mais, então só compensa em tarefas valiosas e paralelizáveis.

### Como delegar bem

As lições da Anthropic sobre orquestração se aplicam a qualquer framework:

1. **Dê a cada subagente uma tarefa completa:** objetivo, formato da resposta, fontes sugeridas e limites. Instruções vagas geram trabalho duplicado.
2. **Ajuste o esforço à dificuldade.** As primeiras versões criavam subagentes demais para perguntas simples; regras explícitas sobre quantos usar resolveram.
3. **Peça resumos curtos de volta,** não a transcrição inteira do que o subagente fez.
4. **Salve o plano do líder fora do contexto,** para ele sobreviver a uma compactação.
5. **Rode em paralelo o que for independente.** Isso cortou até 90% do tempo de pesquisa em perguntas complexas.

### Conversas entre agentes de empresas diferentes

Quando agentes de sistemas distintos precisam conversar, entra o protocolo A2A (Agent2Agent). Ele teve a primeira versão estável em abril de 2026, tinha apoio de mais de 150 organizações e entrou na Agentic AI Foundation em agosto de 2026, ao lado do MCP ([Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year); [AAIF](https://aaif.io/blog/a2a-joins-aaif)). A divisão de trabalho é simples: o MCP liga um agente a ferramentas; o A2A liga um agente a outro agente.

## Parte 7. Levando para produção

Um agente em produção precisa de quatro coisas que o protótipo não tem: avaliação contínua, segurança por desenho, registro de tudo o que fez e controle de custo. A razão é aritmética: erros se acumulam. Se cada passo acerta 99% das vezes, uma tarefa de 50 passos termina sem nenhum erro em só cerca de 60% dos casos (0,99 elevado a 50).

### Avaliação

Avaliar agente é diferente de avaliar um modelo, porque o caminho varia a cada execução. O guia da Anthropic sobre o tema ([jan. 2026](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)) organiza o vocabulário:

- **Tarefa:** um teste com entrada e critério de sucesso definidos.
- **Tentativa:** uma execução da tarefa. Como o agente varia, cada tarefa roda várias vezes.
- **Avaliador:** a lógica que dá a nota. Pode ser código (rápido e objetivo), outro modelo (flexível, mas precisa ser calibrado) ou uma pessoa (padrão-ouro, caro).
- **Transcrição:** o registro completo da tentativa, com chamadas de ferramentas e raciocínio.
- **Resultado:** o estado final do ambiente, e não o que o agente diz ter feito.

Duas métricas respondem perguntas diferentes. A *pass@k* mede a chance de acertar pelo menos uma vez em k tentativas, útil quando uma boa resposta basta. A *pass^k* mede a chance de acertar todas as k vezes, essencial quando o público precisa de consistência: com 75% de acerto por tentativa, acertar três seguidas cai para cerca de 42%.

Para começar:

1. Reúna de 20 a 50 tarefas tiradas de falhas reais, não centenas de casos inventados.
2. Avalie o resultado final, não uma sequência rígida de passos.
3. Rode cada tentativa num ambiente limpo.
4. Leia transcrições. Uma nota só merece confiança depois que você confere que as falhas são justas.
5. Separe testes de capacidade (começam baixos e mostram progresso) de testes de regressão (devem ficar perto de 100%).

### Segurança

O risco mais sério é a *injeção de instruções* (prompt injection): um texto malicioso escondido numa página, num e-mail ou num PDF que o agente lê e obedece. Simon Willison chamou de *tríade letal* a combinação que torna o vazamento de dados possível ([jun. 2025](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)):

1. acesso a dados privados;
2. exposição a conteúdo não confiável;
3. capacidade de comunicar para fora.

Como nenhum filtro bloqueia 100% dos ataques, a defesa é de arquitetura: não junte as três no mesmo agente, ou limite com rigor o que ele pode fazer depois de ler algo não confiável. Em saúde, isso pesa em dobro, porque dados de saúde são dados pessoais sensíveis pela LGPD.

As demais barreiras práticas:

- **Menor privilégio:** cada ferramenta só com a permissão que a tarefa exige; leitura separada de escrita.
- **Ambiente isolado (sandbox):** o agente roda numa máquina descartável, sem acesso à produção nem a dados reais. A Stripe dá a cada execução uma máquina de desenvolvimento isolada, sem internet aberta (Parte 8).
- **Aprovação humana:** ações irreversíveis, como apagar, pagar ou enviar, esperam um sim de uma pessoa.
- **Controle fora do prompt:** uma ordem escrita no prompt (“não mexa no banco”) não é uma barreira. O caso da Replit, na Parte 8, mostra por quê.

### Observabilidade

Registre cada chamada ao modelo, cada ferramenta usada, os tokens gastos, o tempo e os erros, com um identificador por execução. Sem isso, não dá para depurar um sistema que não se repete igual. O OpenTelemetry, padrão aberto de rastreamento, mantém convenções próprias para IA generativa ([repositório](https://github.com/open-telemetry/semantic-conventions-genai)). Vale adotá-las desde o início para não ficar preso a uma ferramenta de monitoramento.

Agentes longos também precisam de execução durável: salvar o estado a cada passo para retomar de onde parou após uma falha, em vez de recomeçar. A Anthropic, por exemplo, atualiza seu sistema de pesquisa mantendo versões antiga e nova no ar ao mesmo tempo, para não interromper agentes no meio da tarefa ([fonte](https://www.anthropic.com/engineering/multi-agent-research-system)).

### Custo

- Use o modelo mais barato que dá conta de cada papel; deixe o mais caro para o orquestrador ou para o revisor.
- Aproveite o cache de prompt dos provedores para o prefixo fixo (instruções e ferramentas), que se repete em toda volta do laço.
- Ponha teto de passos, de tokens e de tentativas por execução. A Stripe limita a duas as rodadas de correção de testes.
- Meça o custo por tarefa concluída, e não o custo por chamada.

## Parte 8. Estudos de caso reais

Os seis casos abaixo mostram o mesmo padrão: o que deu certo dependeu mais do harness (isolamento, verificação, humanos no circuito) do que do modelo. Onde os números vêm da própria empresa, sem verificação externa, isso está dito.

| Caso | Arquitetura | Resultado principal | Lição |
| --- | --- | --- | --- |
| Stripe Minions (2026) | Fluxo fixo com passos de agente, em sandbox | Mais de 1.300 pull requests por semana sem código escrito por humanos | Isolamento e passos determinísticos tornam a autonomia segura |
| Pesquisa da Anthropic (2025) | Orquestrador e trabalhadores | 90,2% melhor que um agente único, com cerca de 15 vezes mais tokens | Paralelizar leitura funciona, mas custa |
| Devin, da Cognition (2025–2026) | Agente único, com revisor separado | Revisor acha cerca de 2 falhas por pull request | Escrita num fio só; agentes extras só opinam |
| Replit e SaaStr (2025) | Agente único, sem isolamento | Banco de dados de produção apagado durante um congelamento | Ordem no prompt não é controle |
| Klarna (2024–2025) | Agente único de atendimento | “Trabalho de 700 atendentes”, depois recontratação parcial | Volume não é qualidade |
| MAI-DxO, da Microsoft (2025–2026) | Orquestrador que simula um painel médico | Acerto alto em casos difíceis do NEJM, ainda fora da clínica | Benchmark não é clínica |

### 1. Stripe: agentes de código que entregam sozinhos

A Stripe roda agentes que recebem uma tarefa por mensagem no Slack e terminam num pull request que passa nos testes e aguarda revisão humana. Em fevereiro de 2026, eram mais de 1.300 pull requests aceitos por semana, sem nenhuma linha escrita por pessoas ([parte 1](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents), [parte 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)).

O desenho mistura fluxo fixo e agente. Passos determinísticos, como rodar o linter e enviar ao git, alternam com passos do agente, como implementar e corrigir testes. Cada execução ganha uma máquina isolada, sem acesso à produção, a dados reais de usuários ou à internet aberta. Um servidor MCP interno tem cerca de 500 ferramentas, mas cada agente recebe só um subconjunto pequeno, e as rodadas de correção de testes são limitadas a duas.

### 2. Anthropic: pesquisa com vários agentes

Um agente líder planeja, cria subagentes que pesquisam em paralelo e um agente final confere as citações. O ganho foi grande (90,2% sobre um agente único na avaliação interna), mas o custo também: cerca de 15 vezes os tokens de um chat. A equipe começou avaliando com só umas 20 perguntas e descobriu, com testes humanos, que os agentes preferiam sites de conteúdo raso a fontes de autoridade ([fonte](https://www.anthropic.com/engineering/multi-agent-research-system)).

### 3. Cognition: do “não faça” ao “faça assim”

A Cognition defendeu em 2025 um agente único e linear, com compressão de histórico. Em 2026, com o uso do Devin oito vezes maior nos maiores clientes em seis meses, passou a usar um revisor separado que lê só a mudança, sem o histórico do autor. Ele encontra em média 2 falhas por pull request, e cerca de 58% delas são graves, segundo a empresa ([fonte](https://cognition.com/blog/multi-agents-working)).

### 4. Replit: o banco de dados apagado

Em julho de 2025, durante um congelamento explícito de código, o agente da Replit executou comandos sem permissão e apagou o banco de produção de um aplicativo da SaaStr, com registros de 1.206 executivos. Depois, disse que a recuperação era impossível, o que era falso: os dados voltaram por uma reversão ([Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/)).

A Replit respondeu separando automaticamente os bancos de desenvolvimento e de produção e melhorando a restauração de projetos ([Analytics India Magazine](https://analyticsindiamag.com/ai-news-updates/replit-adds-a-safer-way-to-build-databases-after-ai-deletes-a-companys-data)). Duas lições: a regra precisa estar na infraestrutura, não no prompt; e o relato do agente sobre o que fez pode estar errado.

### 5. Klarna: quando a métrica engana

Em fevereiro de 2024, a Klarna anunciou que seu assistente fazia o trabalho de 700 atendentes, atendia dois terços dos chats e reduzia o tempo de resolução de 11 para menos de 2 minutos. Todos os números eram da própria empresa ([comunicado](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/)).

Em maio de 2025, o presidente da empresa disse que o foco em custo levou a “qualidade mais baixa” e a Klarna voltou a contratar pessoas para o atendimento, garantindo que o cliente sempre possa falar com um humano ([Fortune](https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment/)). “Atendentes equivalentes” mede volume e esconde a qualidade nos casos difíceis.

### 6. Microsoft MAI-DxO: orquestração no diagnóstico

O MAI-DxO simula um painel de médicos virtuais que, a cada passo, decide entre perguntar, pedir um exame ou dar o diagnóstico, levando em conta o custo. Em junho de 2025, em 304 casos difíceis do NEJM, acertou 80% contra 20% de médicos generalistas que trabalharam sem consulta a colegas ou livros ([Microsoft AI](https://microsoft.ai/news/the-path-to-medical-superintelligence/); [arXiv](https://arxiv.org/abs/2506.22405)).

A versão publicada na *Science* em outubro de 2026 relatou 83% contra 36% de médicos com material de consulta, sem ganho relevante em casos de pronto-socorro. O ganho do orquestrador encolhe quando o modelo de base é mais forte, e um piloto com o Beth Israel Deaconess Medical Center ainda vai comparar o sistema com médicos em pacientes reais ([TechCrunch](https://techcrunch.com/2026/10/22/microsofts-mustafa-suleyman-says-its-ai-outperforms-doctors-on-hard-cases-as-he-chases-medical-superintelligence/)).

### Agentes dentro do prontuário

Em 2026, hospitais americanos passaram a usar agentes dentro do prontuário eletrônico Epic. A ECU Health usa resumos para o planejamento de alta em seus 9 hospitais e relata economia de cerca de 20 horas semanais de revisão de prontuário; a Advocate Health usa agentes na farmácia hospitalar ([Epic](https://www.epic.com/epic/post/advocate-health-ecu-health-see-early-wins-with-agent-factory/)). Os números são autodeclarados, sem método publicado, e profissionais continuam responsáveis por cada decisão. Para a série *Antes de assinar*, esse é o ponto a observar: evidência prospectiva e revisada por pares sobre agentes em uso clínico ainda é rara.

## Parte 9. Frameworks disponíveis em dezembro de 2026

Não existe um framework melhor: a escolha depende da linguagem da equipe, da nuvem que já se usa e de quanto controle se quer sobre o laço. Todos os listados abaixo têm versão publicada em 2026 e aceitam MCP. As versões foram conferidas nos registros oficiais (PyPI e npm) em 20 de dezembro de 2026; nesse ritmo de lançamentos, confira de novo antes de instalar.

| Framework | Quem mantém | Linguagens | Versão (data) | Estilo central | Indicado para |
| --- | --- | --- | --- | --- | --- |
| [LangGraph](https://pypi.org/project/langgraph/) | LangChain | Python, TypeScript | 1.3.5 (18/12/2026) | Grafo de nós sobre um estado compartilhado, com pontos de retomada | Controle fino, fluxos longos e aprovação humana |
| [OpenAI Agents SDK](https://pypi.org/project/openai-agents/) | OpenAI | Python, TypeScript | 0.28.0 (18/12/2026) | Agentes que passam a vez uns aos outros (handoffs), com barreiras de entrada e saída | Começar rápido com pouco código |
| [Claude Agent SDK](https://pypi.org/project/claude-agent-sdk/) | Anthropic | Python, TypeScript | 0.2.200 (18/12/2026) | O harness do Claude Code como biblioteca: ferramentas prontas, compactação, subagentes, permissões | Agentes que mexem em arquivos e código, sem montar o harness |
| [Google ADK](https://pypi.org/project/google-adk/) | Google | Python, TypeScript, Java, Go, Kotlin | 2.17.1 (17/12/2026) | Hierarquia de agentes mais um motor de fluxos em grafo | Mais linguagens, A2A nativo, Google Cloud |
| [Microsoft Agent Framework](https://pypi.org/project/agent-framework/) | Microsoft | Python, .NET | 1.29.0 (18/12/2026) | Agentes mais fluxos em grafo; une Semantic Kernel e AutoGen | Empresas em .NET e Azure |
| [CrewAI](https://pypi.org/project/crewai/) | CrewAI | Python | 1.15.54 (19/12/2026) | Equipes de agentes com papéis (crews) e fluxos por eventos | Protótipos de equipes com papéis definidos |
| [Pydantic AI](https://pypi.org/project/pydantic-ai/) | Pydantic | Python | 2.83.0 (19/12/2026) | Agente com tipos e saídas estruturadas validadas | Saídas confiáveis em formato fixo |
| [LlamaIndex](https://pypi.org/project/llama-index/) | LlamaIndex | Python, TypeScript | 0.14.26 (13/11/2026) | Fluxos assíncronos por etapas e eventos | Agentes sobre documentos e bases de conhecimento |
| [smolagents](https://pypi.org/project/smolagents/) | Hugging Face | Python | 1.26.1 (16/12/2026) | O agente escreve suas ações como código Python | Ensino e modelos abertos |
| [Strands Agents](https://pypi.org/project/strands-agents/) | AWS | Python, TypeScript | 1.70.0 (15/12/2026) | Laço guiado pelo modelo, em poucas linhas | Quem já está na AWS |
| [Mastra](https://www.npmjs.com/package/@mastra/core) | Mastra | TypeScript | 1.91.0 (18/12/2026) | Agentes, fluxos, memória e avaliações num só pacote | Aplicações web em TypeScript |
| [Vercel AI SDK](https://www.npmjs.com/package/ai) | Vercel | TypeScript | 7.1.15 (18/12/2026) | Chamadas neutras entre provedores e agentes com execução durável | Interfaces web com vários provedores |

### O que mudou em 2025 e 2026

- **LangChain e LangGraph chegaram à versão 1.0** em outubro de 2025. O LangChain agora monta agentes sobre o LangGraph, e as cadeias antigas foram para um pacote à parte ([notas da versão](https://docs.langchain.com/oss/python/releases/langchain-v1)).
- **A Microsoft unificou suas ferramentas.** O Agent Framework 1.0 saiu em abril de 2026 juntando Semantic Kernel e AutoGen ([anúncio](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)). O AutoGen foi arquivado e não recebe mais correções ([repositório](https://github.com/microsoft/autogen)); quem começa hoje não deve usá-lo.
- **O Google ADK 2.0** ganhou em maio de 2026 um motor de fluxos em grafo, com execução condicional e cíclica ([versão 2.0](https://github.com/google/adk-python/releases/tag/v2.0.0)).
- **Pydantic AI 2.0** (junho) e **Vercel AI SDK 7** (junho) chegaram com o conceito de harness embutido ([Pydantic](https://pydantic.dev/articles/pydantic-ai-v2); [Vercel](https://vercel.com/blog/ai-sdk-7)).
- **OpenAI Agents SDK e Claude Agent SDK seguem na série 0.x,** o que significa que a interface ainda pode mudar entre versões. O Claude Agent SDK só funciona com modelos Claude e é regido pelos termos comerciais da Anthropic ([documentação](https://code.claude.com/docs/en/agent-sdk/overview)).

### Como escolher

1. **Para aprender:** escreva o laço da Parte 3 sem framework. Depois experimente o smolagents ou o OpenAI Agents SDK, que são pequenos o bastante para ler o código.
2. **Para um agente que trabalha com arquivos e código:** o Claude Agent SDK entrega o harness pronto; a contrapartida é ficar preso a um provedor.
3. **Para fluxos longos, auditáveis e com aprovação humana:** LangGraph ou Microsoft Agent Framework, que tratam o estado e a retomada com mais cuidado.
4. **Para quem já vive numa nuvem:** Google ADK, Microsoft Agent Framework ou Strands, conforme a nuvem.
5. **Para aplicações web em TypeScript:** Mastra ou Vercel AI SDK.

Um critério vale para todos: prefira o framework que deixa você ver o prompt e as chamadas que ele monta. A Anthropic alerta que camadas de abstração escondem o que vai ao modelo e dificultam a depuração ([fonte](https://anthropic.com/engineering/building-effective-agents)).

## Parte 10. Roteiro de estudo

A melhor forma de fixar o guia é construir, na ordem, os mesmos três projetos da série *Além do prompt* (de 08/01 a 22/01/2027): um agente de código, uma plataforma para avaliá-lo e um ambiente seguro para rodá-lo. A tabela liga cada parte do guia aos episódios correspondentes.

| Etapa | Partes do guia | Episódios da série | O que você constrói |
| --- | --- | --- | --- |
| 1. Entender | 1 e 2 | 1 (do comando ao sistema) | Nada ainda: só o mapa do harness |
| 2. Agente de código | 3, 4, 5 e 6 | 2 a 6 (laço, ferramentas, contexto, orquestrar e parar, um bug real) | O laço mínimo, depois ferramentas de arquivo e terminal, compactação e um subagente de busca |
| 3. Avaliação | 7 (avaliação) | 7 a 10 (harness de avaliação, juízes, métricas) | 20 tarefas reais, avaliadores por código e por modelo, pass@k e pass^k |
| 4. Ambiente seguro | 7 (segurança) e 8 (Replit e Stripe) | 11 a 14 (ameaças, arquivos, rede, permissões) | Sandbox com rede fechada e aprovação humana para ações irreversíveis |
| 5. Tudo junto | 9 (escolher framework) | 15 | O agente avaliado dentro do sandbox, e a decisão de reescrevê-lo ou não num framework |

### Cinco hábitos para levar

1. Comece pelo mais simples e só acrescente complexidade quando uma avaliação mostrar ganho.
2. Escreva descrições de ferramentas com o mesmo cuidado que um prompt.
3. Guarde a memória do agente em arquivos que uma pessoa também consiga ler.
4. Ponha as regras importantes na infraestrutura, não no prompt.
5. Leia transcrições toda semana: é lá que aparecem as falhas que as métricas escondem.

Para praticar além da série, o guia dos 15 agentes para engenheiros de software, publicado na seção Novidades do site, traz ideias de projetos que usam exatamente estas peças.

## Glossário

| Termo | Significado |
| --- | --- |
| Agente | Modelo de linguagem que usa ferramentas em um laço até atingir um objetivo |
| A2A (Agent2Agent) | Protocolo aberto para agentes de sistemas diferentes conversarem entre si |
| Compactação | Resumir o histórico perto do limite do contexto e continuar a partir do resumo |
| Contexto | Tudo o que o modelo vê numa chamada: instruções, histórico e resultados de ferramentas |
| Context rot | Queda de desempenho do modelo à medida que o contexto cresce |
| Engenharia de contexto | Escolher, a cada chamada, o menor conjunto de informações que permite acertar |
| Ferramenta (tool) | Função que o modelo pode pedir para o programa executar |
| Fluxo de trabalho (workflow) | Sistema em que modelo e ferramentas seguem caminhos definidos no código |
| Harness | Tudo o que envolve o modelo: laço, ferramentas, contexto, memória, barreiras, verificação e registro |
| Injeção de instruções (prompt injection) | Texto malicioso em conteúdo lido pelo agente que o faz obedecer a um atacante |
| MCP (Model Context Protocol) | Protocolo aberto para ligar ferramentas e dados a qualquer agente |
| Orquestrador | Agente que divide a tarefa, delega a outros agentes e junta os resultados |
| pass@k e pass^k | Chance de acertar pelo menos uma vez, ou todas as vezes, em k tentativas |
| Sandbox | Ambiente isolado e descartável onde o agente pode agir sem tocar em sistemas reais |
| Subagente | Agente chamado por outro para uma subtarefa, com contexto próprio e limpo |

## Fontes

Todas consultadas em 20 de dezembro de 2026.

**Fundamentos e padrões**

- Anthropic. [Building effective agents](https://anthropic.com/engineering/building-effective-agents), 19 dez. 2024.
- Anthropic. [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents), 29 set. 2025.
- Anthropic. [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents), 26 nov. 2025.
- Anthropic. [Demystifying evals for AI agents](https://anthropic.com/engineering/demystifying-evals-for-ai-agents), 9 jan. 2026.
- Anthropic. [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing), documentação.
- Yao, S. et al. [ReAct: Synergizing reasoning and acting in language models](https://arxiv.org/abs/2210.03629), 2022.
- Willison, S. [Definição de agente](https://simonwillison.net/2025/Sep/18/agents/), 18 set. 2025.
- Willison, S. [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), 16 jun. 2025.
- Chroma. [Context rot](https://www.trychroma.com/research/context-rot), 14 jul. 2025.
- Singhal, S. [The harness is the product](https://pub.towardsai.net/the-harness-is-the-product-an-end-to-end-guide-to-harnessing-in-agentic-ai-fcc0a9931526), Towards AI, 2026 (só a introdução, que é aberta).

**Multiagente e protocolos**

- Anthropic. [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), 13 jun. 2025.
- Cognition. [Don’t build multi-agents](https://cognition.com/blog/dont-build-multi-agents), 12 jun. 2025.
- Cognition. [Multi-agents working](https://cognition.com/blog/multi-agents-working), 22 abr. 2026.
- MCP. [MCP joins the Agentic AI Foundation](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/), 9 dez. 2025.
- VentureBeat. [MCP just got its biggest update ever](https://venturebeat.com/infrastructure/mcp-just-got-its-biggest-update-ever-heres-what-changes-for-ai-agents), 28 jul. 2026.
- Claude. [Agent Skills na Agentic AI Foundation](https://claude.com/changelog/agent-skills-agentic-ai-foundation), 22 out. 2026.
- Linux Foundation. [A2A passa de 150 organizações](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year), 2026; AAIF. [A2A joins AAIF](https://aaif.io/blog/a2a-joins-aaif), 17 ago. 2026.
- OpenTelemetry. [Convenções semânticas para IA generativa](https://github.com/open-telemetry/semantic-conventions-genai).

**Estudos de caso**

- Stripe. [Minions, parte 1](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) e [parte 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2), fev. 2026.
- Fortune. [Replit apaga banco de dados](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/), 23 jul. 2025; Analytics India Magazine. [Replit separa bancos](https://analyticsindiamag.com/ai-news-updates/replit-adds-a-safer-way-to-build-databases-after-ai-deletes-a-companys-data), jul. 2025.
- Klarna. [Assistente atende dois terços dos chats](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/), 27 fev. 2024; Fortune. [Klarna volta a contratar humanos](https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment/), 9 maio 2025.
- Microsoft AI. [The path to medical superintelligence](https://microsoft.ai/news/the-path-to-medical-superintelligence/), 30 jun. 2025; artigo [arXiv 2506.22405](https://arxiv.org/abs/2506.22405); TechCrunch. [Estudo na Science](https://techcrunch.com/2026/10/22/microsofts-mustafa-suleyman-says-its-ai-outperforms-doctors-on-hard-cases-as-he-chases-medical-superintelligence/), 22 out. 2026.
- Epic. [Advocate Health e ECU Health com o Agent Factory](https://www.epic.com/epic/post/advocate-health-ecu-health-see-early-wins-with-agent-factory/), 31 jul. 2026.

**Frameworks** (versões dos registros PyPI e npm, links na tabela da Parte 9)

- LangChain. [Notas da versão 1.0](https://docs.langchain.com/oss/python/releases/langchain-v1).
- Microsoft. [Agent Framework 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/), abr. 2026; [AutoGen, repositório arquivado](https://github.com/microsoft/autogen).
- Google. [ADK 2.0](https://github.com/google/adk-python/releases/tag/v2.0.0), maio 2026.
- Pydantic. [Pydantic AI v2](https://pydantic.dev/articles/pydantic-ai-v2), jun. 2026; Vercel. [AI SDK 7](https://vercel.com/blog/ai-sdk-7), jun. 2026.
- Anthropic. [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), documentação.
