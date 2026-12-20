#!/usr/bin/env python3
"""Gera o guia "15 agentes de IA para engenheiros de software construírem em 2027".

Página: novidades/15-agentes-de-ia-para-engenheiros.html
Imagem de prévia: assets/og/guia-15-agentes.jpg

Reaproveita cabeçalho, rodapé, inscrição e compartilhar de gerar_novidades.py
(que por sua vez usa gerar_series.py) e acrescenta um visual próprio de guia.
O texto foi escrito em português com palavras próprias, a partir da introdução
pública do artigo de Mayank Jain (Level Up Coding) e de fontes abertas.

Uso:
    python3 gerar_guia_agentes.py
"""
import html, os, re
from PIL import Image, ImageDraw, ImageFont
import gerar_novidades as gn
import gerar_series as gs

BASE = os.path.dirname(os.path.abspath(__file__))
GUIA = next(g for g in gn.GUIAS if g["slug"] == "15-agentes-de-ia-para-engenheiros")
PAGINA = GUIA["slug"] + ".html"
URL = gn.URL_BASE + PAGINA
OG_IMG = "https://serufo.github.io/assets/og/guia-15-agentes.jpg"
OG_ALT = "15 agentes de IA para engenheiros de software construírem em 2027, guia do Serufo"
ARTIGO = "https://levelup.gitconnected.com/15-ai-agents-every-software-engineer-should-build-in-2027-ef8a9aa33c5d"

NIVEIS = {"Iniciante": "ini", "Intermediário": "int", "Avançado": "ava"}

