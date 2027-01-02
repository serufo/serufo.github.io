#!/usr/bin/env python3
"""Gera a página Séries (~/workspace/site-serufo/series/) a partir dos slides publicados.

Formato: series/index.html organiza as séries em ABAS POR TEMA (ver TEMAS);
cada série tem sua página (series/<slug>.html) com um carrossel horizontal
deslizável por episódio (swipe no celular, arrastar/setas no desktop) —
episódio não abre página própria.
Imagens embutidas como data URI WebP (o push ao GitHub só aceita texto UTF-8).
Para adicionar um episódio novo: inclua-o na lista SERIES abaixo e rode de novo.
A aba de cada série vem de TEMAS (slug -> tema); série nova: adicione o slug
em TEMAS. Quando uma série de FUTURAS estrear, mova-a para SERIES com os
episódios publicados e deixe os restantes em PROXIMOS — a aba continua a mesma.
"""
import base64, html, io, json, os
from urllib.parse import quote
from datetime import date, timedelta
from PIL import Image

from aplicar_tema import aplicar as _aplicar_tema
from aplicar_captura import aplicar as _aplicar_captura
from guias_series import GUIAS

def _tema(html):
    # Tema verde do site (claro verde, escuro azul, terminal).
    # e liga o formulário do resumo semanal ao destino único (assets/captura.js).
    return _aplicar_captura(_aplicar_tema(html)[0])[0]

INSTA = os.path.expanduser("~/workspace/instagram")
OUT = os.path.expanduser("~/workspace/site-serufo/series")
HORARIOS = {"medir-ia-na-documentacao": "17h", "primeira-tarefa-de-ia-na-clinica": "17h", "ia-agentica-na-empresa": "17h", "ia-de-confianca": "17h", "engenharia-em-profundidade": "11h", "novos-cargos-da-ia": "14h", "antes-de-assinar": "17h", "ia-que-da-resultado": "12h30", "tfm-gradient-boosting": "11h"}