# Cada agente: (ícone Font Awesome, nome, padrão, nível, o que faz, por que construir,
#               arquitetura, [passos], riscos)
AGENTES = [
    ("fa-magnifying-glass", "Pesquisador com citações", "Laço ReAct com busca", "Iniciante",
     "Recebe uma pergunta técnica, busca na web, lê as páginas e devolve uma resposta curta com a fonte de cada afirmação.",
     "É o menor projeto que exercita o ciclo completo: planejar, chamar ferramenta, observar e decidir parar.",
     "Um laço ReAct com duas ferramentas, `buscar(consulta)` e `ler_pagina(url)`, e um limite de passos. "
     "Uma API de busca (Tavily, Brave, Bing ou a busca nativa do provedor do modelo) e um extrator de texto de HTML.",
     ["Escreva o laço à mão, sem framework, para entender cada chamada.",
      "Defina as duas ferramentas com descrições claras e exemplos de uso.",
      "Exija no prompt que cada frase traga a URL de onde veio.",
      "Limite o agente a cerca de 10 chamadas e registre todas.",
      "Monte 20 perguntas de teste com resposta conhecida e meça acertos."],
     "Páginas lidas podem conter instruções escondidas (injeção de prompt). Trate todo texto buscado como dado, "
     "nunca como ordem, e confira se a citação de fato sustenta a frase."),
    ("fa-code", "Assistente da base de código", "RAG agêntico", "Iniciante",
     "Responde perguntas sobre um repositório (\"onde validamos o token?\", \"quem chama esta função?\") apontando arquivo e linha.",
     "Mostra a diferença entre RAG fixo e RAG agêntico, em que o agente decide o que buscar a seguir. É útil desde o primeiro dia num time novo.",
     "Ferramentas de busca textual (ripgrep), leitura de arquivo e listagem de diretórios. Opcionalmente, um índice de "
     "embeddings e um índice de símbolos (tree-sitter ou o servidor de linguagem do projeto).",
     ["Comece só com `grep`, `ler_arquivo` e `listar_pasta`.",
      "Peça que toda resposta cite caminho e linhas.",
      "Acrescente busca semântica só se as perguntas de teste mostrarem falhas da busca textual.",
      "Exponha as ferramentas por um servidor MCP para usar o agente dentro do editor."],
     "Respostas confiantes sobre código que o agente não leu. Mantenha o acesso apenas de leitura e evite enviar "
     "segredos do repositório (arquivos `.env`, chaves) ao modelo."),
    ("fa-code-pull-request", "Revisor de pull requests", "Encadeamento de prompts", "Iniciante",
     "Lê o diff de um PR, procura erros de lógica, casos de borda e quebras de convenção, e deixa comentários por linha.",
     "Ensina a trabalhar com contexto longo e a separar sinal de ruído. Um revisor que comenta tudo é ignorado em uma semana.",
     "Um fluxo em etapas: buscar o diff, ler os arquivos tocados, gerar achados, filtrar por confiança e publicar. "
     "Integra com a API do GitHub ou do GitLab e roda como GitHub Action.",
     ["Comece gerando a revisão em texto local, sem publicar nada.",
      "Peça a cada achado um nível de confiança e uma justificativa com a linha.",
      "Acrescente uma segunda chamada que descarta achados fracos.",
      "Só depois publique comentários, e marque-os como gerados por IA."],
     "Falsos positivos cansam o time. Meça quantos comentários os autores aceitam e nunca deixe o agente aprovar ou fazer merge sozinho."),
    ("fa-flask-vial", "Gerador de testes", "Avaliador e otimizador", "Intermediário",
     "Escreve testes unitários para um módulo, roda os testes e corrige os que falham até passarem ou até provar que há um bug no código.",
     "É o padrão avaliador e otimizador em sua forma mais clara: o resultado dos testes é um juiz objetivo.",
     "Ferramentas para ler código, escrever arquivo de teste e executar o test runner (pytest, Jest, JUnit) num contêiner. "
     "Ferramenta de cobertura para guiar o que falta testar.",
     ["Dê ao agente o módulo e o relatório de cobertura.",
      "Deixe-o escrever testes e rodar, em laço, com limite de tentativas.",
      "Proíba alterar o código de produção; se o teste revela um bug, ele relata.",
      "Avalie com teste de mutação (mutmut, Stryker) para ver se os testes pegam erros reais."],
     "Testes que só confirmam o comportamento atual, inclusive os bugs, ou que passam sem testar nada. Revise as asserções, não só o ícone verde."),
    ("fa-database", "Analista de dados (texto para SQL)", "Ferramenta com validação", "Intermediário",
     "Recebe uma pergunta de negócio em português, escreve a consulta SQL, executa, confere o resultado e responde com números e um gráfico simples.",
     "Exige ensinar o esquema do banco ao modelo e validar a saída antes de mostrar. É um dos usos de agentes com mais demanda nas empresas.",
     "Ferramentas `listar_tabelas`, `descrever_tabela`, `executar_consulta` (somente leitura, com limite de linhas e tempo) "
     "e uma ferramenta de gráfico. Um dicionário de dados com o significado de cada coluna.",
     ["Crie um usuário do banco com permissão só de leitura e uma cópia anonimizada dos dados.",
      "Dê ao agente o dicionário de dados e exemplos de consultas corretas.",
      "Faça o agente explicar a consulta antes de executar.",
      "Compare com respostas calculadas à mão para 30 perguntas."],
     "Consultas que rodam e devolvem o número errado, por exemplo por um JOIN duplicando linhas. Dados pessoais nunca "
     "devem sair do banco sem necessidade; em saúde, isso inclui seguir a LGPD."),
    ("fa-book-open", "Agente de documentação viva", "Fluxo disparado por evento", "Intermediário",
     "A cada PR que muda uma API ou um comportamento, encontra a documentação afetada (README, docs, comentários) e propõe a atualização no mesmo PR.",
     "Documentação desatualizada é um problema crônico, e este agente ensina a disparar trabalho a partir de eventos, sem conversa.",
     "Um fluxo acionado por webhook do repositório: ler o diff, buscar trechos da documentação que citam o que mudou, "
     "redigir a edição e abrir uma sugestão. Ferramentas de busca no repositório e da API do GitHub.",
     ["Liste os tipos de mudança que exigem documentação (assinatura pública, variável de configuração, comando).",
      "Para cada tipo, defina onde procurar a documentação correspondente.",
      "Gere a edição como sugestão no PR, nunca como commit direto.",
      "Meça quantas sugestões os autores aceitam."],
     "Edições que soam corretas mas descrevem o comportamento errado. A sugestão deve citar a linha do código que a justifica."),
    ("fa-screwdriver-wrench", "Consertador de CI", "Laço com execução em sandbox", "Intermediário",
     "Quando a integração contínua falha, lê o log, reproduz o erro num ambiente isolado, propõe a correção e confirma que os testes voltaram a passar.",
     "Junta leitura de logs longos, execução de comandos e verificação objetiva. É o primeiro agente da lista que age, não só comenta.",
     "Um laço com execução de shell dentro de um contêiner descartável (Docker, devcontainer ou uma sandbox na nuvem), "
     "acesso de leitura ao log da CI e permissão para criar um branch.",
     ["Classifique a falha primeiro: teste quebrado, erro de compilação, dependência ou instabilidade (flaky).",
      "Reproduza localmente na sandbox antes de mexer no código.",
      "Limite o agente a alterar só os arquivos ligados ao erro.",
      "Abra a correção como PR separado para revisão humana."],
     "A saída mais fácil para um agente é desligar ou pular o teste que falha. Proíba isso nas instruções e confira no diff. "
     "Nunca dê acesso a segredos de produção dentro da sandbox."),
    ("fa-bug", "Resolvedor de issues", "Agente autônomo de código", "Avançado",
     "Recebe uma issue do GitHub, explora o repositório, escreve a correção, roda os testes e abre um PR com a explicação.",
     "É o agente de código completo, o mesmo tipo de tarefa medido pelo [SWE-bench](https://arxiv.org/abs/2310.06770), "
     "que reúne 2.294 problemas reais de 12 repositórios Python. Construir um, mesmo modesto, mostra por dentro como "
     "funcionam Claude Code, Codex, Copilot Agent e similares.",
     "Juntam-se as peças dos agentes 2, 4 e 7: busca no código, edição de arquivos, execução de testes em sandbox e acesso "
     "à API do repositório. A interface das ferramentas importa muito: a Anthropic relata que exigir caminhos absolutos de "
     "arquivo eliminou uma classe inteira de erros do seu agente.",
     ["Escolha 10 issues já resolvidas de um projeto que você conhece e esconda a solução.",
      "Dê ao agente ferramentas de ler, buscar, editar e testar.",
      "Peça um plano curto antes das edições.",
      "Compare o PR do agente com a correção real e anote onde ele erra.",
      "Só depois teste em issues abertas, sempre com revisão humana."],
     "Mudanças grandes demais, correções que passam nos testes sem resolver o problema e custo alto por tarefa. Ponha limite de passos e de gasto."),
    ("fa-cubes", "Atualizador de dependências", "Planejador e executor", "Intermediário",
     "Atualiza bibliotecas ou migra de versão de framework (por exemplo, de uma versão principal de React ou Django para a "
     "seguinte), lendo as notas de versão e ajustando o código que quebra.",
     "Ensina o padrão planejador e executor: primeiro um plano com todas as mudanças, depois a execução em partes pequenas e verificáveis.",
     "Um agente planejador que lê o changelog e o código e lista os pontos de mudança, e executores que tratam cada ponto "
     "com testes. Ferramentas como Renovate ou Dependabot abrem o PR inicial; o agente cuida do que quebra depois.",
     ["Gere o plano e revise-o antes de qualquer edição.",
      "Execute um item do plano por commit.",
      "Rode testes após cada commit e pare no primeiro erro que o agente não resolver.",
      "Registre o que precisou de intervenção humana."],
     "Pacotes falsos ou com nome parecido (typosquatting) e versões com vulnerabilidade. Use só o registro oficial de pacotes e confira os nomes."),
    ("fa-globe", "Agente de navegador para testes", "Uso de computador", "Avançado",
     "Recebe um roteiro em linguagem natural (\"faça login, adicione um item ao carrinho e confira o total\") e o executa num "
     "navegador, relatando onde a interface falhou.",
     "Uso de computador e de navegador é uma das fronteiras mais ativas dos agentes. O projeto ensina a lidar com páginas "
     "que mudam e com ações que têm efeito real.",
     "Playwright ou Selenium controlado pelo agente, com leitura da árvore de acessibilidade da página (mais estável que "
     "capturas de tela) e capturas para conferência. Roda contra um ambiente de testes, nunca o de produção.",
     ["Comece com o agente gerando código Playwright a partir do roteiro, que você revisa e guarda.",
      "Depois, deixe-o executar ao vivo e comparar com o esperado.",
      "Salve a gravação de cada execução para depuração."],
     "Páginas podem trazer instruções escondidas para o agente. Use contas de teste, sem dados reais, e bloqueie compras, envios e exclusões."),
    ("fa-shield-halved", "Revisor de segurança", "Roteamento e paralelização", "Avançado",
     "Analisa um PR ou um repositório em busca de vulnerabilidades (injeção de SQL, segredos no código, autenticação frágil, "
     "dependências vulneráveis) e explica cada achado com a correção sugerida.",
     "Mostra o roteamento e a paralelização: cada tipo de problema vai para um verificador especializado, e os resultados são consolidados no fim.",
     "Ferramentas clássicas fazem a primeira varredura (Semgrep, CodeQL, gitleaks, auditoria de dependências), e o modelo "
     "filtra falsos positivos, prioriza e explica. Verificadores paralelos por categoria, como a lista OWASP.",
     ["Rode as ferramentas estáticas e entregue os resultados ao agente.",
      "Peça ao agente que confirme cada achado lendo o código e indicando o caminho do dado até o ponto vulnerável.",
      "Teste o agente num projeto propositalmente vulnerável (OWASP Juice Shop, por exemplo).",
      "Publique os achados só para o time de segurança, não em público."],
     "Falsos negativos dão uma sensação errada de segurança: o agente complementa a revisão humana, não a substitui. "
     "Achados de vulnerabilidade são informação sensível."),
    ("fa-bell", "Agente de resposta a incidentes", "Ferramentas de observabilidade", "Avançado",
     "Quando um alerta dispara, reúne logs, métricas, traces e as últimas implantações, levanta hipóteses de causa e propõe "
     "os próximos passos ao engenheiro de plantão.",
     "É o agente que mais economiza tempo sob pressão e ensina a resumir muitos dados de fontes diferentes sem inventar.",
     "Ferramentas de leitura para observabilidade (Datadog, Grafana, Prometheus, Sentry, CloudWatch), para o histórico de "
     "deploys e para os runbooks do time. Integração com Slack ou Teams para postar o resumo no canal do incidente.",
     ["Dê ao agente apenas acesso de leitura.",
      "Comece com incidentes passados, já com causa conhecida, e compare as hipóteses do agente com a causa real.",
      "Faça o agente citar o gráfico ou a linha de log que sustenta cada hipótese.",
      "Ações como reverter um deploy ficam como sugestão, com o comando pronto para o humano executar."],
     "Uma hipótese errada dita com confiança pode atrasar o conserto. Nunca dê ao agente permissão de mudar a produção sem aprovação humana."),
    ("fa-calendar-check", "Assistente de produtividade com MCP", "Agente com conectores", "Intermediário",
     "Lê e-mail, agenda e o gerenciador de tarefas, prepara um resumo do dia, propõe horários para reuniões e redige "
     "respostas para o usuário aprovar.",
     "É a forma mais direta de aprender o [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro), "
     "o padrão aberto para conectar aplicações de IA a sistemas externos, que o site oficial compara a uma porta USB-C "
     "para IA. Construir servidores MCP próprios é uma habilidade que serve para todos os outros agentes.",
     "Um cliente MCP (Claude Desktop, VS Code, Cursor ou um cliente próprio) ligado a servidores MCP de e-mail, calendário "
     "e tarefas. Escreva ao menos um servidor próprio, por exemplo para uma API interna.",
     ["Comece com ferramentas só de leitura e um resumo diário.",
      "Acrescente rascunhos de resposta que o usuário aprova antes do envio.",
      "Escreva um servidor MCP próprio com duas ou três ferramentas bem descritas.",
      "Registre cada ação do agente num log que o usuário possa consultar."],
     "Um e-mail recebido pode conter instruções para o agente (injeção de prompt indireta). O envio de mensagens, convites "
     "e exclusões deve sempre exigir confirmação humana."),
    ("fa-sitemap", "Sistema multiagente", "Orquestrador e trabalhadores", "Avançado",
     "Um orquestrador recebe uma tarefa grande (por exemplo, \"implemente esta funcionalidade de ponta a ponta\"), divide em "
     "partes, distribui para agentes especializados (pesquisa, código, testes, revisão) e junta os resultados.",
     "Ensina o padrão orquestrador e trabalhadores, em que as subtarefas são definidas durante a execução, e os problemas "
     "reais de coordenação: contexto compartilhado, conflitos e custo.",
     "Um orquestrador com uma ferramenta de \"delegar tarefa\" e trabalhadores com instruções e ferramentas próprias. "
     "Frameworks como LangGraph, CrewAI, AutoGen, OpenAI Agents SDK ou Claude Agent SDK ajudam, mas vale escrever a "
     "primeira versão à mão. Reaproveite os agentes 2, 3, 4 e 8 como trabalhadores.",
     ["Defina um formato fixo para o que cada trabalhador recebe e devolve.",
      "Faça os trabalhadores rodarem em paralelo só quando as partes forem independentes.",
      "Acrescente um revisor final que confere o todo.",
      "Meça se o sistema multiagente supera um único agente bem configurado na mesma tarefa; muitas vezes não supera."],
     "O custo cresce rápido, porque uma tarefa vira dezenas de chamadas de modelo; a OWASP passou o consumo descontrolado "
     "para o 6º lugar da sua lista de 2026 por esse motivo. Erros de um trabalhador se propagam para os outros."),
    ("fa-gauge-high", "Avaliador de agentes", "LLM como juiz e testes", "Avançado",
     "Roda um conjunto de tarefas de teste contra qualquer um dos agentes anteriores e mede acerto, custo, tempo e "
     "comportamento inseguro, gerando um relatório comparável entre versões.",
     "Sem avaliação, não se sabe se uma mudança no prompt ou no modelo melhorou ou piorou o agente. É o projeto que "
     "transforma os outros 14 em engenharia, e não em demonstração.",
     "Um conjunto de casos com resultado esperado, verificadores automáticos (testes, comparação exata, checagem de "
     "citações) e, onde não há verificação objetiva, um modelo como juiz com critérios escritos. Ferramentas como "
     "Promptfoo, Inspect, LangSmith ou Braintrust ajudam a registrar execuções.",
     ["Junte de 30 a 100 casos reais, incluindo casos difíceis e tentativas de ataque.",
      "Prefira verificações objetivas; use o modelo como juiz só onde for preciso, e confira uma amostra à mão.",
      "Rode cada caso mais de uma vez, porque agentes variam entre execuções.",
      "Integre a avaliação à CI e bloqueie mudanças que pioram os resultados."],
     "Um conjunto de testes pequeno ou parecido demais com os exemplos do prompt dá resultados otimistas. O juiz também erra, e precisa ser conferido."),
]

ROTEIRO = [
    ("Fundamentos", "1 e 2", "Escritos à mão, sem framework."),
    ("Fluxos com verificação", "3, 4 e 5", "Já com um primeiro conjunto de casos de teste."),
    ("Agentes que agem", "6, 7 e 9", "Em sandbox e sempre por PR."),
    ("Autonomia maior", "8, 10 e 12", "Com limites de passos e de custo."),
    ("Integração e escala", "11, 13 e 14", "Conectores, segurança e vários agentes."),
    ("Avaliação contínua", "15", "Ligado à CI de todos os anteriores."),
]

REGRAS = [
    ("fa-feather", "Simplicidade", "Um fluxo fixo bem testado costuma vencer um agente livre. Acrescente autonomia só quando ela melhorar o resultado de forma mensurável."),
    ("fa-lock", "Segurança fora do modelo", "Na lista OWASP de 2026, a injeção de prompt segue em 1º lugar e a autonomia excessiva subiu para o 3º. Cheque cada ação com regras de autorização que não dependam do julgamento do modelo."),
    ("fa-chart-line", "Medição", "Nenhuma mudança entra sem passar pelo avaliador. Meça acerto, custo e tempo a cada versão."),
]

PECAS = [
    ("fa-microchip", "Modelo", "Um LLM com bom uso de ferramentas (Claude, GPT, Gemini ou um modelo aberto)."),
    ("fa-toolbox", "Ferramentas", "Funções com nome, descrição e esquema de entrada claros. O [MCP](https://modelcontextprotocol.io/docs/getting-started/intro) é hoje o padrão aberto mais usado para expô-las."),
    ("fa-diagram-project", "Orquestração", "Um laço simples escrito à mão, ou um framework como LangGraph, OpenAI Agents SDK ou Claude Agent SDK."),
    ("fa-brain", "Memória e contexto", "Histórico da tarefa, recuperação de documentos (RAG) e notas persistentes."),
    ("fa-vial-circle-check", "Avaliação", "Casos de teste para medir se o agente acerta, quanto custa e quanto demora."),
    ("fa-user-shield", "Proteções", "Permissões mínimas, confirmação humana antes de ações irreversíveis e registro de tudo."),
]