# (slug, nome, cor de destaque, descrição, [(nº, título, pasta dos slides, data)])
SERIES = [
    ("engenharia-de-contexto", "Engenharia de Contexto", "#00c8b4",
     "Como configurar o contexto para a IA responder bem na prática clínica e científica.",
     [(1, "IA na saúde vai além do chatbot", "serie-engenharia-contexto/carrossel-1", "dez/2026"),
      (2, "A máquina não lê palavras, lê vetores", "serie-engenharia-contexto/carrossel-2", "dez/2026"),
      (3, "Prompt não é pedido, é configuração", "serie-engenharia-contexto/carrossel-3", "dez/2026"),
      (4, "Auto-atenção: o coração da IA", "serie-engenharia-contexto/carrossel-4", "dez/2026"),
      (5, "Ancoragem de escopo — e a armadilha do \"não\"", "serie-engenharia-contexto/carrossel-5", "dez/2026"),
      (6, "Otimismo tóxico e raciocínio linear", "serie-engenharia-contexto/carrossel-6", "dez/2026"),
      (7, "O prompt arquitetônico na prática clínica", "serie-engenharia-contexto/carrossel-7", "dez/2026")]),
    ("ia-com-responsabilidade", "IA com Responsabilidade", "#00b8a9",
     "Guias práticos para usar IA sem atalhos perigosos: pesquisa, saúde, checagem e autoria.",
     [(1, "IA na pesquisa: use com responsabilidade", "serie-ia-responsavel/carrossel-1", "dez/2026"),
      (2, "IA na saúde: use com responsabilidade", "serie-ia-responsavel/carrossel-2", "dez/2026"),
      (3, "Checagem de fatos: não acredite em tudo", "serie-ia-responsavel/carrossel-3", "dez/2026"),
      (4, "Ética e autoria: quem assina é você", "serie-ia-responsavel/carrossel-4", "dez/2026")]),
    ("do-modelo-ao-agente", "Do modelo ao agente", "#f5c518",
     "Os 12 conceitos que levam do modelo de linguagem ao agente de IA, um por episódio.",
     [(1, "LLM: o cérebro que prevê", "serie-agentes-conceitos/carrossel-1", "dez/2026"),
      (2, "Tokens: a unidade de leitura", "serie-agentes-conceitos/carrossel-2", "dez/2026"),
      (3, "Janela de contexto", "serie-agentes-conceitos/carrossel-3", "dez/2026"),
      (4, "Embeddings", "serie-agentes-conceitos/carrossel-4", "dez/2026"),
      (5, "Banco vetorial", "serie-agentes-conceitos/carrossel-5", "dez/2026"),
      (6, "RAG", "serie-agentes-conceitos/carrossel-6", "dez/2026"),
      (7, "Function calling", "serie-agentes-conceitos/carrossel-7", "dez/2026"),
      (8, "Ciclo agêntico", "serie-agentes-conceitos/carrossel-8", "dez/2026"),
      (9, "MCP", "serie-agentes-conceitos/carrossel-9", "dez/2026"),
      (10, "Evals", "serie-agentes-conceitos/carrossel-10", "dez/2026"),
      (11, "Guardrails", "serie-agentes-conceitos/carrossel-11", "dez/2026"),
      (12, "Prompt caching", "serie-agentes-conceitos/carrossel-12", "dez/2026")]),
    ("engenharia-em-profundidade", "Engenharia em profundidade", "#22d3ee",
     "A série técnica, para quem busca novidade: MCP e as ferramentas dos agentes, "
     "estratégias de implantação (blue-green, canary, rolling), os padrões de sistemas "
     "distribuídos e, no fechamento, como avaliar um agente de IA por dentro. Um episódio "
     "por dia às 11h, carrossel e vídeo, destrinchando cada tema com exemplo e armadilhas.",
     [(1, "MCP: ferramentas para agentes", "serie-engenharia-profundidade/episodio-01", "dez/2026"),
      (2, "MCP: navegador e web", "serie-engenharia-profundidade/episodio-02", "dez/2026"),
      (3, "MCP: código e arquivos", "serie-engenharia-profundidade/episodio-03", "dez/2026"),
      (4, "MCP: documentos e design", "serie-engenharia-profundidade/episodio-04", "dez/2026"),
      (5, "MCP: produção e dados", "serie-engenharia-profundidade/episodio-05", "dez/2026"),
      (6, "Blue-Green: deploy sem downtime", "serie-engenharia-profundidade/episodio-06", "dez/2026"),
      (7, "Canary: testar em produção, com rede", "serie-engenharia-profundidade/episodio-07", "dez/2026"),
      (8, "Rolling: trocar o avião em voo", "serie-engenharia-profundidade/episodio-08", "dez/2026"),
      (9, "Blue-green, canary ou rolling?", "serie-engenharia-profundidade/episodio-09", "dez/2026"),
      (10, "Replicação e sharding", "serie-engenharia-profundidade/episodio-10", "dez/2026"),
      (11, "Hash consistente", "serie-engenharia-profundidade/episodio-11", "dez/2026"),
      (12, "PubSub: publicar e assinar", "serie-engenharia-profundidade/episodio-12", "dez/2026"),
      (13, "Circuit breaker e retry com backoff", "serie-engenharia-profundidade/episodio-13", "dez/2026"),
      (14, "Eleição de líder e quórum", "serie-engenharia-profundidade/episodio-14", "dez/2026"),
      (15, "Saga: transações sem 2PC", "serie-engenharia-profundidade/episodio-15", "dez/2026"),
      (16, "Git revert e o conflito", "serie-engenharia-profundidade/episodio-16", "dez/2026")]),
    ("novos-cargos-da-ia", "Novos cargos da IA", "#f59e0b",
     "A IA não está só eliminando tarefas: está criando cargos. Chief AI Officer, engenheiro "
     "de prompt, de contexto, de avaliações, gestores de agentes e de governança — quem são, "
     "o que fazem e por que as empresas estão contratando. Série diária às 14h, a partir de "
     "reportagem da Exame, com crédito à fonte.",
     [(1, "Cargos nascem, não só somem", "serie-novos-cargos-ia/episodio-01", "dez/2026"),
      (2, "Chief AI Officer: 76% já têm", "serie-novos-cargos-ia/episodio-02", "dez/2026"),
      (3, "CAIO, CIO, CTO ou Head of AI?", "serie-novos-cargos-ia/episodio-03", "dez/2026"),
      (4, "O modelo operacional vai mudar", "serie-novos-cargos-ia/episodio-04", "dez/2026"),
      (5, "Descentralizar a IA: gerentes de linha", "serie-novos-cargos-ia/episodio-05", "dez/2026"),
      (6, "Engenheiro de Prompt: do pedido ao workflow", "serie-novos-cargos-ia/episodio-06", "dez/2026"),
      (7, "Guardrails: limites da IA", "serie-novos-cargos-ia/episodio-07", "dez/2026"),
      (8, "Engenharia de Contexto", "serie-novos-cargos-ia/episodio-08", "dez/2026"),
      (9, "Tokens: a conta da IA", "serie-novos-cargos-ia/episodio-09", "dez/2026"),
      (10, "Engenheiro de AI Evals", "serie-novos-cargos-ia/episodio-10", "dez/2026"),
      (11, "Forward Deployed Engineer", "serie-novos-cargos-ia/episodio-11", "dez/2026"),
      (12, "Agentes de IA no organograma", "serie-novos-cargos-ia/episodio-12", "dez/2026"),
      (13, "AI Workforce Manager", "serie-novos-cargos-ia/episodio-13", "dez/2026"),
      (14, "Agent Operations e AI Agent Specialist", "serie-novos-cargos-ia/episodio-14", "dez/2026"),
      (15, "Permissões, indicadores e custo dos agentes", "serie-novos-cargos-ia/episodio-15", "dez/2026"),
      (16, "Incidentes de IA: os 36%", "serie-novos-cargos-ia/episodio-16", "dez/2026"),
      (17, "Agentes não autorizados: o risco invisível", "serie-novos-cargos-ia/episodio-17", "jan/2027"),
      (18, "Governança: quem vigia a IA", "serie-novos-cargos-ia/episodio-18", "jan/2027")]),
    ("antes-de-assinar", "Antes de assinar: IA na clínica com checklist", "#0d7a5f",
     "Para profissionais de saúde que usam IA na clínica: um checklist de validação por tipo "
     "de uso — o que nunca colar no chat, como conferir transcrição de exames, documento "
     "clínico, material educativo e apoio à decisão antes de assinar. Base no material do "
     "curso “Introdução à Inteligência Artificial aplicada à saúde” da Fiocruz, com crédito "
     "à fonte. Um episódio por dia às 17h, carrossel e vídeo.",
     [(1, "Passo zero eliminatório: o que nunca colar no chat", "serie-antes-de-assinar/episodio-01", "dez/2026"),
      (2, "Identificação indireta: idade, zona e condição rara", "serie-antes-de-assinar/episodio-02", "dez/2026"),
      (3, "Foto de laudo: tarja não basta", "serie-antes-de-assinar/episodio-03", "dez/2026"),
      (4, "Por onde começar a conferência: o maior dano primeiro", "serie-antes-de-assinar/episodio-04", "dez/2026"),
      (5, "Transcrição de exames: item a item contra o laudo", "serie-antes-de-assinar/episodio-05", "dez/2026"),
      (6, "Documento clínico: o que faltou importa mais", "serie-antes-de-assinar/episodio-06", "dez/2026"),
      (7, "Material educativo: dose e sinal de alerta conferidos na fonte", "serie-antes-de-assinar/episodio-07", "dez/2026"),
      (8, "Apoio à decisão: afaste a hipótese grave", "serie-antes-de-assinar/episodio-08", "dez/2026")]),
    ("medir-ia-na-documentacao", "Como medir se a IA realmente reduz o tempo de documentação sem aumentar erros ou carga de trabalho?", "#0f9488",
     "Como saber se a IA realmente economiza tempo na documentação clínica sem aumentar erros ou cansaço: o desenho do estudo, a conta do tempo líquido, a auditoria da nota, a carga de trabalho, os critérios para parar e um painel mínimo. Com fontes conferidas. Um episódio por dia às 17h, carrossel e vídeo.",
     [
      (1, "A IA economizou tempo? Depende do que você mede", "serie-medir-ia-na-documentacao/episodio-01", "fev/2027"),
      (2, "Comparar do jeito certo: o desenho do estudo", "serie-medir-ia-na-documentacao/episodio-02", "fev/2027"),
      (3, "Tempo líquido, não tempo no prontuário", "serie-medir-ia-na-documentacao/episodio-03", "fev/2027"),
      (4, "Seis medidas objetivas de tempo", "serie-medir-ia-na-documentacao/episodio-04", "fev/2027"),
      (5, "O que os estudos mostram sobre o tempo", "serie-medir-ia-na-documentacao/episodio-05", "fev/2027"),
      (6, "Auditar a qualidade e a segurança da nota", "serie-medir-ia-na-documentacao/episodio-06", "fev/2027"),
      (7, "Eficiência sem segurança não basta", "serie-medir-ia-na-documentacao/episodio-07", "fev/2027"),
      (8, "A carga de trabalho que sobra", "serie-medir-ia-na-documentacao/episodio-08", "fev/2027"),
      (9, "Critérios de sucesso e de suspensão, antes de começar", "serie-medir-ia-na-documentacao/episodio-09", "fev/2027"),
      (10, "O painel mínimo e o próximo passo", "serie-medir-ia-na-documentacao/episodio-10", "fev/2027")]),
    ("primeira-tarefa-de-ia-na-clinica", "Como escolher uma tarefa clínica de baixo risco para iniciar a implantação de IA?", "#0f9488",
     "Por onde começar a usar IA na clínica com segurança: cinco critérios para escolher uma primeira tarefa de baixo risco, bons exemplos, o que deixar para depois, o que validar antes de implantar e um roteiro até o piloto. Com fontes conferidas. Um episódio por dia às 17h, carrossel e vídeo.",
     [
      (1, "IA na clínica é apoio, não substituta", "serie-primeira-tarefa-de-ia-na-clinica/episodio-01", "jan/2027"),
      (2, "Onde a IA já ajuda, e o que a evidência ainda não mostra", "serie-primeira-tarefa-de-ia-na-clinica/episodio-02", "jan/2027"),
      (3, "A primeira tarefa: delimitada, verificável e reversível", "serie-primeira-tarefa-de-ia-na-clinica/episodio-03", "jan/2027"),
      (4, "Critério 1: baixo potencial de dano direto", "serie-primeira-tarefa-de-ia-na-clinica/episodio-04", "jan/2027"),
      (5, "Critério 2: conferir rápido, direto na fonte", "serie-primeira-tarefa-de-ia-na-clinica/episodio-05", "jan/2027"),
      (6, "Critério 3: sem autonomia operacional", "serie-primeira-tarefa-de-ia-na-clinica/episodio-06", "jan/2027"),
      (7, "Critério 4: escopo e população por escrito", "serie-primeira-tarefa-de-ia-na-clinica/episodio-07", "fev/2027"),
      (8, "Critério 5: benefício mensurável e fluxo que encaixa", "serie-primeira-tarefa-de-ia-na-clinica/episodio-08", "fev/2027"),
      (9, "Bons primeiros exemplos, e o que fica para depois", "serie-primeira-tarefa-de-ia-na-clinica/episodio-09", "fev/2027"),
      (10, "Antes de implantar: uso pretendido e validação local", "serie-primeira-tarefa-de-ia-na-clinica/episodio-10", "fev/2027"),
      (11, "Integrar, monitorar e governar", "serie-primeira-tarefa-de-ia-na-clinica/episodio-11", "fev/2027"),
      (12, "Um fluxo, validação silenciosa e critério para parar", "serie-primeira-tarefa-de-ia-na-clinica/episodio-12", "fev/2027")]),
    ("ia-que-da-resultado", "IA que dá resultado", "#84cc16",
     "Inovação e empreendedorismo para gestores e empresários, sem complicação e com método: "
     "como transformar IA em resultado de verdade, começando pela dor — não pela tecnologia. "
     "Um episódio por dia às 12h30, carrossel e vídeo.",
     [(1, "Processo para gerar resultado", "serie-ia-que-da-resultado/episodio-01", "dez/2026"),
      (2, "Tutorial: o processo numa clínica real", "serie-ia-que-da-resultado/episodio-02", "dez/2026"),
      (3, "IA de escala empresarial: 6 características", "serie-ia-que-da-resultado/episodio-03-identidade2", "dez/2026"),
      (4, "Tutorial: 14 casos de uso de IA nos negócios", "serie-ia-que-da-resultado/episodio-04-identidade3", "dez/2026"),
      (5, "Tutorial: 7 benefícios da IA empresarial", "serie-ia-que-da-resultado/episodio-beneficios-ia-empresarial", "dez/2026"),
      (6, "O que é IA empresarial", "serie-ia-que-da-resultado/episodio-ibm-01-o-que-e", "dez/2026"),
      (7, "Por que a IA empresarial importa agora", "serie-ia-que-da-resultado/episodio-ibm-02-por-que-importa", "dez/2026"),
      (8, "Ferramentas da IA empresarial", "serie-ia-que-da-resultado/episodio-ibm-03-ferramentas", "dez/2026"),
      (9, "Como implementar: 10 componentes", "serie-ia-que-da-resultado/episodio-ibm-04-implementacao", "dez/2026"),
      (10, "Desafios da IA empresarial", "serie-ia-que-da-resultado/episodio-ibm-05-desafios", "dez/2026"),
      (11, "Compliance: sua empresa se preocupa com o segredo industrial?", "serie-ia-que-da-resultado/episodio-11", "dez/2026"),
      (12, "Comprar IA não treina ninguém", "serie-ia-que-da-resultado/episodio-12", "dez/2026"),
      (13, "81% das PMEs já usam IA. O gargalo agora é gente", "serie-ia-que-da-resultado/episodio-pme-gargalo-gente", "dez/2026"),
      (14, "IA para tudo é canhão para matar passarinho", "serie-ia-que-da-resultado/episodio-14", "dez/2026"),
      (15, "Piloto de IA em 30 dias: sem demo eterna", "serie-ia-que-da-resultado/episodio-15", "dez/2026"),
      (16, "O custo de não fazer nada também entra na conta", "serie-ia-que-da-resultado/episodio-16", "jan/2027"),
      (17, "Dados da empresa: IA boa não conserta cadastro ruim", "serie-ia-que-da-resultado/episodio-17", "jan/2027")]),
    ("o-que-a-ia-aprende-com-os-dados", "O que a IA aprende com os dados", "#f97316",
     "Baseada na palestra de Serufo no XI Encontro PPG-IMT da UFMG, esta série mostra "
     "o que acontece quando a IA aprende com dados imperfeitos: viés, atalhos estatísticos "
     "e os erros silenciosos que chegam à clínica. São 10 episódios para quem quer usar IA "
     "na saúde sem cair nas armadilhas dos próprios dados. Um episódio por dia às 8h.",
     [(1, "A IA não enxerga o paciente", "serie-ia-dados/carrossel-1", "dez/2026"),
      (2, "Padrão não é causa", "serie-ia-dados/carrossel-2", "dez/2026"),
      (3, "O mesmo sintoma, outro país", "serie-ia-dados/carrossel-3", "dez/2026"),
      (4, "Dado limpo também falha", "serie-ia-dados/carrossel-4", "dez/2026"),
      (5, "Dataset shift", "serie-ia-dados/carrossel-5", "dez/2026"),
      (6, "Testar só \u201cem casa\u201d", "serie-ia-dados/carrossel-6", "dez/2026"),
      (7, "O silêncio dos dados faltantes", "serie-ia-dados/carrossel-7", "dez/2026"),
      (8, "Imputar sem pensar cria pacientes fictícios", "serie-ia-dados/carrossel-8", "dez/2026"),
      (9, "Relógios vs. nuvens", "serie-ia-dados/carrossel-9", "dez/2026"),
      (10, "Governar a incerteza", "serie-ia-dados/carrossel-10", "dez/2026")]),
    ("avulsos", "Avulsos", "#be3c28",
     "Carrosséis únicos, fora das séries.",
     [(1, "IA no atendimento público: por onde começar", "carrossel-atendimento-publico", "dez/2026"),
      (2, "IA na pós-graduação agora tem regra (Portaria CAPES 494/2026)", "episodio-capes-portaria-494", "dez/2026"),
      (3, "Como a IA pode nos tornar médicos mais humanos?", "avulso-medicos-mais-humanos", "dez/2026")]),
    ("ia-de-confianca", "IA de confiança", "#f59e0b",
     "Por que a IA é uma transformação contínua e o que a torna confiável: propósito claro, "
     "dados de qualidade, o garimpo e a proveniência dos dados, IA agêntica com governança "
     "na saúde, LGPD, o plano brasileiro e quem responde pelo resultado. Estreia nas redes "
     "em 16/01/2027, um episódio por dia às 17h, carrossel e vídeo — os 10 episódios já "
     "estão aqui para ler, com o guia completo em Novidades.",
     [(1, 'Não é hype: a IA é uma transformação contínua', "serie-ia-de-confianca/episodio-01", "jan/2027"),
      (2, 'Propósito antes do modelo', "serie-ia-de-confianca/episodio-02", "jan/2027"),
      (3, 'Lixo trabalhado: dado ruim, resposta bonita', "serie-ia-de-confianca/episodio-03", "jan/2027"),
      (4, 'Garimpo: a pepita em trilhões de documentos', "serie-ia-de-confianca/episodio-04", "jan/2027"),
      (5, 'De onde veio esse dado?', "serie-ia-de-confianca/episodio-05", "jan/2027"),
      (6, 'Além do chatbot e do RPA: IA agêntica com governança', "serie-ia-de-confianca/episodio-06", "jan/2027"),
      (7, '"Até 30%": como conferir uma promessa', "serie-ia-de-confianca/episodio-07", "jan/2027"),
      (8, 'O plano brasileiro e o Centro de Transparência Algorítmica', "serie-ia-de-confianca/episodio-08", "jan/2027"),
      (9, 'LGPD e segurança no dia a dia', "serie-ia-de-confianca/episodio-09", "jan/2027"),
      (10, 'Quem responde?', "serie-ia-de-confianca/episodio-10", "jan/2027")]),
    ("ia-agentica-na-empresa", "IA Agêntica na Empresa", "#d4a437",
     "Inteligência artificial agêntica aplicada à transformação empresarial, para executivos "
     "e gestores: fundamentos da IA generativa e agêntica, arquiteturas e casos de uso, "
     "resultados em fluxos de trabalho e engajamento de clientes, integração com nuvem, APIs "
     "e plataformas, avaliação de fornecedores, agentes em etapas, governança e um roteiro "
     "estratégico com plano de adoção acionável. Um episódio por dia às 17h, carrossel e vídeo.",
     [(1, "IA generativa × agêntica: o que muda", "serie-ia-agentica-empresa/episodio-01", "dez/2026"),
      (2, "Arquiteturas de agentes e casos de uso", "serie-ia-agentica-empresa/episodio-02", "dez/2026"),
      (3, "IA nos fluxos de trabalho: onde o resultado aparece", "serie-ia-agentica-empresa/episodio-03", "dez/2026"),
      (4, "Engajamento de clientes com agentes", "serie-ia-agentica-empresa/episodio-04", "dez/2026"),
      (5, "Integração: nuvem, APIs e plataformas empresariais", "serie-ia-agentica-empresa/episodio-05", "dez/2026"),
      (6, "Dados e sistemas legados no ecossistema digital", "serie-ia-agentica-empresa/episodio-06", "dez/2026"),
      (7, "Avaliar plataformas: ajuste estratégico", "serie-ia-agentica-empresa/episodio-07", "dez/2026"),
      (8, "Capacidades e risco: como comparar fornecedores", "serie-ia-agentica-empresa/episodio-08", "dez/2026"),
      (9, "Agentes em etapas: desenhar o fluxo", "serie-ia-agentica-empresa/episodio-09", "dez/2026"),
      (10, "Automação com supervisão humana", "serie-ia-agentica-empresa/episodio-10", "jan/2027")]),
    ("revisao-completa-em-ia", "Revisão Completa em IA", "#8b5cf6",
     "Um mapa completo da inteligência artificial, dos fundamentos clássicos à fronteira: "
     "busca, conhecimento, aprendizado de máquina, redes neurais, IA generativa, explicabilidade "
     "e ética. Cada episódio segue o mesmo roteiro — Conceito, Como Usar e Validação — para você "
     "revisar a área inteira em 10 dias. Um episódio por dia às 8h.",
     [(1, "Algoritmos de Busca — BFS, DFS e A*", "serie-revisao-ia/carrossel-1", "dez/2026"),
      (2, "Representação do Conhecimento e Raciocínio Lógico", "serie-revisao-ia/carrossel-2", "dez/2026"),
      (3, "Aprendizado Supervisionado — regressão e classificação", "serie-revisao-ia/carrossel-3", "dez/2026"),
      (4, "Aprendizado Não Supervisionado — clusterização, PCA e anomalias", "serie-revisao-ia/carrossel-4", "dez/2026"),
      (5, "Aprendizado por Reforço — agente, recompensa, DQN e PPO", "serie-revisao-ia/carrossel-5", "dez/2026"),
       (6, "CNNs — visão computacional e transfer learning", "serie-revisao-ia/carrossel-6", "jan/2027")]),
    ("tfm-gradient-boosting", "TFM × Gradient Boosting", "#a8e63c",
     "Tabular Foundation Models (TabPFN, TabICL) já substituem o gradient boosting "
     "(XGBoost, CatBoost)? A série técnica compara os dois regimes: dados pequenos e "
     "escassos, como estudos clínicos, onde o TFM entrega baseline forte sem tuning; e "
     "dados grandes, latência de tempo real e CPU, onde o GBM ainda reina. Licença, "
     "hardware e restrições monotônicas entram na conta, com checklist final de escolha. "
     "Um episódio por dia às 11h, carrossel e vídeo.",
     [(1, "TFMs já substituem o gradient boosting?", "serie-tfm-gradient-boosting/episodio-01", "dez/2026"),
      (2, "O que é um Tabular Foundation Model", "serie-tfm-gradient-boosting/episodio-02", "jan/2027"),
      (3, "Como o GBM aprende", "serie-tfm-gradient-boosting/episodio-03", "jan/2027")]),
]