REFERENCIAS = [
    ("Mayank Jain, \"15 AI Agents Every Software Engineer Should Build in 2027\", Level Up Coding, 9/12/2026. "
     "Restrito a assinantes; aqui foi usada só a introdução pública.", ARTIGO),
    ("Anthropic, \"Building effective agents\", 19/12/2024. Fluxos versus agentes, padrões e desenho de ferramentas.",
     "https://www.anthropic.com/engineering/building-effective-agents"),
    ("\"What is the Model Context Protocol (MCP)?\", documentação oficial do MCP.",
     "https://modelcontextprotocol.io/docs/getting-started/intro"),
    ("Yao e colegas, \"ReAct: Synergizing Reasoning and Acting in Language Models\", arXiv, 2022.",
     "https://arxiv.org/abs/2210.03629"),
    ("Jimenez e colegas, \"SWE-bench: Can Language Models Resolve Real-World GitHub Issues?\", arXiv, 2023.",
     "https://arxiv.org/abs/2310.06770"),
    ("Cloud Security Alliance, \"The OWASP Top 10 for LLM Applications 2026: what changed and why it matters\", 21/10/2026.",
     "https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters"),
]


def md(texto):
    """Escapa o texto e converte `código`, **negrito** e [texto](url)."""
    t = html.escape(texto, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)",
               lambda m: f'<a href="{html.escape(m.group(2))}" target="_blank" rel="noopener">{m.group(1)}</a>', t)
    return t


def ancora(n):
    return f"agente-{n}"


CSS_GUIA = """
  .guia{--g1:#3b82f6;--g2:#8b5cf6;--g3:#ec4899;--glow:rgb(139 92 246/.18)}
  .barra-leitura{position:fixed;top:var(--header-height);left:0;height:3px;width:0;z-index:999;
    background:linear-gradient(90deg,var(--g1,#3b82f6),var(--g2,#8b5cf6),var(--g3,#ec4899));transition:width .1s linear}
  .guia-hero{position:relative;margin-top:36px;padding:48px 40px 40px;border-radius:28px;overflow:hidden;color:#fff;
    background:radial-gradient(1200px 400px at -10% -20%,rgb(59 130 246/.55),transparent 60%),
      radial-gradient(800px 400px at 110% 0%,rgb(236 72 153/.45),transparent 60%),
      radial-gradient(900px 500px at 50% 130%,rgb(139 92 246/.6),transparent 60%),#0b1120;
    box-shadow:0 30px 60px -20px rgb(15 23 42/.55)}
  .guia-hero::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:.35;
    background-image:linear-gradient(rgb(255 255 255/.06) 1px,transparent 1px),linear-gradient(90deg,rgb(255 255 255/.06) 1px,transparent 1px);
    background-size:32px 32px;mask-image:linear-gradient(180deg,#000,transparent 85%);-webkit-mask-image:linear-gradient(180deg,#000,transparent 85%)}
  .guia-hero > *{position:relative;z-index:1}
  .guia-hero .kicker{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;
    background:rgb(255 255 255/.1);border:1px solid rgb(255 255 255/.2);font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#e0e7ff}
  .guia-hero h1{font-size:clamp(2rem,5vw,3.3rem);line-height:1.08;margin:18px 0 16px;letter-spacing:-.02em;color:#fff}
  .guia-hero h1 .grad{background:linear-gradient(90deg,#93c5fd,#c4b5fd,#f9a8d4);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
  .guia-hero p.sub{font-size:1.15rem;color:#cbd5e1;max-width:680px}
  .chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
  .chip{display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:12px;font-size:.9rem;font-weight:600;
    background:rgb(255 255 255/.08);border:1px solid rgb(255 255 255/.16);color:#e2e8f0;backdrop-filter:blur(6px)}
  .chip i{color:#c4b5fd}
  .credito{margin-top:22px;font-size:.92rem;color:#94a3b8}
  .credito a{color:#c4b5fd}
  .aviso-fontes{display:flex;gap:16px;margin-top:28px;padding:20px 22px;border-radius:18px;background:var(--card);
    border:1px solid var(--border);box-shadow:var(--shadow)}
  .aviso-fontes i{font-size:1.3rem;color:var(--g2);margin-top:4px}
  .aviso-fontes p{color:var(--muted)}
  .aviso-fontes strong{color:var(--ink)}
  .sec-titulo{display:flex;align-items:baseline;gap:12px;margin-bottom:6px}
  .sec-titulo .tag{font-family:'Space Grotesk',sans-serif;font-size:.8rem;font-weight:700;letter-spacing:.1em;
    text-transform:uppercase;color:var(--g2)}
  .tese{font-size:1.1rem;color:var(--ink);max-width:760px}
  .tese q{font-style:italic;color:var(--muted)}
  .ciclo-wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center;margin-top:24px}
  .ciclo{width:100%;max-width:380px;margin:0 auto;display:block}
  .ciclo .anel{fill:none;stroke:url(#gradAnel);stroke-width:3;stroke-dasharray:6 8}
  .ciclo .no circle{fill:var(--card);stroke-width:2.5}
  .ciclo .no text{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:13px;fill:var(--ink)}
  .ciclo .num-no{font-size:15px !important;fill:#fff !important}
  .ciclo .centro{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:18px;fill:var(--ink)}
  .ciclo .centro-sub{font-size:12px;fill:var(--muted)}
  .passos-ciclo{list-style:none;counter-reset:c}
  .passos-ciclo li{counter-increment:c;position:relative;padding:10px 0 10px 48px;border-bottom:1px dashed var(--border)}
  .passos-ciclo li:last-child{border-bottom:none}
  .passos-ciclo li::before{content:counter(c);position:absolute;left:0;top:8px;width:32px;height:32px;border-radius:10px;
    display:grid;place-items:center;font-weight:800;color:#fff;background:linear-gradient(135deg,var(--g1),var(--g2))}
  .nota-mini{margin-top:14px;font-size:.95rem;color:var(--muted)}
  .pecas{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:14px;margin-top:20px}
  .peca{padding:18px;border-radius:16px;background:var(--card);border:1px solid var(--border);box-shadow:var(--shadow)}
  .peca i{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;color:#fff;margin-bottom:10px;
    background:linear-gradient(135deg,var(--g1),var(--g2))}
  .peca h3{font-size:1.05rem}
  .peca p{color:var(--muted);font-size:.95rem}
  .filtros{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
  .filtro{border:1px solid var(--border);background:var(--card);color:var(--ink);padding:8px 16px;border-radius:999px;
    font:600 .9rem 'Inter',sans-serif;cursor:pointer;transition:var(--transition)}
  .filtro:hover{border-color:var(--g2)}
  .filtro[aria-pressed="true"]{background:linear-gradient(135deg,var(--g1),var(--g2));color:#fff;border-color:transparent}
  .mapa{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(200px,100%),1fr));gap:12px;margin-top:14px}
  .mapa a{position:relative;display:flex;flex-direction:column;gap:6px;padding:16px;border-radius:16px;background:var(--card);
    border:1px solid var(--border);color:var(--ink);box-shadow:var(--shadow);transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease}
  .mapa a:hover{text-decoration:none;transform:translateY(-3px);box-shadow:0 14px 30px -12px var(--glow);border-color:var(--g2)}
  .mapa a[hidden]{display:none}
  .mapa .topo{display:flex;align-items:center;justify-content:space-between}
  .mapa .n{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.5rem;line-height:1;
    background:linear-gradient(135deg,var(--g1),var(--g2));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
  .mapa .topo i{color:var(--muted)}
  .mapa strong{font-family:'Space Grotesk',sans-serif;font-size:1rem;line-height:1.25}
  .mapa .padrao{font-size:.82rem;color:var(--muted)}
  .nivel{display:inline-flex;align-self:flex-start;align-items:center;gap:6px;padding:3px 10px;border-radius:999px;font-size:.75rem;font-weight:700}
  .nivel::before{content:"";width:7px;height:7px;border-radius:50%;background:currentColor}
  .nivel.ini{color:#047857;background:rgb(16 185 129/.12)}
  .nivel.int{color:#b45309;background:rgb(245 158 11/.14)}
  .nivel.ava{color:#be185d;background:rgb(236 72 153/.12)}
  [data-theme="dark"] .nivel.ini{color:#6ee7b7}
  [data-theme="dark"] .nivel.int{color:#fcd34d}
  [data-theme="dark"] .nivel.ava{color:#f9a8d4}
  .agente{position:relative;margin-top:28px;padding:28px;border-radius:24px;background:var(--card);border:1px solid var(--border);
    box-shadow:var(--shadow);overflow:hidden}
  .agente::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:linear-gradient(90deg,var(--g1),var(--g2),var(--g3))}
  .agente .marca{position:absolute;right:18px;top:6px;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:6rem;line-height:1;
    color:transparent;-webkit-text-stroke:1.5px var(--border);pointer-events:none;user-select:none}
  .agente .cab{display:flex;gap:16px;align-items:flex-start;position:relative}
  .agente .icone{flex:0 0 auto;width:56px;height:56px;border-radius:16px;display:grid;place-items:center;color:#fff;font-size:1.35rem;
    background:linear-gradient(135deg,var(--g1),var(--g2));box-shadow:0 10px 20px -8px var(--glow)}
  .agente .rot{font-size:.8rem;font-weight:800;letter-spacing:.08em;color:var(--g2);text-transform:uppercase}
  .agente h3{font-size:1.45rem;margin:2px 0 8px;padding-right:70px}
  .agente .meta{display:flex;flex-wrap:wrap;gap:8px}
  .agente .padrao-tag{display:inline-flex;padding:3px 10px;border-radius:999px;font-size:.75rem;font-weight:600;color:var(--muted);border:1px solid var(--border)}
  .agente .faz{margin-top:18px;font-size:1.08rem;color:var(--ink)}
  .duas{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;margin-top:18px}
  .caixa{padding:16px 18px;border-radius:16px;background:var(--bg);border:1px solid var(--border)}
  .caixa h4{display:flex;align-items:center;gap:8px;font-size:.95rem;margin-bottom:6px}
  .caixa h4 i{color:var(--g1)}
  .caixa p{color:var(--muted);font-size:.96rem}
  .caixa code,.agente code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86em;background:var(--code-bg);padding:1px 6px;border-radius:6px;color:var(--ink)}
  .trilha{margin-top:18px}
  .trilha h4{display:flex;align-items:center;gap:8px;font-size:.95rem;margin-bottom:10px}
  .trilha h4 i{color:var(--g2)}
  .trilha ol{list-style:none;counter-reset:p;position:relative;padding-left:0}
  .trilha ol::before{content:"";position:absolute;left:15px;top:10px;bottom:10px;width:2px;background:linear-gradient(var(--g1),var(--g2),var(--g3));opacity:.4}
  .trilha li{counter-increment:p;position:relative;padding:5px 0 5px 46px;color:var(--ink)}
  .trilha li::before{content:counter(p);position:absolute;left:0;top:4px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;
    font-weight:800;font-size:.85rem;background:var(--card);border:2px solid var(--g2);color:var(--g2)}
  .risco{display:flex;gap:12px;margin-top:18px;padding:14px 16px;border-radius:14px;background:rgb(244 63 94/.07);border:1px solid rgb(244 63 94/.25)}
  .risco i{color:#e11d48;margin-top:4px}
  .risco p{color:var(--ink);font-size:.96rem}
  .risco strong{color:#e11d48}
  .topo-link{display:inline-block;margin-top:14px;font-size:.85rem;font-weight:600;color:var(--muted)}
  .roteiro{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(280px,100%),1fr));gap:14px;margin-top:20px;counter-reset:f}
  .fase{counter-increment:f;position:relative;padding:20px 20px 18px;border-radius:18px;background:var(--card);border:1px solid var(--border);box-shadow:var(--shadow)}
  .fase::before{content:"Fase " counter(f);font-size:.75rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--g2)}
  .fase h3{font-size:1.1rem;margin:4px 0 4px}
  .fase .ags{font-weight:700;color:var(--ink);font-size:.92rem}
  .fase p{color:var(--muted);font-size:.93rem}
  .regras{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:14px;margin-top:20px}
  .regra{padding:22px;border-radius:20px;color:#e2e8f0;background:linear-gradient(160deg,#111827,#1e1b4b);border:1px solid rgb(139 92 246/.35)}
  .regra i{font-size:1.4rem;color:#c4b5fd}
  .regra h3{color:#fff;font-size:1.15rem;margin:10px 0 6px}
  .regra p{color:#cbd5e1;font-size:.95rem}
  .saude{margin-top:22px;padding:18px 20px;border-radius:16px;border:1px dashed var(--g2);background:var(--card)}
  .saude p{color:var(--ink)}
  .refs{margin-top:16px;list-style:none;counter-reset:r}
  .refs li{counter-increment:r;position:relative;padding:10px 0 10px 40px;border-bottom:1px solid var(--border);color:var(--muted);font-size:.95rem}
  .refs li::before{content:counter(r);position:absolute;left:0;top:10px;font-family:'Space Grotesk',sans-serif;font-weight:700;color:var(--g2)}
  .refs a{word-break:break-word}
  .obs{margin-top:12px;font-size:.9rem;color:var(--muted)}
  @media(max-width:760px){
    .guia-hero{padding:32px 22px 28px;border-radius:22px}
    .ciclo-wrap,.duas{grid-template-columns:1fr}
    .agente{padding:22px 18px}
    .agente .marca{font-size:4.2rem}
    .agente h3{font-size:1.25rem;padding-right:48px}
  }
  @media(prefers-reduced-motion:reduce){.mapa a,.barra-leitura{transition:none}}
"""