# Próximos episódios de séries já em publicação: slug -> [(nº, título, data dd/mm/aaaa)]
# Quando um episódio publicar, mova-o para SERIES (com a pasta dos slides).
PROXIMOS = {
    "ia-que-da-resultado": [
        (18, "Comprar ou construir IA? Comece pelo processo", "03/01/2027"),
        (19, "Métrica antes do modelo", "04/01/2027"),
        (20, "Projeto de IA sem dono vira órfão", "05/01/2027"),
        (21, "IA no atendimento: rápido, mas com saída para humano", "06/01/2027"),
    ],
    "tfm-gradient-boosting": [
        (4, "Dados pequenos: onde o TFM brilha", "03/01/2027"),
        (5, "Dados grandes e latência: onde o GBM reina", "04/01/2027"),
        (6, "Tuning × baseline imediato", "05/01/2027"),
        (7, "Licença, CPU/GPU e restrições", "06/01/2027"),
        (8, "Guia de escolha: checklist final", "07/01/2027"),
    ],
    "revisao-completa-em-ia": [
        (7, "RNNs e Transformers — sequências, atenção, BERT e GPT", "02/01/2027"),
        (8, "IA Generativa — GANs, VAEs, difusão e FID", "03/01/2027"),
        (9, "IA Explicável (XAI) — LIME, SHAP e Grad-CAM", "04/01/2027"),
        (10, "Ética e Segurança em IA — viés, privacidade e ataques adversariais", "05/01/2027"),
    ],
    "ia-agentica-na-empresa": [
        (11, "Governança e conformidade", "02/01/2027"),
        (12, "Implantação ética na prática", "03/01/2027"),
        (13, "Roteiro estratégico de IA", "04/01/2027"),
        (14, "Plano acionável: apresentação executiva", "05/01/2027"),
    ],
    "novos-cargos-da-ia": [
        (19, "Comitês de ética: quem decide?", "03/01/2027"),
        (20, "Cargo ou competência transversal?", "04/01/2027"),
    ],
    "engenharia-em-profundidade": [
        (17, "Avaliar um agente: o eval harness", "01/01/2027"),
    ],
}

# Nota exibida no topo da página de uma série já publicada
NOTAS = {
    "medir-ia-na-documentacao":
        "Esta série estreia nas <strong>redes sociais</strong> de <strong>07 a 16/02/2027</strong>, um episódio por dia às 17h, carrossel e vídeo. Os 10 episódios já estão aqui para ler, com o <a href=\"#roteiro\">roteiro em um fluxo</a>, o painel mínimo e as <a href=\"#fontes\">fontes</a>.",
    "primeira-tarefa-de-ia-na-clinica":
        "Esta série estreia nas <strong>redes sociais</strong> de <strong>26/01 a 06/02/2027</strong>, um episódio por dia às 17h, carrossel e vídeo. Os 12 episódios já estão aqui para ler, com o <a href=\"#roteiro\">roteiro em um fluxo</a> e as <a href=\"#fontes\">fontes</a>.",
    "antes-de-assinar":
        "Série completa: os <strong>8 episódios</strong> estão publicados aqui, com carrossel e texto. "
        "As 8 regras também cabem num <a href=\"#guia\">guia de duas páginas</a>, para baixar e levar para a equipe.",
    "ia-de-confianca":
        "Esta série estreia nas <strong>redes sociais</strong> de <strong>16 a 25/01/2027</strong>, "
        "um episódio por dia às 17h, carrossel e vídeo. Enquanto isso, os 10 episódios já estão "
        "aqui para ler, com o texto completo e as fontes no guia "
        "<a href=\"../novidades/ia-dados-e-confianca.html\">IA, dados e confiança</a>, em Novidades.",
    "do-modelo-ao-agente":
        "Esta série chega ao <strong>Instagram</strong> de <strong>26/01 a 06/02/2027</strong>, "
        "um episódio por dia às 8h. Enquanto isso, os 12 episódios já estão aqui para ler "
        "e também no Facebook, no Threads e no LinkedIn.",
}

# Abas por tema da página Séries: (id, nome da aba, descrição curta)
TEMAS = [
    ("saude-dados", "IA na saúde e dados",
     "IA aplicada à saúde, aos dados e ao contexto clínico — com responsabilidade."),
    ("empresarial", "IA empresarial",
     "Inovação e empreendedorismo para gestores e empresários: IA que gera resultado, do problema ao retorno."),
    ("engenharia", "Engenharia de IA",
     "A parte técnica: agentes, ferramentas, implantação e sistemas distribuídos."),
    ("carreira", "Carreira e governança",
     "Os novos cargos, a governança e as regras do jogo para quem trabalha com IA."),
    ("fundamentos", "Fundamentos",
     "A base conceitual da inteligência artificial, revisada do início à fronteira."),
]
# slug da série -> id do tema (aba). Série nova entra aqui.
TEMA_DA_SERIE = {
    "engenharia-de-contexto": "saude-dados",
    "ia-com-responsabilidade": "saude-dados",
    "o-que-a-ia-aprende-com-os-dados": "saude-dados",
    "antes-de-assinar": "saude-dados",
    "medir-ia-na-documentacao": "saude-dados",
    "primeira-tarefa-de-ia-na-clinica": "saude-dados",
    "ia-que-da-resultado": "empresarial",
    "ia-responsavel-pesquisa-clinica": "saude-dados",
    "avulsos": "saude-dados",
    "engenharia-em-profundidade": "engenharia",
    "engenharia-de-agentes": "engenharia",
    "do-modelo-ao-agente": "engenharia",
    "tfm-gradient-boosting": "engenharia",
    "novos-cargos-da-ia": "carreira",
    "ia-agentica-na-empresa": "carreira",
    "playbook-de-ia": "carreira",
    "xai-2026": "carreira",
    "alem-do-prompt": "engenharia",
    "ia-de-confianca": "carreira",
    "revisao-completa-em-ia": "fundamentos",
}
# Capa (slide 1 do ep. 1) para o card de série futura, quando já produzida
CAPA_FUTURA = {
    "engenharia-em-profundidade": "serie-engenharia-profundidade/episodio-01",
    "novos-cargos-da-ia": "serie-novos-cargos-ia/episodio-01",
    "antes-de-assinar": "serie-antes-de-assinar/episodio-01",
    "ia-agentica-na-empresa": "serie-ia-agentica-empresa/episodio-01",
    "tfm-gradient-boosting": "serie-tfm-gradient-boosting/episodio-01",
    "ia-responsavel-pesquisa-clinica": "serie-ia-responsavel-pesquisa-clinica/episodio-01",
    "xai-2026": "serie-xai-2026/episodio-01",
    "alem-do-prompt": "serie-alem-do-prompt/episodio-01",
}

# Séries futuras (vitrine de expectativa): página própria com proposta, período e
# lista de episódios com datas. Quando a série estrear, mova-a para SERIES com os
# episódios publicados e deixe os restantes em PROXIMOS.
# (slug, nome, cor, proposta, estreia, [títulos dos episódios em ordem], horário)
FUTURAS = [
    ("ia-responsavel-pesquisa-clinica", "IA Responsável na Pesquisa Clínica", "#085a6e",
     "Inteligência artificial responsável e segura na pesquisa clínica, para pesquisadores "
     "e profissionais de saúde: privacidade e LGPD, viés em amostras, validação no seu "
     "hospital, reprodutibilidade, explicabilidade para o comitê de ética, consentimento, "
     "monitoramento e relato transparente com TRIPOD+AI e CONSORT-AI/SPIRIT-AI. Um episódio "
     "por dia às 17h, carrossel e vídeo.",
     date(2027, 1, 6),
     ["IA na pesquisa clínica: promessa e limite",
      "Dados de pacientes: privacidade e LGPD na prática",
      "Viés em amostras: quando o modelo aprende o recorte errado",
      "Validação: desempenho no seu hospital, não no artigo",
      "Reprodutibilidade: código, versão e semente",
      "Explicabilidade para o comitê de ética",
      "Consentimento informado com IA no protocolo",
      "Monitoramento pós-implantação e deriva",
      "Relato transparente: o que declarar no manuscrito",
      "Checklist do pesquisador responsável"],
     "17h"),
    ("engenharia-de-agentes", "Engenharia de Agentes", "#10b981",
     "Como construir agentes de IA que funcionam de verdade: 10 temas em 4 camadas — o loop "
     "central, a escala, a segurança e a confiança — com dois episódios por tema para aprofundar "
     "sem pressa. É a série mais longa do arquivo: 20 episódios, um por dia, do loop de execução "
     "aos evals que provam que o agente merece confiança.",
     date(2027, 1, 6),
     ["Engenharia de Loop", "Quando parar", "Design de Ferramentas", "Erros que ensinam",
      "Engenharia de Contexto", "Compactar, buscar e isolar", "Arquitetura de Memória",
      "O que gravar", "Padrões de Orquestração", "Delegar bem", "Engenharia de Harness",
      "Custo e recuperação", "Guardrails e Permissões", "Injeção de prompt",
      "Humano no Circuito", "Aprovação boa", "Observabilidade", "Depurar com traces",
      "Evals para Agentes", "O ciclo de evals"]),
    ("playbook-de-ia", "Playbook de IA", "#38bdf8",
     "Um episódio por princípio do AI Playbook do governo do Reino Unido, o guia oficial para "
     "usar inteligência artificial no setor público com segurança e responsabilidade. Traduzido "
     "e comentado para a realidade brasileira: o que gestores, equipes técnicas e cidadãos "
     "precisam saber antes de colocar IA para trabalhar pelo público.",
     date(2027, 2, 7),
     ["Conheça a IA e seus limites", "Legal, ético e responsável", "Segurança desde o início",
      "Controle humano na etapa certa", "O ciclo de vida completo",
      "A ferramenta certa para o trabalho", "Aberto e colaborativo", "Compras desde o início",
      "Habilidades e expertise", "Princípios, políticas e garantia"]),
    ("xai-2026", "XAI 2026: IA que se explica", "#2dd4a7",
     "Inteligência Artificial Explicável em 2026: por que a explicação deixou de ser "
     "opcional e virou requisito de confiança — IA neuro-simbólica, SHAP, sparse "
     "autoencoders, feature steering, interpretabilidade mecanística, auditoria de "
     "agentes autônomos, governança, AI Act e contrafactuais. Um episódio por dia "
     "às 14h, carrossel e vídeo.",
     date(2027, 1, 3),
     ["XAI deixou de ser opcional: confiável por design",
      "IA neuro-simbólica: o rastro lógico da decisão",
      "SHAP/LIME × modelos que se explicam",
      "Sparse autoencoders: conceitos dentro do LLM",
      "Feature steering: baixar o volume do viés",
      "Interpretabilidade mecanística: abrir a caixa-preta",
      "Auditoria de agentes: logs de pensamento",
      "Governança adaptativa em tempo real",
      "AI Act: a explicação muda conforme o público",
      "Contrafactuais e privacidade na explicação"],
     "14h"),
    ("alem-do-prompt", "Além do prompt", "#22d3ee",
     "Sair do dar comandos para construir o sistema em volta do modelo: o que é um "
     "agente, anatomia e harness, padrões de fluxo, contexto e memória, ferramentas "
     "(MCP, skills, AGENTS.md), multiagente, evals, guardrails, observabilidade, "
     "casos reais e frameworks — a série do guia completo de agentes de IA do site. "
     "Um episódio por dia às 11h, carrossel e vídeo.",
     date(2027, 1, 8),
     ['O que é um agente: chatbot × workflow × agente', 'Anatomia de um agente: as 7 peças', 'Harness é o produto', 'Seu primeiro agente em 40 linhas', 'Padrões de fluxo I: encadear, rotear, paralelizar', 'Padrões de fluxo II: orquestrar e avaliar', 'Contexto e memória: quando o agente esquece', 'Ferramentas: MCP, skills e AGENTS.md', 'Multiagente: quando dividir compensa', 'Evals: provar que o agente dá conta', 'Guardrails e segurança: o agente sob controle', 'Observabilidade e custo: ver e pagar a conta', 'Casos reais: o que empresas aprenderam', 'Frameworks em 2027: como escolher', 'Roteiro de prática: do zero à produção'],
     "11h"),
]

def fmt_data(d):
    return d.strftime("%d/%m/%Y")

def periodo(estreia, n_eps):
    fim = estreia + timedelta(days=n_eps - 1)
    return f"{fmt_data(estreia)} a {fmt_data(fim)}"