def svg_ciclo():
    import math
    rotulos = ["Objetivo", "Planejar", "Ferramenta", "Observar", "Repetir"]
    cx, cy, r = 190, 190, 130
    nos = []
    for i, rot in enumerate(rotulos):
        a = -math.pi / 2 + i * 2 * math.pi / len(rotulos)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        ty = y + 44 if y > cy + 10 else y - 30
        nos.append(f'''    <g class="no"><circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="url(#gradNo)" stroke="none"/>
      <text class="num-no" x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle">{i + 1}</text>
      <text x="{x:.1f}" y="{ty:.1f}" text-anchor="middle">{rot}</text></g>''')
    return f'''<svg class="ciclo" viewBox="0 0 380 400" role="img" aria-labelledby="cicloTit">
    <title id="cicloTit">Ciclo de um agente: objetivo, planejar, ferramenta, observar e repetir até concluir</title>
    <defs>
      <linearGradient id="gradAnel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset=".5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#ec4899"/></linearGradient>
      <linearGradient id="gradNo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient>
    </defs>
    <circle class="anel" cx="{cx}" cy="{cy}" r="{r}"/>
    <text class="centro" x="{cx}" y="{cy}" text-anchor="middle">Agente</text>
    <text class="centro-sub" x="{cx}" y="{cy + 20}" text-anchor="middle">até cumprir o objetivo</text>
{chr(10).join(nos)}
  </svg>'''


def card_mapa(n, ag):
    icone, nome, padrao, nivel = ag[:4]
    return f'''    <a href="#{ancora(n)}" data-nivel="{NIVEIS[nivel]}">
      <span class="topo"><span class="n">{n:02d}</span><i class="fas {icone}" aria-hidden="true"></i></span>
      <strong>{html.escape(nome)}</strong>
      <span class="padrao">{html.escape(padrao)}</span>
      <span class="nivel {NIVEIS[nivel]}">{nivel}</span>
    </a>'''


def bloco_agente(n, ag):
    icone, nome, padrao, nivel, faz, porque, arq, passos, risco = ag
    lis = "\n".join(f"          <li>{md(p)}</li>" for p in passos)
    return f'''  <article class="agente" id="{ancora(n)}" data-nivel="{NIVEIS[nivel]}">
    <span class="marca" aria-hidden="true">{n:02d}</span>
    <div class="cab">
      <span class="icone"><i class="fas {icone}" aria-hidden="true"></i></span>
      <div>
        <div class="rot">Agente {n}</div>
        <h3>{html.escape(nome)}</h3>
        <div class="meta"><span class="nivel {NIVEIS[nivel]}">{nivel}</span><span class="padrao-tag">{html.escape(padrao)}</span></div>
      </div>
    </div>
    <p class="faz">{md(faz)}</p>
    <div class="duas">
      <div class="caixa"><h4><i class="fas fa-lightbulb" aria-hidden="true"></i> Por que construir</h4><p>{md(porque)}</p></div>
      <div class="caixa"><h4><i class="fas fa-layer-group" aria-hidden="true"></i> Arquitetura e ferramentas</h4><p>{md(arq)}</p></div>
    </div>
    <div class="trilha">
      <h4><i class="fas fa-route" aria-hidden="true"></i> Passos</h4>
      <ol>
{lis}
      </ol>
    </div>
    <div class="risco"><i class="fas fa-triangle-exclamation" aria-hidden="true"></i><p><strong>Riscos e cuidados.</strong> {md(risco)}</p></div>
    <a class="topo-link" href="#mapa">↑ Voltar ao mapa</a>
  </article>'''


JS_GUIA = """<script>
(function(){
  var barra=document.querySelector('.barra-leitura');
  function prog(){var h=document.documentElement;var max=h.scrollHeight-h.clientHeight;
    barra.style.width=(max>0?Math.min(100,h.scrollTop/max*100):0)+'%';}
  window.addEventListener('scroll',prog,{passive:true});prog();
  var botoes=document.querySelectorAll('.filtro');
  botoes.forEach(function(b){b.addEventListener('click',function(){
    var f=b.getAttribute('data-filtro');
    botoes.forEach(function(o){o.setAttribute('aria-pressed',String(o===b));});
    document.querySelectorAll('.mapa a').forEach(function(a){a.hidden=!(f==='todos'||a.getAttribute('data-nivel')===f);});
    if(window.gtag){gtag('event','filtro_guia',{nivel:f});}
  });});
})();
</script>
"""


def pagina():
    g = GUIA
    titulo = g["titulo"]
    og_titulo = f"{titulo} | Serufo"
    mapa = "\n".join(card_mapa(i + 1, a) for i, a in enumerate(AGENTES))
    agentes = "\n".join(bloco_agente(i + 1, a) for i, a in enumerate(AGENTES))
    pecas = "\n".join(f'''    <div class="peca"><i class="fas {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{md(x)}</p></div>'''
                      for ic, t, x in PECAS)
    fases = "\n".join(f'''    <div class="fase"><h3>{t}</h3><div class="ags">Agentes {a}</div><p>{x}</p></div>'''
                      for t, a, x in ROTEIRO)
    regras = "\n".join(f'''    <div class="regra"><i class="fas {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{x}</p></div>'''
                       for ic, t, x in REGRAS)
    refs = "\n".join(f'''    <li>{html.escape(t)} <a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(u.split("//")[1].split("/")[0])}</a></li>'''
                     for t, u in REFERENCIAS)
    contagem = {k: sum(1 for a in AGENTES if a[3] == k) for k in NIVEIS}
    corpo = f"""<div class="barra-leitura" aria-hidden="true"></div>
<main class="guia" style="--cor:#8b5cf6">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-robot" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>15 agentes de IA para <span class="grad">engenheiros de software</span> construírem em 2027</h1>
    <p class="sub">Do pesquisador com citações ao avaliador de agentes: o que cada um faz, por que vale construir,
    como montar e onde estão os riscos.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-layer-group" aria-hidden="true"></i> 15 projetos</span>
      <span class="chip"><i class="fas fa-signal" aria-hidden="true"></i> Do iniciante ao avançado</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de 20 minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {g['publicada']}</span>
    </div>
    <p class="credito">Inspirado no artigo <a href="{ARTIGO}" target="_blank" rel="noopener">“15 AI Agents Every Software
    Engineer Should Build in 2027”</a>, de Mayank Jain, na Level Up Coding.</p>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> O artigo original é restrito a assinantes do Medium, e a parte aberta traz só a
    introdução. A ideia central vem dele; a seleção dos 15 agentes, as arquiteturas e os passos são uma curadoria própria,
    apoiada nas fontes abertas listadas em Referências. Este texto não é uma tradução do artigo.</p>
  </div>

  <section>
    <div class="sec-titulo"><span class="tag">Ponto de partida</span></div>
    <h2>De chatbot a agente</h2>
    <p class="tese">A tese do artigo é que chatbots, chamadas de API e tutoriais de RAG são o ponto de partida, não o de chegada.
    Uma aplicação comum de LLM recebe uma entrada, chama o modelo e devolve uma resposta. Um agente precisa
    <q>understand a goal, decide what to do, interact with external tools</q>, e depois observar o resultado para escolher o passo seguinte.</p>
    <div class="ciclo-wrap">
      {svg_ciclo()}
      <div>
        <ol class="passos-ciclo">
          <li>Receber um objetivo, não só uma pergunta.</li>
          <li>Planejar o próximo passo.</li>
          <li>Escolher e chamar uma ferramenta (busca, código, banco de dados, API).</li>
          <li>Observar o resultado da ferramenta.</li>
          <li>Repetir até cumprir o objetivo ou atingir um limite.</li>
        </ol>
        <p class="nota-mini">Esse ciclo de raciocinar e agir em alternância foi formalizado no método
        <a href="https://arxiv.org/abs/2210.03629" target="_blank" rel="noopener">ReAct</a> (Yao e colegas, 2022).</p>
      </div>
    </div>
  </section>

  <section>
    <div class="sec-titulo"><span class="tag">Antes de começar</span></div>
    <h2>Agente ou fluxo fixo?</h2>
    <p class="serie-desc">A Anthropic, em <a href="https://www.anthropic.com/engineering/building-effective-agents" target="_blank" rel="noopener">Building
    effective agents</a>, separa dois tipos de sistema. Num fluxo de trabalho, o código define o caminho e o modelo executa etapas.
    Num agente, o próprio modelo decide o caminho e as ferramentas. O conselho é começar pela solução mais simples e só
    acrescentar autonomia quando ela melhorar o resultado de forma mensurável.</p>
    <h3 style="margin-top:22px">Peças comuns a todos os projetos</h3>
    <div class="pecas">
{pecas}
    </div>
  </section>

  <section id="mapa">
    <div class="sec-titulo"><span class="tag">Visão geral</span></div>
    <h2>O mapa dos 15 agentes</h2>
    <p class="serie-desc">A ordem vai do mais simples ao mais complexo: os primeiros cabem num fim de semana, os últimos
    reaproveitam as peças dos anteriores. Toque num agente para ir direto a ele.</p>
    <div class="filtros" role="group" aria-label="Filtrar por nível">
      <button type="button" class="filtro" data-filtro="todos" aria-pressed="true">Todos · 15</button>
      <button type="button" class="filtro" data-filtro="ini" aria-pressed="false">Iniciante · {contagem['Iniciante']}</button>
      <button type="button" class="filtro" data-filtro="int" aria-pressed="false">Intermediário · {contagem['Intermediário']}</button>
      <button type="button" class="filtro" data-filtro="ava" aria-pressed="false">Avançado · {contagem['Avançado']}</button>
    </div>
    <div class="mapa">
{mapa}
    </div>
  </section>

  <section>
    <div class="sec-titulo"><span class="tag">Um por um</span></div>
    <h2>Os 15 agentes</h2>
{agentes}
  </section>

  <section>
    <div class="sec-titulo"><span class="tag">Roteiro de estudo</span></div>
    <h2>Em que ordem construir</h2>
    <p class="serie-desc">Construa em ordem e reaproveite as peças: as ferramentas de leitura de código do agente 2 servem
    aos agentes 3, 4, 7 e 8, e o avaliador do agente 15 deve acompanhar todos desde cedo. Cada fase cabe em cerca de duas semanas.</p>
    <div class="roteiro">
{fases}
    </div>
  </section>

  <section>
    <div class="sec-titulo"><span class="tag">Para levar</span></div>
    <h2>Três regras que valem para todos</h2>
    <div class="regras">
{regras}
    </div>
    <div class="saude"><p><strong>Para quem trabalha com saúde:</strong> os mesmos padrões se aplicam, com cuidados extras.
    Use dados anonimizados em todo ambiente de teste, siga a LGPD e mantenha revisão humana obrigatória antes de qualquer
    saída que chegue a pacientes ou a decisões clínicas.</p></div>
  </section>

  <section>
    <div class="sec-titulo"><span class="tag">Fontes</span></div>
    <h2>Referências</h2>
    <ol class="refs">
{refs}
    </ol>
    <p class="obs">Os nomes de ferramentas e frameworks citados (Playwright, Semgrep, LangGraph e outros) são exemplos comuns
    no mercado, não recomendações do artigo original. Consulte a documentação de cada um antes de adotar.</p>
  </section>

  <a class="voltar" href="./">← Voltar para Novidades</a>
{gn.bloco_acompanhe()}
{gs.barra_compartilhar(og_titulo, URL)}
</main>
{JS_GUIA}"""
    return gn.cabecalho(titulo, g["resumo"], PAGINA, og_titulo, g["resumo"], og_img=OG_IMG, og_alt=OG_ALT,
                        css_extra=CSS_GUIA) + corpo + gn.RODAPE