CSS = """
  :root{--primary:#0f172a;--secondary:#3b82f6;--secondary-hover:#2563eb;--accent:#8b5cf6;
    --text:#0f172a;--text-muted:#64748b;--bg:#f8fafc;--bg-card:#ffffff;--border:#e2e8f0;
    --shadow:0 4px 6px -1px rgb(0 0 0/.07),0 2px 4px -2px rgb(0 0 0/.05);
    --shadow-lg:0 20px 25px -5px rgb(0 0 0/.08),0 8px 10px -6px rgb(0 0 0/.05);
    --radius:16px;--transition:all .3s cubic-bezier(.4,0,.2,1);--header-height:72px;
    --blue:var(--secondary);--violet:var(--accent);--ink:var(--text);--muted:var(--text-muted);
    --card:var(--bg-card);--code-bg:#f0f1f7;--ponto:#c9cede}
  [data-theme="dark"]{--primary:#f1f5f9;--text:#f1f5f9;--text-muted:#94a3b8;--bg:#0f172a;
    --bg-card:#1e293b;--border:#334155;--code-bg:#0f172a;--ponto:#475569;
    --shadow:0 4px 6px -1px rgb(0 0 0/.3),0 2px 4px -2px rgb(0 0 0/.2);
    --shadow-lg:0 20px 25px -5px rgb(0 0 0/.4),0 8px 10px -6px rgb(0 0 0/.3)}
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth;scroll-padding-top:var(--header-height)}
  body{font-family:'Inter',system-ui,sans-serif;color:var(--text);background-color:var(--bg);
    line-height:1.7;overflow-x:hidden;transition:background-color .3s ease,color .3s ease;
    padding-top:var(--header-height)}
  h1,h2,h3,h4{font-family:'Space Grotesk',sans-serif;font-weight:600;line-height:1.3}
  a{color:var(--secondary);text-decoration:none}
  a:hover{text-decoration:underline}
  img,iframe{max-width:100%}
  .container{width:90%;max-width:1140px;margin:0 auto;padding:0 16px}
  header{position:fixed;top:0;left:0;width:100%;height:var(--header-height);
    background:rgba(248,250,252,.85);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);
    border-bottom:1px solid var(--border);z-index:1000;transition:var(--transition)}
  [data-theme="dark"] header{background:rgba(15,23,42,.85)}
  header.scrolled{box-shadow:var(--shadow)}
  .header-inner{display:flex;justify-content:space-between;align-items:center;height:100%}
  .logo{display:flex;align-items:center;gap:10px;font-family:'Space Grotesk',sans-serif;
    font-size:1.4rem;font-weight:700;color:var(--primary);flex:0 0 auto}
  .logo:hover{text-decoration:none}
  .logo i{background:linear-gradient(135deg,var(--secondary),var(--accent));
    -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;font-size:1.6rem}
  nav ul{display:flex;list-style:none;gap:2px}
  nav ul li a{font-size:.9rem;font-weight:500;color:var(--text-muted);padding:8px 10px;
    border-radius:8px;transition:var(--transition);white-space:nowrap}
  nav ul li a:hover,nav ul li a.active{color:var(--secondary);background:rgba(59,130,246,.08);text-decoration:none}
  .header-actions{display:flex;align-items:center;gap:12px;flex:0 0 auto}
  .theme-toggle{background:var(--bg-card);border:1px solid var(--border);color:var(--text);
    width:40px;height:40px;border-radius:10px;display:flex;align-items:center;justify-content:center;
    cursor:pointer;transition:var(--transition);font-size:.9rem}
  .theme-toggle:hover{border-color:var(--secondary);color:var(--secondary)}
  .mobile-toggle{display:none;background:none;border:none;color:var(--text);font-size:1.4rem;cursor:pointer;padding:6px}
  main{max-width:960px;margin:0 auto;padding:0 20px 64px;width:100%}
  footer{border-top:1px solid var(--border);padding:26px 20px;text-align:center;color:var(--text-muted);font-size:.95rem}
  @media(max-width:1320px){
    nav{display:none;position:absolute;top:var(--header-height);left:0;width:100%;
      background:var(--bg-card);border-bottom:1px solid var(--border);padding:16px;
      box-shadow:var(--shadow-lg);max-height:calc(100vh - var(--header-height));overflow-y:auto}
    nav.active{display:block}
    nav ul{flex-direction:column;gap:4px}
    nav ul li a{display:block;padding:12px 16px}
    .mobile-toggle{display:block}
  }
  @media(min-width:1321px) and (max-width:1560px){nav ul li a{padding:8px 7px;font-size:.86rem}[data-theme="terminal"] nav ul li a{padding:8px 5px;font-size:.76rem}}

  .hero{padding:56px 0 8px}
  .hero .kicker{color:#be3c28;font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:.85rem}
  .hero h1{font-size:2.6rem;line-height:1.15;margin:10px 0 14px;overflow-wrap:break-word}
  .hero p{font-size:1.15rem;color:var(--muted);max-width:660px}
  section{margin-top:48px}
  h2{font-size:1.6rem;margin-bottom:6px}
  .serie-desc{color:var(--muted);margin-bottom:18px;max-width:680px}
  .grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:16px}
  .serie-card{position:relative;background:var(--card);border:1px solid var(--border);border-top:4px solid var(--cor,#3b82f6);border-radius:16px;overflow:hidden;box-shadow:var(--shadow);min-width:0;cursor:pointer;transition:transform .2s ease,border-color .2s ease,box-shadow .2s ease}
  .serie-card:hover{transform:translateY(-3px);border-color:var(--cor,#3b82f6);box-shadow:var(--shadow-lg)}
  .serie-card:focus-within{outline:3px solid var(--cor,#3b82f6);outline-offset:2px}
  .serie-card h3 a::after{content:"";position:absolute;inset:0}
  .serie-card img{width:100%;display:block;aspect-ratio:16/10;object-fit:cover;object-position:top}
  .serie-card .info{padding:16px 18px 18px}
  .serie-card h3{font-size:1.15rem;margin-bottom:4px}
  .serie-card h3 a{color:var(--ink)}
  .serie-card p{color:var(--muted);font-size:.95rem}
  .serie-card .meta{margin-top:10px;font-weight:700;font-size:.9rem}
  .episodio{background:var(--card);border:1px solid var(--border);border-top:4px solid var(--cor,#3b82f6);border-radius:16px;padding:20px;margin-top:28px;box-shadow:var(--shadow);min-width:0}
  .episodio .num{color:#be3c28;font-weight:800;font-size:.8rem;letter-spacing:.06em}
  .episodio h3{font-size:1.25rem;margin:4px 0 2px;line-height:1.35;overflow-wrap:break-word}
  .episodio .data{color:var(--muted);font-size:.88rem;margin-bottom:14px}
  .sobre-ep{margin-top:16px;border:1px solid var(--border);border-radius:12px;background:var(--bg);overflow:hidden}
  .sobre-ep summary{cursor:pointer;list-style:none;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 18px;font-weight:700;color:var(--ink);min-height:48px}
  .sobre-ep summary::-webkit-details-marker{display:none}
  .sobre-ep summary::after{content:"▾";color:var(--cor,#3b82f6);font-size:1.1rem;transition:transform .25s ease;flex:0 0 auto}
  .sobre-ep[open] summary::after{transform:rotate(180deg)}
  .sobre-ep summary:hover{color:var(--cor,#3b82f6)}
  .sobre-ep .texto{padding:0 18px 18px;color:var(--muted);overflow-wrap:break-word}
  .sobre-ep .texto p{margin-top:12px}
  .sobre-ep .texto p:first-child{margin-top:0;color:var(--ink);font-weight:600}
  .sobre-ep .texto .tags{font-size:.92rem}
  .carrossel{position:relative;max-width:100%}
  .trilho{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding-bottom:6px;scrollbar-width:none;cursor:grab;max-width:100%}
  .trilho::-webkit-scrollbar{display:none}
  .trilho.arrastando{cursor:grabbing;scroll-snap-type:none;scroll-behavior:auto}
  .trilho img{flex:0 0 auto;width:min(85vw,420px);max-width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:12px;border:1px solid var(--border);scroll-snap-align:center;user-select:none;-webkit-user-drag:none}
  .seta{position:absolute;top:42%;transform:translateY(-50%);width:42px;height:42px;border-radius:50%;border:1px solid var(--border);background:var(--bg-card);color:var(--ink);font-size:1.3rem;line-height:1;cursor:pointer;box-shadow:0 2px 8px rgba(20,22,31,.15);z-index:2}
  .seta.ant{left:6px} .seta.prox{right:6px}
  .seta:disabled{opacity:.35;cursor:default}
  .indicadores{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:10px;flex-wrap:wrap}
  .indicadores .ponto{width:8px;height:8px;border-radius:50%;background:var(--ponto);border:none;padding:0;cursor:pointer}
  .indicadores .ponto.ativo{background:var(--cor,#3b82f6);width:22px;border-radius:99px}
  .indicadores .contador{color:var(--muted);font-size:.85rem;font-weight:700;margin-left:8px;min-width:34px}
  .voltar{display:inline-block;margin-top:32px;font-weight:700}
  .breve{background:var(--card);border:1px dashed var(--ponto);border-radius:16px;padding:22px 26px}
  .breve li{margin:6px 0 6px 18px;color:var(--muted)}
  .breve strong{color:var(--ink)}
  .selo{display:inline-block;background:var(--cor,#3b82f6);color:#fff;font-weight:800;font-size:.78rem;letter-spacing:.05em;text-transform:uppercase;border-radius:999px;padding:4px 12px;margin-bottom:10px}
  .serie-card .estreia{font-weight:800;color:var(--cor,#3b82f6);margin-top:10px}
  .nota{background:var(--card);border:1px solid var(--border);border-left:4px solid var(--cor,#3b82f6);border-radius:12px;padding:16px 20px;margin-top:24px;color:var(--muted);box-shadow:var(--shadow)}
  .nota strong{color:var(--ink)}
  .info-serie{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
  .info-serie .item{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:12px 18px;box-shadow:var(--shadow);min-width:0}
  .info-serie .rotulo{display:block;font-size:.75rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  .info-serie .valor{font-weight:800;color:var(--ink)}
  .ep-lista{list-style:none;margin-top:8px}
  .ep-item{display:flex;align-items:baseline;gap:14px;background:var(--card);border:1px solid var(--border);border-left:4px solid var(--cor,#3b82f6);border-radius:12px;padding:14px 18px;margin-top:10px;box-shadow:var(--shadow);min-width:0}
  .ep-item .n{font-weight:800;color:var(--cor,#3b82f6);flex:0 0 auto}
  .ep-item .t{font-weight:600;color:var(--ink);overflow-wrap:break-word;min-width:0}
  .ep-item .d{margin-left:auto;color:var(--muted);font-size:.88rem;font-weight:700;white-space:nowrap;flex:0 0 auto}
  .acompanhe{background:linear-gradient(120deg,var(--secondary),var(--accent));color:#fff;border-radius:16px;padding:28px;margin-top:40px}
  .acompanhe h2{color:#fff}
  .acompanhe p{opacity:.95;max-width:620px}
  .acompanhe .botoes{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
  .acompanhe .btn{display:inline-block;background:#fff;color:#0f172a;font-weight:700;border-radius:999px;padding:10px 20px;text-decoration:none}
  .acompanhe .btn:hover{text-decoration:none;opacity:.92}
  .acompanhe a{color:#fff;text-decoration:underline}

  .trilho img{cursor:zoom-in}
  .lightbox{position:fixed;inset:0;background:rgba(2,6,23,.96);z-index:2000;display:none;flex-direction:column}
  .lightbox.aberto{display:flex}
  .lightbox-topo{display:flex;align-items:center;justify-content:space-between;padding:14px 18px;color:#fff;gap:12px}
  .lightbox-titulo{font-weight:700;font-size:.95rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .lightbox-contador{font-weight:800;flex:0 0 auto}
  .lightbox-fechar{background:rgba(255,255,255,.12);border:none;color:#fff;width:44px;height:44px;border-radius:50%;font-size:1.4rem;cursor:pointer;flex:0 0 auto}
  .lightbox-trilho{flex:1;display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;align-items:center;padding:0 4vw 18px;scrollbar-width:none;cursor:grab}
  .lightbox-trilho::-webkit-scrollbar{display:none}
  .lightbox-trilho img{flex:0 0 auto;width:min(92vw,calc((100dvh - 130px)*.8));max-height:calc(100dvh - 130px);aspect-ratio:4/5;object-fit:contain;scroll-snap-align:center;border-radius:10px;user-select:none;-webkit-user-drag:none;background:#0f172a}
  .lightbox-seta{position:absolute;top:50%;transform:translateY(-50%);width:48px;height:48px;border-radius:50%;border:none;background:rgba(255,255,255,.14);color:#fff;font-size:1.6rem;cursor:pointer;z-index:2}
  .lightbox-seta.ant{left:12px}.lightbox-seta.prox{right:12px}
  .lightbox-seta:disabled{opacity:.3;cursor:default}
  @media(max-width:640px){.lightbox-seta{display:none}.lightbox-trilho img{width:94vw}}
  .abas{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
  .aba-btn{font:inherit;font-weight:700;font-size:.95rem;padding:10px 18px;border-radius:999px;border:1px solid var(--border);background:var(--card);color:var(--muted);cursor:pointer;transition:var(--transition)}
  .aba-btn:hover{color:var(--secondary);border-color:var(--secondary)}
  .aba-btn.ativa{background:linear-gradient(135deg,var(--secondary),var(--accent));color:#fff;border-color:transparent}
  .aba-painel{display:none}
  .aba-painel.ativo{display:block}
  .aba-desc{color:var(--muted);margin:14px 0 18px;max-width:680px}
  .lancamentos{margin-top:36px}
  @media(max-width:640px){.hero h1{font-size:2rem}.hero{padding-top:36px}.seta{display:none}.episodio{padding:14px}.ep-item{gap:10px;padding:12px 14px}.acompanhe{padding:20px}}
  main a,main code{overflow-wrap:anywhere}
"""

JS = """
<script>
document.querySelectorAll('.carrossel').forEach(function(c) {
  var trilho = c.querySelector('.trilho');
  var slides = trilho.querySelectorAll('img');
  var pontos = c.querySelectorAll('.ponto');
  var contador = c.querySelector('.contador');
  var ant = c.querySelector('.seta.ant'), prox = c.querySelector('.seta.prox');
  function passo() { return slides[0].offsetWidth + 12; }
  function atual() { return Math.round(trilho.scrollLeft / passo()); }
  function ir(i) {
    i = Math.max(0, Math.min(slides.length - 1, i));
    trilho.scrollTo({left: i * passo(), behavior: 'smooth'});
  }
  function atualizar() {
    var i = atual();
    pontos.forEach(function(p, j) { p.classList.toggle('ativo', j === i); });
    contador.textContent = (i + 1) + '/' + slides.length;
    ant.disabled = i === 0; prox.disabled = i === slides.length - 1;
  }
  trilho.addEventListener('scroll', function() { requestAnimationFrame(atualizar); }, {passive: true});
  ant.addEventListener('click', function() { ir(atual() - 1); });
  prox.addEventListener('click', function() { ir(atual() + 1); });
  pontos.forEach(function(p, j) { p.addEventListener('click', function() { ir(j); }); });
  var arrastando = false, x0 = 0, s0 = 0, moveu = false;
  trilho.addEventListener('pointerdown', function(e) {
    if (e.pointerType !== 'mouse') return;
    arrastando = true; moveu = false; x0 = e.clientX; s0 = trilho.scrollLeft;
    trilho.classList.add('arrastando');
  });
  window.addEventListener('pointermove', function(e) {
    if (!arrastando) return;
    var dx = e.clientX - x0;
    if (Math.abs(dx) > 4) moveu = true;
    trilho.scrollLeft = s0 - dx;
  });
  window.addEventListener('pointerup', function() {
    if (!arrastando) return;
    arrastando = false;
    trilho.classList.remove('arrastando');
    if (moveu) ir(atual());
  });
  atualizar();
});
</script>
"""

JS_LIGHTBOX = """
<script>
(function(){
  var lb=document.createElement('div'); lb.className='lightbox'; lb.setAttribute('role','dialog'); lb.setAttribute('aria-modal','true'); lb.setAttribute('aria-label','Slides em tela cheia');
  lb.innerHTML='<div class="lightbox-topo"><span class="lightbox-titulo"></span><span class="lightbox-contador"></span><button type="button" class="lightbox-fechar" aria-label="Fechar">&times;</button></div><div class="lightbox-trilho"></div><button type="button" class="lightbox-seta ant" aria-label="Slide anterior">&lsaquo;</button><button type="button" class="lightbox-seta prox" aria-label="Próximo slide">&rsaquo;</button>';
  document.body.appendChild(lb);
  var trilho=lb.querySelector('.lightbox-trilho'), titulo=lb.querySelector('.lightbox-titulo'),
      contador=lb.querySelector('.lightbox-contador'), fechar=lb.querySelector('.lightbox-fechar'),
      ant=lb.querySelector('.ant'), prox=lb.querySelector('.prox'), imgs=[];
  function passo(){ return imgs.length? imgs[0].offsetWidth+16 : 1; }
  function atual(){ return Math.round(trilho.scrollLeft/passo()); }
  function ir(i){ i=Math.max(0,Math.min(imgs.length-1,i)); trilho.scrollTo({left:i*passo(),behavior:'smooth'}); }
  function atualizar(){ var i=atual(); contador.textContent=(i+1)+'/'+imgs.length; ant.disabled=i===0; prox.disabled=i===imgs.length-1; }
  trilho.addEventListener('scroll',function(){requestAnimationFrame(atualizar);},{passive:true});
  ant.addEventListener('click',function(){ir(atual()-1);});
  prox.addEventListener('click',function(){ir(atual()+1);});
  function fecharLb(){ lb.classList.remove('aberto'); document.body.style.overflow=''; if(document.fullscreenElement) document.exitFullscreen().catch(function(){}); }
  fechar.addEventListener('click',fecharLb);
  lb.addEventListener('click',function(e){ if(e.target===lb||e.target===trilho) fecharLb(); });
  document.addEventListener('keydown',function(e){
    if(!lb.classList.contains('aberto')) return;
    if(e.key==='Escape') fecharLb();
    else if(e.key==='ArrowRight') ir(atual()+1);
    else if(e.key==='ArrowLeft') ir(atual()-1);
  });
  var arr=false,x0=0,s0=0;
  trilho.addEventListener('pointerdown',function(e){ if(e.pointerType!=='mouse')return; arr=true;x0=e.clientX;s0=trilho.scrollLeft; });
  window.addEventListener('pointermove',function(e){ if(arr) trilho.scrollLeft=s0-(e.clientX-x0); });
  window.addEventListener('pointerup',function(){ if(arr){arr=false;ir(atual());} });
  document.querySelectorAll('.carrossel').forEach(function(c){
    var slides=c.querySelectorAll('.trilho img');
    var ep=c.closest('.episodio'); var h=ep?ep.querySelector('h3'):null;
    slides.forEach(function(img,idx){
      img.addEventListener('click',function(){
        titulo.textContent=h?h.textContent:'';
        trilho.innerHTML='';
        imgs=Array.prototype.map.call(slides,function(s2){
          var im=document.createElement('img'); im.src=s2.src; im.alt=s2.alt; trilho.appendChild(im); return im;
        });
        lb.classList.add('aberto'); document.body.style.overflow='hidden';
        requestAnimationFrame(function(){ trilho.scrollLeft=idx*passo(); atualizar(); });
        if(lb.requestFullscreen) lb.requestFullscreen().catch(function(){});
      });
    });
  });
})();
</script>
"""

def data_uri(path, width, quality=66):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=quality)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

def slides_da_pasta(pasta):
    d = os.path.join(INSTA, pasta)
    if not os.path.isdir(d):  # slides guardados no próprio repositório (slides-series/)
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "slides-series", pasta)
    return [os.path.join(d, f"slide-{i:02d}.jpg") for i in range(1, 8)]

HEAD_LINKS = '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 64 64\'%3E%3Cdefs%3E%3ClinearGradient id=\'g\' x1=\'0\' y1=\'0\' x2=\'1\' y2=\'1\'%3E%3Cstop offset=\'0%25\' stop-color=\'%233b82f6\'/%3E%3Cstop offset=\'100%25\' stop-color=\'%238b5cf6\'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width=\'64\' height=\'64\' rx=\'16\' fill=\'url(%23g)\'/%3E%3Ctext x=\'50%25\' y=\'54%25\' dominant-baseline=\'middle\' text-anchor=\'middle\' font-family=\'Space Grotesk,Inter,sans-serif\' font-size=\'32\' font-weight=\'700\' fill=\'white\'%3ES%3C/text%3E%3C/svg%3E">\n<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">\n<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">\n<script>if(localStorage.getItem(\'theme\')===\'dark\')document.documentElement.setAttribute(\'data-theme\',\'dark\');</script>\n'

TELEMETRIA = '''<!-- Telemetria: Google Analytics 4 + Microsoft Clarity -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-W0TMC494T2"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-W0TMC494T2');
  document.addEventListener('click', function(e){
    var sh = e.target.closest('[data-share]');
    if(sh){ gtag('event','clique_compartilhar',{rede:sh.getAttribute('data-share'),pagina:location.pathname}); return; }
    var a = e.target.closest('a[href]'); if(!a) return;
    var href = a.getAttribute('href') || '';
    if(href.indexOf('mailto:') === 0){ gtag('event','clique_email'); return; }
    if(href.indexOf('/consultoria') !== -1 || href.indexOf('consultoria/') !== -1){ gtag('event','clique_consultoria'); return; }
    var redes = ['instagram','tiktok','youtube','linkedin','threads','facebook','x'];
    for(var i=0;i<redes.length;i++){ if(href.indexOf(redes[i]+'.com') !== -1){ gtag('event','clique_rede_social',{rede:redes[i]}); return; } }
    if(href.indexOf('/novidades') !== -1 || href.indexOf('novidades/') !== -1){ gtag('event','clique_secao',{secao:'novidades'}); return; }
    if(href.indexOf('/series') !== -1 || href.indexOf('series/') !== -1){ gtag('event','clique_secao',{secao:'series'}); return; }
    if(href.indexOf('/ia-sem-complicacao') !== -1 || href.indexOf('ia-sem-complicacao/') !== -1){ gtag('event','clique_secao',{secao:'ia-sem-complicacao'}); return; }
  });
</script>
<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zrwcjoa1un");
</script>
'''

HEADER = '    <!-- ========== HEADER ========== -->\n    <header id="header">\n        <div class="container header-inner">\n            <a href="../" class="logo">\n                <i class="fas fa-brain"></i>\n                <span>Serufo</span>\n            </a>\n\n            <nav id="nav" aria-label="Navegação principal">\n                <ul>\n                    <li><a href="../series/" class="active" aria-current="page">Séries</a></li>\n                    <li><a href="../ia-sem-complicacao/">IA sem complicação</a></li>\n                    <li><a href="../videos/">Vídeos</a></li>\n                    <li><a href="../novidades/">Novidades</a></li>\n                    <li><a href="../aulas/">Aulas</a></li>\n                    <li><a href="../praticas/">Práticas</a></li>\n                    <li><a href="../projetos/">Projetos</a></li>\n                    <li><a href="../consultoria/">Consultoria</a></li>\n                    <li><a href="../portfolio/">Portfólio</a></li>\n                    <li><a href="../certificados/">Certificados</a></li>\n                    <li><a href="../#contact">Contato</a></li>\n                    <li><a href="#captura">Resumo semanal</a></li>\n                </ul>\n            </nav>\n\n            <div class="header-actions">\n                <button type="button" class="theme-toggle" id="themeToggle" title="Alternar tema" aria-label="Alternar tema claro e escuro">\n                    <i class="fas fa-moon" aria-hidden="true"></i>\n                </button>\n                <button type="button" class="mobile-toggle" id="mobileToggle" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav">\n                    <i class="fas fa-bars" aria-hidden="true"></i>\n                </button>\n            </div>\n        </div>\n    </header>\n'

JS_TEMA = '<script>\n        // ========== THEME TOGGLE ==========\n        const themeToggle = document.getElementById(\'themeToggle\');\n        const savedTheme = localStorage.getItem(\'theme\') || \'light\';\n        if (savedTheme === \'dark\') {\n            document.documentElement.setAttribute(\'data-theme\', \'dark\');\n            themeToggle.innerHTML = \'<i class="fas fa-sun" aria-hidden="true"></i>\';\n        }\n        themeToggle.addEventListener(\'click\', () => {\n            const isDark = document.documentElement.getAttribute(\'data-theme\') === \'dark\';\n            if (isDark) {\n                document.documentElement.removeAttribute(\'data-theme\');\n                localStorage.setItem(\'theme\', \'light\');\n                themeToggle.innerHTML = \'<i class="fas fa-moon" aria-hidden="true"></i>\';\n            } else {\n                document.documentElement.setAttribute(\'data-theme\', \'dark\');\n                localStorage.setItem(\'theme\', \'dark\');\n                themeToggle.innerHTML = \'<i class="fas fa-sun" aria-hidden="true"></i>\';\n            }\n        });\n\n        // ========== MOBILE MENU ==========\n        const mobileToggle = document.getElementById(\'mobileToggle\');\n        const nav = document.getElementById(\'nav\');\n        mobileToggle.addEventListener(\'click\', () => {\n            const isOpen = nav.classList.toggle(\'active\');\n            mobileToggle.setAttribute(\'aria-expanded\', String(isOpen));\n            const icon = mobileToggle.querySelector(\'i\');\n            icon.classList.toggle(\'fa-bars\', !isOpen);\n            icon.classList.toggle(\'fa-times\', isOpen);\n        });\n        document.querySelectorAll(\'nav a\').forEach(link => {\n            link.addEventListener(\'click\', () => {\n                nav.classList.remove(\'active\');\n                mobileToggle.setAttribute(\'aria-expanded\', \'false\');\n                mobileToggle.querySelector(\'i\').classList.add(\'fa-bars\');\n                mobileToggle.querySelector(\'i\').classList.remove(\'fa-times\');\n            });\n        });\n\n        // ========== HEADER SCROLL ==========\n        window.addEventListener(\'scroll\', () => {\n            document.getElementById(\'header\').classList.toggle(\'scrolled\', window.scrollY > 50);\n        });\n</script>\n'