def gerar_og():
    """Imagem de prévia 1200x630 com degradê, no estilo da seção Novidades."""
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (11, 17, 32))
    px = img.load()
    for yy in range(H):
        for xx in range(W):
            t = xx / W
            r = int(11 + 40 * (1 - t) * (1 - yy / H) + 60 * t * (yy / H))
            g = int(17 + 20 * (1 - t) * (1 - yy / H))
            b = int(32 + 90 * (1 - t) * (1 - yy / H) + 80 * t * (yy / H))
            px[xx, yy] = (min(r, 255), min(g, 255), min(b, 255))
    d = ImageDraw.Draw(img)
    for i in range(W):
        t = i / W
        cor = (int(59 + (236 - 59) * t), int(130 + (72 - 130) * t), int(246 + (153 - 246) * t))
        d.line([(i, 0), (i, 12)], fill=cor)
        d.line([(i, H - 12), (i, H)], fill=cor)
    x = 64
    d.text((x, 64), "GUIA  •  NOVIDADES", font=ImageFont.truetype(fb, 28), fill=(196, 181, 253))
    d.text((x, 118), "15 agentes de IA", font=ImageFont.truetype(fb, 84), fill=(255, 255, 255))
    d.text((x, 214), "para engenheiros de software", font=ImageFont.truetype(fb, 52), fill=(255, 255, 255))
    d.text((x, 280), "construírem em 2027", font=ImageFont.truetype(fb, 52), fill=(249, 168, 212))
    y = 376
    for linha in ["O que cada um faz, como construir", "e onde estão os riscos."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 34), fill=(203, 213, 225))
        y += 46
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(196, 181, 253))
    # grade de 15 quadradinhos à direita
    for i in range(15):
        cx, cy = 880 + (i % 5) * 56, 372 + (i // 5) * 56
        t = i / 14
        cor = (int(59 + (236 - 59) * t), int(130 + (72 - 130) * t), int(246 + (153 - 246) * t))
        d.rounded_rectangle([cx, cy, cx + 44, cy + 44], radius=11, fill=cor)
        num = f"{i + 1}"
        f = ImageFont.truetype(fb, 18)
        w = d.textlength(num, font=f)
        d.text((cx + 22 - w / 2, cy + 11), num, font=f, fill=(255, 255, 255))
    p = os.path.join(BASE, "assets", "og", "guia-15-agentes.jpg")
    img.save(p, quality=84, optimize=True)
    return p


def main():
    caminho = os.path.join(BASE, "novidades", PAGINA)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(pagina())
    for c in (caminho, gerar_og()):
        print(f"{os.path.getsize(c) / 1024:8.0f} KB  {os.path.relpath(c, BASE)}")


if __name__ == "__main__":
    main()