# Prévia de compartilhamento (Open Graph/Twitter): url da página -> (og:title, og:description)
OG_SERIES = {
    "": ("Séries de IA — um episódio por dia, às 8h | Serufo",
         "Carrosséis diários sobre IA na saúde e tecnologia: deslize, aprenda em minutos e volte amanhã para o próximo episódio. Comece agora."),
    "engenharia-de-contexto.html": ("Engenharia de Contexto — a IA responde ao contexto | Serufo",
         "Prompt não é pedido, é configuração: aprenda a configurar o contexto para a IA acertar na clínica e na ciência. Deslize os episódios."),
    "ia-com-responsabilidade.html": ("IA com Responsabilidade — use sem atalhos perigosos | Serufo",
         "Pesquisa, saúde, checagem e autoria: guias práticos para usar IA com segurança e assinar embaixo. Um episódio por dia, às 8h — deslize."),
    "do-modelo-ao-agente.html": ("Do modelo ao agente — 12 conceitos de IA | Serufo",
         "De LLM e tokens a RAG, MCP e guardrails: os 12 conceitos que levam do modelo ao agente, um por episódio. Deslize e domine o mapa."),
    "avulsos.html": ("Avulsos — IA no atendimento público | Serufo",
         "Carrosséis únicos sobre IA: por onde começar no atendimento público e outros temas que não cabem numa série. Deslize e leia em minutos."),
    "o-que-a-ia-aprende-com-os-dados.html": ("O que a IA aprende com os dados — estreia 17/12 | Serufo",
         "Viés, atalhos estatísticos e erros silenciosos: o que a IA aprende com dados imperfeitos na clínica. Estreia 17/12, um episódio por dia."),
    "revisao-completa-em-ia.html": ("Revisão Completa em IA — estreia 27/12 | Serufo",
         "Dos fundamentos à fronteira em 10 episódios: busca, aprendizado, redes neurais, IA generativa e ética. Estreia 27/12, um por dia às 8h."),
    "engenharia-de-agentes.html": ("Engenharia de Agentes — estreia 06/01 | Serufo",
         "Como construir agentes de IA que funcionam de verdade: loop, ferramentas, memória, guardrails e evals. 20 episódios a partir de 06/01."),
    "engenharia-em-profundidade.html": ("Engenharia em profundidade — série técnica diária às 11h | Serufo",
         "A série técnica: MCP, implantação, sistemas distribuídos e avaliação de agentes. Um episódio por dia às 11h, carrossel e vídeo."),
    "novos-cargos-da-ia.html": ("Novos cargos da IA — estreia 14/12 às 14h | Serufo",
         "Chief AI Officer, engenheiros de prompt, contexto e evals, gestores de agentes: os cargos que a IA está criando. Estreia 14/12 às 14h."),
    "xai-2026.html": ("XAI 2026: IA que se explica — estreia 03/01 às 14h | Serufo",
         "IA explicável em 2026: neuro-simbólica, SHAP, auditoria de agentes, governança e AI Act. Estreia 03/01, um episódio por dia às 14h."),
    "medir-ia-na-documentacao.html": ("Medir a IA na documentação: estreia 07/02 às 17h | Serufo",
         "Como medir se a IA reduz o tempo de documentação sem aumentar erros ou carga de trabalho: desenho do estudo, tempo líquido, auditoria e critérios de suspensão."),
    "primeira-tarefa-de-ia-na-clinica.html": ("Primeira tarefa da IA na clínica: estreia 26/01 às 17h | Serufo",
         "Como escolher uma tarefa clínica de baixo risco para começar a usar IA: critérios, exemplos, o que evitar e um roteiro até o piloto."),
    "ia-de-confianca.html": ("IA de confiança — estreia 16/01 às 17h | Serufo",
         "Propósito, dados de qualidade, proveniência, LGPD e quem responde: o que torna a IA confiável. 10 episódios já no site; nas redes a partir de 16/01 às 17h."),
    "alem-do-prompt.html": ("Além do prompt — estreia 08/01 às 11h | Serufo",
         "Agentes de IA do zero à produção em 15 episódios: harness, padrões, contexto, MCP, evals e guardrails. Estreia 08/01, um por dia às 11h."),
    "playbook-de-ia.html": ("Playbook de IA — estreia 07/02 | Serufo",
         "Os princípios do AI Playbook britânico comentados para o Brasil: IA segura e responsável no setor público. Estreia 07/02, um episódio por dia."),
}
OG_IMG_SERIES = "https://serufo.github.io/assets/og/series.jpg"
OG_ALT_SERIES = "Séries de carrosséis de IA do Serufo — um episódio por dia, às 8h"
# OG específica por página: assets/og/<slug>.jpg (gerar com gerar_og.py)
def og_da_pagina(url, titulo):
    if url.endswith(".html"):
        slug = url[:-5]
        return (f"https://serufo.github.io/assets/og/{slug}.jpg",
                f"{titulo} — série de IA do Serufo")
    return OG_IMG_SERIES, OG_ALT_SERIES

# Barra de compartilhamento direto (WhatsApp/LinkedIn/X/Facebook/copiar/nativo)
COMPARTILHAR_CSS = """<style>
.compartilhar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;margin:48px auto 8px;padding:24px 0 8px;border-top:1px solid var(--border,#e2e8f0);font-family:'Inter',system-ui,sans-serif}
.compartilhar-titulo{font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:1rem;color:var(--text,#0f172a);display:inline-flex;align-items:center;gap:8px}
.compartilhar-titulo i{color:var(--accent,#8b5cf6)}
.compartilhar-botoes{display:flex;flex-wrap:wrap;gap:10px}
.comp-btn{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:10px 16px;border-radius:999px;border:1px solid var(--border,#e2e8f0);background:var(--bg-card,#fff);color:var(--text,#0f172a);font:inherit;font-size:.92rem;font-weight:600;cursor:pointer;text-decoration:none;transition:all .25s ease}
.comp-btn:hover{transform:translateY(-2px);box-shadow:var(--shadow,0 4px 6px -1px rgb(0 0 0/.07));text-decoration:none}
.comp-btn i{font-size:1.05rem}
.comp-whatsapp i{color:#25d366}.comp-whatsapp:hover{border-color:#25d366}
.comp-linkedin i{color:#0a66c2}.comp-linkedin:hover{border-color:#0a66c2}
.comp-x:hover{border-color:var(--text,#0f172a)}
.comp-facebook i{color:#1877f2}.comp-facebook:hover{border-color:#1877f2}
.comp-copiar i{color:var(--secondary,#3b82f6)}.comp-copiar:hover{border-color:var(--secondary,#3b82f6)}
.comp-nativo{background:linear-gradient(135deg,var(--secondary,#3b82f6),var(--accent,#8b5cf6));color:#fff;border-color:transparent}
@media(max-width:560px){.compartilhar{gap:10px}.comp-btn{padding:10px 14px;font-size:.88rem}}
</style>"""
COMPARTILHAR_JS = """<script>
(function(){
  var titulo=document.title, url=location.href.split('#')[0];
  var og=document.querySelector('meta[property="og:url"]');
  if(og&&og.content) url=og.content;
  var nativo=document.querySelector('.comp-nativo');
  if(nativo&&navigator.share){
    nativo.hidden=false;
    nativo.addEventListener('click',function(){
      navigator.share({title:titulo,text:titulo,url:url}).catch(function(){});
    });
  }
  var copiar=document.querySelector('.comp-copiar');
  if(copiar){
    copiar.addEventListener('click',function(){
      var rotulo=copiar.querySelector('span'), original=rotulo.textContent;
      function feito(){ rotulo.textContent='Link copiado!'; setTimeout(function(){rotulo.textContent=original;},2000); }
      if(navigator.clipboard&&navigator.clipboard.writeText){
        navigator.clipboard.writeText(url).then(feito).catch(function(){fallback();});
      } else fallback();
      function fallback(){
        var ta=document.createElement('textarea'); ta.value=url; ta.style.position='fixed'; ta.style.opacity='0';
        document.body.appendChild(ta); ta.select();
        try{ document.execCommand('copy'); feito(); }catch(e){}
        document.body.removeChild(ta);
      }
    });
  }
})();
</script>"""
def barra_compartilhar(titulo, url):
    t, u = quote(titulo), quote(url, safe="")
    wa = "https://wa.me/?text=" + quote(f"{titulo} {url}")
    li = "https://www.linkedin.com/sharing/share-offsite/?url=" + u
    x = f"https://twitter.com/intent/tweet?text={t}&url={u}"
    fb = "https://www.facebook.com/sharer/sharer.php?u=" + u
    return f"""<!-- Compartilhar -->
{COMPARTILHAR_CSS}
<section class="compartilhar" aria-label="Compartilhar esta página">
  <span class="compartilhar-titulo"><i class="fas fa-share-nodes" aria-hidden="true"></i> Compartilhe</span>
  <div class="compartilhar-botoes">
    <button type="button" class="comp-btn comp-nativo" data-share="nativo" hidden><i class="fas fa-share-nodes" aria-hidden="true"></i><span>Compartilhar</span></button>
    <a class="comp-btn comp-whatsapp" data-share="whatsapp" href="{wa}" target="_blank" rel="noopener" aria-label="Compartilhar no WhatsApp"><i class="fab fa-whatsapp" aria-hidden="true"></i><span>WhatsApp</span></a>
    <a class="comp-btn comp-linkedin" data-share="linkedin" href="{li}" target="_blank" rel="noopener" aria-label="Compartilhar no LinkedIn"><i class="fab fa-linkedin-in" aria-hidden="true"></i><span>LinkedIn</span></a>
    <a class="comp-btn comp-x" data-share="x" href="{x}" target="_blank" rel="noopener" aria-label="Compartilhar no X"><i class="fab fa-x-twitter" aria-hidden="true"></i><span>X</span></a>
    <a class="comp-btn comp-facebook" data-share="facebook" href="{fb}" target="_blank" rel="noopener" aria-label="Compartilhar no Facebook"><i class="fab fa-facebook-f" aria-hidden="true"></i><span>Facebook</span></a>
    <button type="button" class="comp-btn comp-copiar" data-share="copiar"><i class="fas fa-link" aria-hidden="true"></i><span>Copiar link</span></button>
  </div>
</section>
{COMPARTILHAR_JS}
"""


def cabecalho(titulo, descricao, url):
    og_titulo, og_descricao = OG_SERIES.get(url, (f"{titulo} | Serufo", descricao))
    og_img, og_alt = og_da_pagina(url, titulo)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{html.escape(descricao)}">
<link rel="canonical" href="https://serufo.github.io/series/{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="https://serufo.github.io/series/{url}">
<meta property="og:title" content="{html.escape(og_titulo)}">
<meta property="og:description" content="{html.escape(og_descricao)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(og_titulo)}">
<meta name="twitter:description" content="{html.escape(og_descricao)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{html.escape(og_alt)}">
<title>{html.escape(titulo)} | Serufo</title>
{HEAD_LINKS}{TELEMETRIA}<style>{CSS}</style>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage","name":"{html.escape(titulo)} | Serufo","description":"{html.escape(descricao)}","url":"https://serufo.github.io/series/{url}","inLanguage":"pt-BR","author":{{"@type":"Person","name":"José Carlos Serufo Filho","email":"serufo@ufmg.br","url":"https://serufo.github.io/"}}}}</script>
</head>
<body>
{HEADER}"""

RODAPE = """<footer>
  Serufo · Séries de carrosséis · <a href="mailto:serufo@ufmg.br">serufo@ufmg.br</a> · <a href="../">serufo.github.io</a>
  <div style="font-size:.85rem;opacity:.75;margin-top:6px">Este site usa Google Analytics e Microsoft Clarity para estatísticas de acesso.</div>
</footer>
""" + JS_TEMA + """</body>
</html>
"""

def descricoes_episodios():
    """pasta dos slides -> descrição explicativa (formato de legenda aprovado)."""
    caminho = os.path.join(os.path.dirname(OUT), "descricoes-episodios.json")
    if os.path.exists(caminho):
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    return {}

DESCRICOES = descricoes_episodios()

def bloco_sobre_episodio(pasta):
    texto = DESCRICOES.get(pasta)
    if not texto:
        return ""
    paragrafos = []
    for p in texto.strip().split("\n\n"):
        p = p.strip()
        if not p:
            continue
        classe = ' class="tags"' if p.startswith("#") else ""
        paragrafos.append(f"        <p{classe}>{html.escape(p).replace(chr(10), '<br>')}</p>")
    return f"""
      <details class="sobre-ep">
        <summary>Sobre este episódio</summary>
        <div class="texto">
{chr(10).join(paragrafos)}
        </div>
      </details>"""

def bloco_episodio(cor, num, titulo, pasta, data, primeiro=False):
    slides = slides_da_pasta(pasta)
    imgs = []
    for i, p in enumerate(slides, 1):
        lazy = "" if (primeiro and i == 1) else ' loading="lazy"'
        imgs.append(f'        <img src="{data_uri(p, 600)}" alt="Slide {i} de {len(slides)} — {html.escape(titulo)}"{lazy}>')
    pontos = "\n".join(
        f'        <button class="ponto" aria-label="Ir para o slide {i}"></button>'
        for i in range(1, len(slides) + 1))
    return f"""    <article class="episodio" style="--cor:{cor}" id="ep{num}">
      <div class="num">EPISÓDIO {num}</div>
      <h3>{html.escape(titulo)}</h3>
      <div class="data">{data} · {len(slides)} slides · deslize para ver</div>
      <div class="carrossel">
        <div class="trilho">
{chr(10).join(imgs)}
        </div>
        <button class="seta ant" aria-label="Slide anterior">‹</button>
        <button class="seta prox" aria-label="Próximo slide">›</button>
        <div class="indicadores">
{pontos}
          <span class="contador">1/{len(slides)}</span>
        </div>
      </div>{bloco_sobre_episodio(pasta)}
    </article>"""

CAPTURA_FORM = """<!-- Captura de e-mail: provedor recomendado Kit (grátis até 10 mil assinantes).
     O destino das inscrições fica num lugar só: assets/captura.js (banco do site ou Kit).
     Sem destino ligado, o envio abre e-mail estruturado para serufo@ufmg.br. -->
<script src="/assets/captura.js"></script>
<style>
.captura-form{margin-top:18px;text-align:left;max-width:100%;box-sizing:border-box}
.captura-campos{display:flex;flex-wrap:wrap;gap:10px;max-width:100%;box-sizing:border-box}
.captura-form input[type=email],.captura-form input[type=text]{flex:1 1 220px;width:100%;min-width:0;max-width:100%;box-sizing:border-box;min-height:48px;padding:12px 16px;border-radius:999px;border:1px solid var(--border,#cbd5e1);font:inherit;background:#fff;color:#0f172a}
.captura-form button{max-width:100%;box-sizing:border-box;min-height:48px;padding:12px 24px;border-radius:999px;border:0;font:inherit;font-weight:700;cursor:pointer;background:linear-gradient(135deg,#3b82f6,#8b5cf6);color:#fff}
.captura-consent{display:flex;gap:8px;align-items:flex-start;margin-top:12px;font-size:.88rem;opacity:.92;max-width:100%;box-sizing:border-box}
.captura-consent input{margin-top:3px;flex:0 0 auto}.captura-consent span{min-width:0;overflow-wrap:break-word}
.captura-nota{font-size:.85rem;opacity:.8;margin-top:8px}
</style>
<form class="captura-form" data-captura data-origem="series" data-endpoint="" action="mailto:serufo@ufmg.br?subject=Quero%20receber%20o%20resumo%20semanal" method="post" enctype="text/plain">
  <div class="captura-campos">
    <input type="text" name="nome" placeholder="Seu nome (opcional)" autocomplete="name" aria-label="Seu nome (opcional)">
    <input type="email" name="email" placeholder="Seu melhor e-mail" autocomplete="email" required aria-label="Seu e-mail">
    <button type="submit">Quero receber</button>
  </div>
  <label class="captura-consent"><input type="checkbox" name="consentimento" required>
  <span>Autorizo o envio do resumo semanal das séries, do material de apoio dos episódios e de avisos de turmas e cursos. Sem spam; posso cancelar quando quiser.</span></label>
  <p class="captura-nota">Um e-mail por semana, com o que saiu nas séries e o material para aplicar no trabalho.</p>
</form>
<script>
(function(){
  document.querySelectorAll('form[data-captura]').forEach(function(f){
    if(f.dataset.ligado) return; f.dataset.ligado='1';
    f.addEventListener('submit',function(e){
      var email=(f.email.value||'').trim(), nome=(f.nome.value||'').trim();
      if(window.gtag) gtag('event','envio_captura',{origem:f.dataset.origem||location.pathname});
      if(window.capturaEnviar&&window.capturaEnviar(f,e,email,nome)) return;
      e.preventDefault();
      var corpo='Olá, Serufo!\\n\\nQuero receber o resumo semanal das séries, o material de apoio dos episódios e os avisos de turmas e cursos.\\n\\nNome: '+(nome||'(não informado)')+'\\nE-mail: '+email+'\\nInteresses: resumo semanal, material de apoio, turmas e cursos\\nOrigem: '+(f.dataset.origem||location.pathname)+'\\n\\nAutorizo o envio desses e-mails e sei que posso cancelar quando quiser.';
      location.href='mailto:serufo@ufmg.br?subject='+encodeURIComponent('Quero receber o resumo semanal')+'&body='+encodeURIComponent(corpo);
    });
  });
})();
</script>"""

ENCERRADAS = {"antes-de-assinar"}  # séries que já terminaram: o bloco convida para as próximas

def bloco_acompanhe(horario="8h", encerrada=False):
    if encerrada:
        titulo = "Acompanhe as próximas séries"
        texto = ("Esta série terminou. Novas séries saem todos os dias no Instagram, no Facebook, no Threads, "
                 "no LinkedIn e no X, e cada episódio entra aqui no arquivo logo após publicar. Siga para não perder:")
    else:
        titulo = "Não perca o próximo episódio"
        texto = (f"Um episódio novo por dia, às {horario}, no Instagram, no Facebook, no Threads, no LinkedIn e no X "
                 "— e cada episódio entra aqui no arquivo logo após publicar. Siga para não perder nenhum:")
    return f"""  <section class="acompanhe" id="captura">
    <h2>{titulo}</h2>
    <p>{texto}</p>
    <div class="botoes">
      <a class="btn" href="https://www.instagram.com/serufo/" target="_blank" rel="noopener">Instagram @serufo</a>
      <a class="btn" href="https://facebook.com/1601963861" target="_blank" rel="noopener">Facebook</a>
      <a class="btn" href="https://www.threads.net/@serufo" target="_blank" rel="noopener">Threads @serufo</a>
      <a class="btn" href="https://www.linkedin.com/in/jose-carlos-serufo-filho-01372825" target="_blank" rel="noopener">LinkedIn</a>
      <a class="btn" href="https://x.com/serufoia" target="_blank" rel="noopener">X @serufoia</a>
    </div>
    <h3 style="color:#fff;margin-top:26px">Receba o resumo semanal no seu e-mail</h3>
    <p>Toda semana: o resumo das séries, o material de apoio dos episódios e o aviso de turmas e cursos futuros. Sem spam.</p>
{CAPTURA_FORM}
    <p style="margin-top:20px">Quer isso na sua instituição? <a href="../consultoria/">Conheça a consultoria em IA para saúde</a> ou escreva para <a href="mailto:serufo@ufmg.br">serufo@ufmg.br</a>.</p>
  </section>"""

def lista_episodios_futuros(cor, itens):
    """itens: [(nº, título, data_str)]"""
    lis = "\n".join(
        f'      <li class="ep-item"><span class="n">EP {num}</span>'
        f'<span class="t">{html.escape(titulo)}</span>'
        f'<span class="d">{data}</span></li>'
        for num, titulo, data in itens)
    return f'    <ol class="ep-lista" style="--cor:{cor}">\n{lis}\n    </ol>'

# Vídeos avatar (20/12/2026) exibidos na página Avulsos: título, resumo,
# capa em ~/workspace/instagram/videos-avatar-20dez/ e link do TikTok.
VIDEOS_AVATAR = [
    ("IA na saúde: diagnóstico mais preciso, médico mais presente",
     "A IA não substitui o médico: diagnóstico apoiado por dados e menos burocracia "
     "devolvem tempo para olhar para o paciente.",
     "capa-v1.jpg", "https://www.tiktok.com/@serufo.ia/video/7721502862437666069"),
    ("IA na empresa: reunião resumida, decisão acelerada",
     "Resumo de reuniões, análise de dados e automação de tarefas repetitivas: o ganho "
     "real é a decisão estratégica mais rápida.",
     "capa-v2.jpg", "https://www.tiktok.com/@serufo.ia/video/7721503111843532053"),
    ("Na urgência, IA sem supervisão humana é risco",
     "Em urgência, cada segundo conta e cada decisão também: IA exige rigor, validação "
     "e supervisão humana o tempo todo.",
     "capa-v3.jpg", "https://www.tiktok.com/@serufo.ia/video/7721503358057450773"),
    ("3 regras antes de usar IA na sua empresa",
     "Proteja dados sensíveis, valide cada resposta e mantenha a decisão final humana.",
     "capa-v4.jpg", "https://www.tiktok.com/@serufo.ia/video/7721503599863323412"),
]

def bloco_videos_avatar(cor):
    cards = []
    for titulo, resumo, capa, link in VIDEOS_AVATAR:
        img = data_uri(os.path.join(INSTA, "videos-avatar-20dez", capa), 360)
        cards.append(f"""    <article class="episodio" style="--cor:{cor}">
      <div class="num">VÍDEO AVATAR · dez/2026</div>
      <h3>{html.escape(titulo)}</h3>
      <a href="{link}" target="_blank" rel="noopener">
        <img src="{img}" alt="Capa do vídeo: {html.escape(titulo)}" loading="lazy"
             style="display:block;width:min(300px,80%);margin:14px auto;border-radius:16px">
      </a>
      <p>{html.escape(resumo)}</p>
      <div class="fontes"><a href="{link}" target="_blank" rel="noopener">Assistir no TikTok</a>
      · também no Instagram, Facebook, Threads, LinkedIn, X e YouTube Shorts (@serufoia)</div>
    </article>""")
    return f"""
  <section>
    <h2>Vídeos avatar</h2>
    <p class="serie-desc">Quatro vídeos curtos com o avatar metade robô, publicados em 20/12/2026.</p>
{chr(10).join(cards)}
  </section>"""


# Vídeos "médicos mais humanos" (Avulsos ep. 3): as 5 versões no YouTube Shorts.
VIDEOS_MEDICOS_HUMANOS = [
    # Ordem da listagem (31/12/2026): v3 escolhida em destaque primeiro;
    # v1/v2 recusadas (avatar desenho no rodapé) ao final, só como registro.
    (3, "914UCWNDOug", "Máquina atende rápido. Mas quem cuida de verdade é gente — versão 3 (escolhida, a melhor)", "30/12/2026"),
    (3, "iuVz0_K8ZI8", "Máquina atende rápido. Mas quem cuida de verdade é gente — versão 3 (escolhida, republicação 31/12)", "31/12/2026"),  # republicação autorizada 31/12/2026
    (4, "SqDe74KXjYY", "Quem cuida de verdade é gente — médicos mais humanos, versão 4 (jaleco)", "30/12/2026"),
    (5, "WtnUamygKE8", "Não é a IA que torna o médico mais humano — proteja o tempo devolvido — versão 5", "31/12/2026"),
    (1, "6R8kAIkgRf8", "Máquina atende rápido. Mas quem cuida de verdade é gente — versão 1 (recusada: avatar desenho no rodapé)", "30/12/2026"),
    (2, "umpfM45J1Oc", "Máquina atende rápido. Mas quem cuida de verdade é gente — versão 2 (recusada: avatar desenho no rodapé)", "30/12/2026"),
]

def bloco_videos_medicos_humanos(cor):
    cards = []
    for n, vid, titulo, data in VIDEOS_MEDICOS_HUMANOS:
        rotulo = ' · ★ ESCOLHIDA' if n == 3 else ' · RECUSADA (RODAPÉ)' if n in (1, 2) else ''
        link = f"https://youtube.com/shorts/{vid}"
        cards.append(f"""    <article class="episodio" style="--cor:{cor}">
      <div class="num">MÉDICOS MAIS HUMANOS · VERSÃO {n} DE 5{rotulo} · {data}</div>
      <h3>{html.escape(titulo)}</h3>
      <a href="{link}" target="_blank" rel="noopener">
        <img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="Capa do vídeo versão {n}: {html.escape(titulo, quote=True)}" loading="lazy"
             style="display:block;width:min(300px,80%);aspect-ratio:9/16;object-fit:cover;margin:14px auto;border-radius:16px">
      </a>
      <div class="fontes"><a href="{link}" target="_blank" rel="noopener">Assistir no YouTube Shorts</a></div>
    </article>""")
    return f"""
  <section>
    <h2>Médicos mais humanos — as 5 versões em vídeo</h2>
    <p class="serie-desc">O episódio 3 em vídeo: a versão 3 é a escolhida (a melhor, sem avatar desenho no rodapé) e vem primeiro; as versões 1 e 2, recusadas pelo avatar desenho no rodapé, ficam ao final só como registro. Todas publicadas no YouTube Shorts (@serufoia) com divulgação de conteúdo gerado por IA.</p>
{chr(10).join(cards)}
  </section>
"""

def pagina_serie(slug, serie, cor, desc, eps):
    blocos = []
    for idx, (num, titulo, pasta, data) in enumerate(eps):
        blocos.append(bloco_episodio(cor, num, titulo, pasta, data, primeiro=(idx == 0)))
    nota = ""
    if slug in NOTAS:
        nota = f'\n  <div class="nota" style="--cor:{cor}">{NOTAS[slug]}</div>'
    proximos = ""
    if slug in PROXIMOS:
        proximos = f"""
  <section>
    <h2>Próximos episódios</h2>
    <p class="serie-desc">A série continua: um episódio novo por dia, às {HORARIOS.get(slug, "8h")}. Anote as datas:</p>
{lista_episodios_futuros(cor, PROXIMOS[slug])}
  </section>"""
    return cabecalho(f"{serie} — Séries de carrosséis",
                     f"{serie}: {desc} Todos os episódios com os slides completos, deslize para ler.",
                     f"{slug}.html") + f"""<main>
  <div class="hero">
    <div class="kicker" style="color:{cor}">Série de carrosséis</div>
    <h1>{html.escape(serie)}</h1>
    <p>{html.escape(desc)} Deslize cada carrossel para ver os slides.</p>
  </div>{nota}{GUIAS.get(slug, "")}
{chr(10).join(blocos)}{bloco_videos_medicos_humanos(cor) if slug == 'avulsos' else ''}{bloco_videos_avatar(cor) if slug == 'avulsos' else ''}{proximos}
{bloco_acompanhe(HORARIOS.get(slug, "8h"), slug in ENCERRADAS)}
  <a class="voltar" href="./">← Voltar para Séries</a>
{barra_compartilhar(OG_SERIES.get(slug + ".html", (serie + " | Serufo",))[0], "https://serufo.github.io/series/" + slug + ".html")}
</main>
{JS}{JS_LIGHTBOX}""" + RODAPE

def pagina_futura(slug, serie, cor, proposta, estreia, titulos, horario="8h"):
    if slug == "ia-que-da-resultado":  # estreia dupla: eps. 1 e 2 no mesmo dia
        itens = [(i + 1, t, fmt_data(estreia + timedelta(days=max(0, i - 1))))
                 for i, t in enumerate(titulos)]
    else:
        itens = [(i + 1, t, fmt_data(estreia + timedelta(days=i)))
                 for i, t in enumerate(titulos)]
    n = len(titulos)
    return cabecalho(f"{serie} — em breve",
                     f"Em breve: {serie}. {proposta} Estreia em {fmt_data(estreia)} às {horario}, um episódio por dia.",
                     f"{slug}.html") + f"""<main>
  <div class="hero">
    <span class="selo" style="--cor:{cor}">Estreia {estreia.strftime('%d/%m/%Y')} · {horario}</span>
    <div class="kicker" style="color:{cor}">Nova série de carrosséis</div>
    <h1>{html.escape(serie)}</h1>
    <p>{html.escape(proposta)}</p>
    <div class="info-serie">
      <div class="item"><span class="rotulo">Estreia</span><span class="valor">{fmt_data(estreia)} às {horario}</span></div>
      <div class="item"><span class="rotulo">Período</span><span class="valor">{periodo(estreia, n)}</span></div>
      <div class="item"><span class="rotulo">Episódios</span><span class="valor">{n}, um por dia às {horario}</span></div>
    </div>
  </div>
  <section>
    <h2>O que vem aí</h2>
    <p class="serie-desc">Todos os episódios da série, com as datas previstas de publicação:</p>
{lista_episodios_futuros(cor, itens)}
  </section>
{bloco_acompanhe(horario)}
  <a class="voltar" href="./">← Voltar para Séries</a>
{barra_compartilhar(OG_SERIES.get(slug + ".html", (serie + " | Serufo",))[0], "https://serufo.github.io/series/" + slug + ".html")}
</main>
""" + RODAPE

def _card_publicada(slug, serie, cor, desc, eps):
    capa = data_uri(slides_da_pasta(eps[0][2])[0], 520)
    n = len(eps)
    return f"""      <article class="serie-card" style="--cor:{cor}">
        <a href="{slug}.html"><img src="{capa}" alt="Capa da série {html.escape(serie)}" loading="lazy"></a>
        <div class="info">
          <h3><a href="{slug}.html">{html.escape(serie)}</a></h3>
          <p>{html.escape(desc)}</p>
          <div class="meta">{n} episódio{'s' if n > 1 else ''} · <a href="{slug}.html">ver os carrosséis →</a></div>
        </div>
      </article>"""

def _card_futura(item):
    slug, serie, cor, proposta, estreia, titulos = item[:6]
    horario = item[6] if len(item) > 6 else "8h"
    n = len(titulos)
    capa_html = ""
    pasta = CAPA_FUTURA.get(slug)
    if pasta:
        caminho = slides_da_pasta(pasta)[0]
        if os.path.exists(caminho):
            capa_html = f'\n        <a href="{slug}.html"><img src="{data_uri(caminho, 520)}" alt="Capa da série {html.escape(serie)}" loading="lazy"></a>'
    return f"""      <article class="serie-card" style="--cor:{cor}">{capa_html}
        <div class="info">
          <span class="selo" style="--cor:{cor}">Estreia {fmt_data(estreia)} · {horario}</span>
          <h3><a href="{slug}.html">{html.escape(serie)}</a></h3>
          <p>{html.escape(proposta)}</p>
          <div class="estreia">Estreia em {fmt_data(estreia)} às {horario}</div>
          <div class="meta">{n} episódios · {periodo(estreia, n)} · <a href="{slug}.html">ver o que vem aí →</a></div>
        </div>
      </article>"""

JS_ABAS = """
<script>
(function(){
  var botoes = document.querySelectorAll('.aba-btn');
  var paineis = document.querySelectorAll('.aba-painel');
  function mostrar(id){
    var ok = false;
    paineis.forEach(function(p){ var a = p.id === 'aba-' + id; p.classList.toggle('ativo', a); if(a) ok = true; });
    if(!ok){ id = paineis[0].id.replace('aba-',''); paineis[0].classList.add('ativo'); }
    botoes.forEach(function(b){ b.classList.toggle('ativa', b.dataset.aba === id); b.setAttribute('aria-selected', String(b.dataset.aba === id)); });
  }
  botoes.forEach(function(b){ b.addEventListener('click', function(){ mostrar(b.dataset.aba); history.replaceState(null,'','#'+b.dataset.aba); }); });
  mostrar((location.hash || '').replace('#','') || botoes[0].dataset.aba);
})();
</script>
"""

def pagina_indice():
    por_tema = {tid: [] for tid, _, _ in TEMAS}
    for item in SERIES:
        por_tema.setdefault(TEMA_DA_SERIE.get(item[0], "fundamentos"), []).append(_card_publicada(*item))
    for item in FUTURAS:
        por_tema.setdefault(TEMA_DA_SERIE.get(item[0], "fundamentos"), []).append(_card_futura(item))
    botoes = "\n".join(
        f'    <button type="button" class="aba-btn" data-aba="{tid}" role="tab" aria-selected="false">{html.escape(nome)}</button>'
        for tid, nome, _ in TEMAS)
    paineis = []
    cab_emp = """    <style>\n  .cab-empresarial{display:flex;gap:24px;align-items:center;background:var(--card);border:1px solid var(--border);border-left:6px solid #84cc16;border-radius:var(--radius);padding:22px;margin:14px 0 22px;box-shadow:var(--shadow)}
  .cab-empresarial img{width:190px;max-width:42vw;aspect-ratio:4/5;object-fit:cover;border-radius:12px;flex:0 0 auto}
  .cab-empresarial .foto-escura{display:none}
  [data-theme="dark"] .cab-empresarial .foto-clara{display:none}
  [data-theme="dark"] .cab-empresarial .foto-escura{display:block}
  .cab-empresarial h2{margin:0 0 8px;font-size:1.35rem}
  .cab-empresarial p{color:var(--muted);margin:0;line-height:1.55}
  @media(max-width:640px){.cab-empresarial{flex-direction:column;align-items:flex-start;gap:16px;padding:18px}.cab-empresarial img{width:160px}}\n    </style>\n    <div class="cab-empresarial">
      <img class="foto-clara" src="__FOTO_CLARA__" alt="Serufo de terno moderno, metade do rosto robô cromado, em ambiente claro" loading="lazy">
      <img class="foto-escura" src="__FOTO_ESCURA__" alt="Serufo de terno moderno, metade do rosto robô cromado, em ambiente escuro" loading="lazy">
      <div>
        <h2>IA que dá resultado, com quem já fez</h2>
        <p>Serufo é professor e pesquisador em inteligência artificial (doutor pela UFMG) e desenvolve projetos que geram resultado muito além da saúde: construção civil, telecomunicações, área jurídica — fiscal, tributária e previdenciária —, jogos eletrônicos e desenvolvimento de software. Nesta aba, inovação e empreendedorismo sem complicação, com método: do problema ao retorno, um episódio por dia às 12h30.</p>
      </div>
    </div>
"""
    cab_emp = cab_emp.replace("__FOTO_CLARA__", data_uri(os.path.join(os.path.dirname(OUT), "assets", "serufo-empresarial-claro.jpg"), 560, 80))
    cab_emp = cab_emp.replace("__FOTO_ESCURA__", data_uri(os.path.join(os.path.dirname(OUT), "assets", "serufo-empresarial-escuro.jpg"), 560, 80))
    for tid, nome, desc in TEMAS:
        paineis.append(f"""  <section class="aba-painel" id="aba-{tid}" role="tabpanel">
    <p class="aba-desc">{html.escape(desc)}</p>
{cab_emp if tid == "empresarial" else ""}
    <div class="grade">
{chr(10).join(por_tema.get(tid, []))}
    </div>
  </section>""")
    return cabecalho("Séries de carrosséis",
                     "Arquivo das séries de carrosséis do Serufo sobre IA, por tema: saúde e dados, IA empresarial, engenharia de IA, carreira e governança e fundamentos.",
                     "") + f"""<main>
  <div class="hero">
    <div class="kicker">Arquivo de carrosséis</div>
    <h1>Séries</h1>
    <p>Todas as séries sobre inteligência artificial, separadas por tema. Escolha uma aba, abra uma série e deslize os slides de cada episódio, sem sair da página. Grade diária: 8h série principal, 11h técnica, 12h30 empresarial, 14h carreira, 17h saúde e gestão e 19h vídeo IA sem complicação.</p>
  </div>
  <div class="abas" role="tablist" aria-label="Séries por tema">
{botoes}
  </div>
{chr(10).join(paineis)}
{bloco_acompanhe()}
{barra_compartilhar(OG_SERIES[""][0], "https://serufo.github.io/series/")}
</main>
{JS_ABAS}""" + RODAPE

def main():
    os.makedirs(OUT, exist_ok=True)
    gerados = []
    for slug, serie, cor, desc, eps in SERIES:
        faltando = [p for _, _, pasta, _ in eps for p in slides_da_pasta(pasta)
                    if not os.path.exists(p)]
        if faltando:
            print("FALTANDO:", faltando); continue
        caminho = os.path.join(OUT, f"{slug}.html")
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(_tema(pagina_serie(slug, serie, cor, desc, eps)))
        gerados.append(caminho)
    for item in FUTURAS:
        slug = item[0]
        caminho = os.path.join(OUT, f"{slug}.html")
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(_tema(pagina_futura(*item)))
        gerados.append(caminho)
    indice = os.path.join(OUT, "index.html")
    with open(indice, "w", encoding="utf-8") as f:
        f.write(_tema(pagina_indice()))
    gerados.append(indice)
    # remove páginas antigas por episódio (formato anterior, sem link)
    for nome in os.listdir(OUT):
        if "-ep" in nome and nome.endswith(".html"):
            with open(os.path.join(OUT, nome), encoding="utf-8", errors="ignore") as f:
                if 'http-equiv="refresh"' in f.read(4000):
                    continue  # redirecionamento para a página da série (SEO): manter
            os.remove(os.path.join(OUT, nome))
            print("removido (formato antigo):", nome)
    for c in sorted(gerados):
        print(f"{os.path.getsize(c)/1024:8.0f} KB  {os.path.relpath(c, OUT)}")

if __name__ == "__main__":
    main()

    # páginas regeradas perdem o botão de conta e os comentários: põe de volta
    import aplicar_conta_menu, aplicar_interacoes
    _feitos = [a for a in aplicar_interacoes.paginas() if aplicar_interacoes.aplicar(a)]
    aplicar_conta_menu.rodar()
    import subprocess, sys as _sys  # e o link da política de privacidade no rodapé
    subprocess.run([_sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aplicar_privacidade.py')], check=False)
