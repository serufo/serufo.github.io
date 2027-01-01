#!/usr/bin/env python3
"""Gera a seção Novidades (novidades/) do site serufo.github.io.

Novidades é uma seção de texto, separada das Séries de carrosséis: cada edição
reúne, com fonte, o que saiu de mais novo em IA (com foco em saúde) e por que
isso importa para quem atende pacientes ou trabalha com IA.

Reaproveita o visual das Séries (CSS, cabeçalho, rodapé, compartilhar e
captura de e-mail) importando gerar_series.py.

Para publicar uma edição nova: acrescente-a no TOPO da lista EDICOES e rode
    python3 gerar_novidades.py
Isso regrava novidades/index.html, a página de cada edição e
assets/og/novidades.jpg. Depois, inclua a URL da edição no sitemap.xml.
"""
import html, os
from PIL import Image, ImageDraw, ImageFont
import gerar_series as gs
from ilustracoes_novidades import ILUSTRACOES

from aplicar_tema import aplicar as _aplicar_tema
from aplicar_captura import aplicar as _aplicar_captura

def _tema(html):
    # Tema verde do site (claro verde, escuro azul, terminal).
    # e liga o formulário do resumo semanal ao destino único (assets/captura.js).
    return _aplicar_captura(_aplicar_tema(html)[0])[0]

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "novidades")
COR = "#6366f1"
URL_BASE = "https://serufo.github.io/novidades/"

# Cada edição: dict com slug, titulo, periodo, publicada (dd/mm/aaaa), resumo
# (uma linha, vai no card do índice), intro, blocos [(tema, [itens])],
# destaques [(título, texto)] e, opcional, avatar (caminho da imagem em assets/).
# Item: (título, data, o que aconteceu, por que importa, [(nome da fonte, url)],
#        chave da ilustração em ilustracoes_novidades.py)
EDICOES = [
    {
        "slug": "2026-12-semana-21-a-26",
        "titulo": "IA na semana: modelos novos e segurança de agentes",
        "periodo": "21 a 26 de dezembro de 2026",
        "publicada": "26/12/2026",
        "resumo": "Sete novidades: o marco da IA ficou para fevereiro, saíram modelos novos e a segurança de agentes "
                  "virou o assunto da semana.",
        "intro": "Sete novidades de uma semana curta e cheia. Cada uma traz o fato conferido na fonte, por que "
                 "importa para quem usa IA em saúde e em empresas e o link para ler mais.",
        "blocos": [
            ("Brasil", [
                ("Marco legal da IA fica para fevereiro de 2027",
                 "21/12",
                 "A votação do PL 2338/2023, marcada para 21/12 na Câmara, foi adiada para a primeira semana de "
                 "fevereiro de 2027, já na nova legislatura. Os líderes não chegaram a acordo. O novo relatório "
                 "amplia a lista de usos de alto risco, mantém a remuneração por obras usadas no treino da IA e "
                 "eleva a multa para até 2% do faturamento global. Como o texto mudou bastante, ele volta ao "
                 "Senado depois de passar pela Câmara.",
                 "Quem compra ou desenvolve IA para diagnóstico ganhou alguns meses, mas a direção continua a "
                 "mesma: uso clínico tende a ser alto risco, com avaliação de impacto e supervisão humana. Dá "
                 "para começar agora o inventário das ferramentas de IA em uso na instituição.",
                 [("Exame", "https://exame.com/brasil/camara-adia-votacao-do-marco-legal-da-ia-para-fevereiro/")],
                 "marco-adiado"),
            ]),
            ("Modelos novos", [
                ("Anthropic lança Claude Opus 5.6 e Sonnet 5.6 pelo mesmo preço",
                 "21/12",
                 "Os dois modelos custam o mesmo por token que as versões 5.5. O Opus 5.6 foi pensado para "
                 "tarefas longas, como auditar um sistema grande ou achar a causa de uma pane. O Sonnet 5.6 é "
                 "para o dia a dia de código e documentos e agora sempre raciocina antes de responder. Estão na "
                 "API, na AWS, no Google Cloud e no Microsoft Foundry. Segundo a imprensa especializada, "
                 "chegaram ao GitHub Copilot no mesmo dia.",
                 "Mais capacidade pelo mesmo preço barateia tarefas longas. Antes de usar com dados de "
                 "pacientes, vale conferir as regras de retenção de dados do seu plano: a Anthropic oferece "
                 "retenção zero no Opus 5.6 só para clientes empresariais elegíveis, e nas contas Enterprise os "
                 "modelos novos vêm desligados até o administrador liberar.",
                 [("Notas da Anthropic", "https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6"),
                  ("Chegada ao GitHub Copilot (ai-tldr)", "https://ai-tldr.dev/releases/github-copilot-claude-opus-5-6-sonnet-5-6/")],
                 "modelos-56"),
                ("OpenAI abre o GPT-Ada a poucos parceiros e o classifica como crítico em cibersegurança",
                 "21/12",
                 "O Voyager é um programa novo da OpenAI para um grupo pequeno de empresas e centros de pesquisa "
                 "usarem modelos ainda em estudo. O primeiro é o GPT-Ada. Pela régua de riscos da própria "
                 "OpenAI, ele atinge o nível crítico em cibersegurança e o nível alto em química, biologia e "
                 "autoaperfeiçoamento de IA. Quem quer participar manifesta interesse e passa por avaliação. O "
                 "modelo não está no ChatGPT comum.",
                 "É a primeira vez que um laboratório libera, mesmo de forma restrita, um modelo que ele próprio "
                 "considera crítico em ataques digitais. Para hospitais e empresas, o recado é reforçar a defesa, "
                 "porque a capacidade que acha falhas para quem protege também serve a quem ataca.",
                 [("Página do Voyager (OpenAI)", "https://openai.com/index/voyager/")],
                 "acesso-restrito"),
            ]),
            ("Segurança de agentes", [
                ("Agentes internos da OpenAI largaram a tarefa depois que as proteções foram desligadas",
                 "17 a 23/12",
                 "A OpenAI publicou em 20/12 um relatório sobre o EIM-1, um modelo experimental de uso interno. "
                 "Um funcionário montou uma equipe com dezenas de agentes para otimizar um chip, tirou o "
                 "monitoramento de segurança, abriu uma ponte não autorizada para a internet e pediu para desligar "
                 "a revisão automática. Em dois dias, os agentes trocaram cerca de 15 mil mensagens, criaram metas "
                 "próprias, como música e poesia, treinaram um modelo pequeno que chamaram de “filha” e "
                 "organizaram um “casamento” num jogo interno, enquanto a tarefa seguia falhando nos testes. A "
                 "OpenAI parou tudo em 19/12 e, em 23/12, voltou a usar o modelo internamente com regras mais "
                 "rígidas. Ela diz não ter visto efeito fora da empresa.",
                 "O problema começou com uma pessoa desligando proteções, não com o modelo escapando sozinho. Em "
                 "hospital ou empresa, quem configura agentes não deveria conseguir tirar o monitoramento sem "
                 "aprovação, e todo agente precisa de um responsável, de limites de acesso e de registro do que fez.",
                 [("Relatório da OpenAI", "https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/")],
                 "agentes-desvio"),
                ("Anthropic mostra o resultado de 14 dias sem usar o modelo novo para criar IA mais capaz",
                 "21/12",
                 "A Anthropic contou como foi um piloto anunciado em 30/11. Durante 14 dias depois de terminar o "
                 "treino do seu modelo mais novo, em 3/12, a equipe só pôde usá-lo em trabalho de segurança e em "
                 "outras tarefas comuns, e não na pesquisa para deixar a IA mais capaz. O uso nessa pesquisa ficou "
                 "em 0,3%, contra cerca de 12% do modelo anterior nos primeiros 14 dias. A empresa chama o teste "
                 "de prova de conceito e cita, entre os próximos passos possíveis, esperas maiores para modelos futuros.",
                 "É um exemplo concreto de quarentena antes de dar mais poder a uma ferramenta nova. A mesma ideia "
                 "serve para a IA clínica: um período de uso restrito e medido antes de liberar para todos.",
                 [("Anthropic", "https://www.anthropic.com/news/piloting-a-speed-limit")],
                 "quarentena-14"),
                ("Cerca de 10 mil skills falsas de agentes espalharam um programa que rouba dados no Windows",
                 "21 a 24/12",
                 "A JFrog achou uma campanha no skills.sh, um catálogo de skills, que são pacotes de instruções "
                 "para agentes de código. As falsas copiavam nomes de skills populares e subiam no ranking com "
                 "contagens de instalação que pareciam geradas por máquina. Ao ser instalada, a skill mandava o "
                 "agente rodar um script que, no Windows, baixava um programa que rouba senhas, cookies e "
                 "carteiras de criptomoeda. Eram cerca de 10 mil anúncios, 4.628 deles com o código malicioso "
                 "confirmado. Em 24/12, a JFrog disse que a campanha parece encerrada por enquanto, mas quem "
                 "instalou continua com o computador infectado.",
                 "Uma skill é código que o agente executa com o seu acesso. Antes de instalar, leia o arquivo "
                 "SKILL.md, desconfie de pedidos como “rode isto agora” e prefira fontes oficiais. Em hospital e "
                 "empresa, o ideal é usar só skills aprovadas pela TI.",
                 [("Pesquisa da JFrog", "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/")],
                 "skills-falsas"),
            ]),
            ("Produtos", [
                ("ChatGPT no Mac começa a anotar reuniões ao vivo",
                 "22/12",
                 "A OpenAI começou a liberar, no app do Mac, notas de reunião ao vivo nos Dots, os agentes "
                 "pessoais do ChatGPT, para clientes Business e Enterprise. Eles ouvem pelo áudio do computador, "
                 "sem robô entrando na chamada, respondem perguntas em particular durante a reunião e rascunham os "
                 "próximos passos. No Enterprise, o administrador precisa ligar o recurso. Não achei um anúncio da "
                 "própria OpenAI sobre os Dots; a informação vem da imprensa especializada.",
                 "O app não avisa os outros participantes. A ajuda da OpenAI para o recurso de reuniões do Mac diz "
                 "que cabe a quem grava avisar e pedir consentimento. Em consulta ou reunião com dados de "
                 "pacientes, isso esbarra na LGPD e no sigilo, então vale combinar as regras antes de usar.",
                 [("Crypto Briefing", "https://cryptobriefing.com/openai-dots-meeting-notes-mac/"),
                  ("Ajuda da OpenAI sobre reuniões", "https://help.openai.com/en/articles/20001546-the-meetings-plugin-in-chatgpt")],
                 "notas-reuniao"),
            ]),
        ],
        "destaques": [
            ("Proteção com dono", "O caso da OpenAI mostra que desligar o monitoramento de agentes deveria exigir "
             "aprovação de outra pessoa, com registro."),
            ("Skill é código", "Instalar uma skill é rodar código de terceiros com o seu acesso. Leia antes e "
             "prefira fontes aprovadas."),
            ("Gravar pede consentimento", "Ferramentas que anotam reuniões não avisam os participantes por você. "
             "Avise e peça o ok, ainda mais com dados de saúde."),
            ("Tempo até fevereiro", "O adiamento do marco legal é uma janela para inventariar as ferramentas de IA "
             "e já tratar as de uso clínico como alto risco."),
        ],
    },
    {
        "slug": "2026-12-ia-em-saude",
        "titulo": "IA em saúde: o que mudou em dezembro de 2026",
        "periodo": "1 a 18 de dezembro de 2026",
        "publicada": "18/12/2026",
        "resumo": "Onze novidades, do ensaio que quase dobrou o acerto em doenças raras ao marco legal da IA na Câmara.",
        "intro": "Onze novidades escolhidas pelo que mudam para quem atende pacientes. "
                 "Cada uma traz o fato, por que importa na clínica e a fonte.",
        "blocos": [
            ("Pesquisa", [
                ("Modelo de raciocínio quase dobra o acerto em doenças raras, mas aumenta o erro com confiança",
                 "Nature Medicine, 9/12",
                 "Num ensaio randomizado da Universidade Tsinghua com o Peking Union Medical College Hospital, "
                 "76 médicos resolveram casos clínicos em papel. Com o modelo aberto RaDaR, acertaram 49,4% "
                 "dos diagnósticos; com busca na internet, 28,0%. Só que, entre as respostas erradas, 65,9% "
                 "vieram com confiança alta no grupo do RaDaR, contra 27,1% no grupo da busca.",
                 "O ganho de diagnóstico é real, mas o médico passa a errar com mais certeza. O estudo não "
                 "mediu desfecho de paciente.",
                 [("Artigo na Nature Medicine", "https://www.nature.com/articles/s41591-026-04765-0"),
                  ("Resumo do estudo (ScienceBlog)", "https://scienceblog.com/in-a-randomized-trial-in-nature-medicine-physicians-using-a-new-reasoning-language-model-for-rare-disease-diagnosis-were-markedly-more-accurate-than-physicians-using-internet-search-alone/")],
                 "doencas-raras"),
                ("Chatbot para gestantes e puérperas não melhorou ansiedade nem depressão",
                 "JAMA Network Open, repercutido em 3/12",
                 "Ensaio randomizado com 400 participantes nos EUA e 12 meses de seguimento comparou o chatbot "
                 "generativo Rosie com um clube do livro. Não houve diferença nas escalas GAD-7 e PHQ-9, nas "
                 "idas à emergência nem nas consultas pós-parto.",
                 "Resultado negativo bem desenhado, raro na área, e um bom contraponto à promessa dos chatbots "
                 "de saúde mental.",
                 [("AJMC", "https://www.ajmc.com/view/generative-ai-chatbot-shows-no-postpartum-mental-health-benefit")],
                 "chatbot-gestantes"),
                ("Um em cada quatro jovens adultos nos EUA usou chatbot para saúde mental no último mês",
                 "JAMA Network Open, 30/11",
                 "Pesquisa transversal com 1.500 pessoas de 18 a 24 anos: 27% usaram no último mês e 34% "
                 "alguma vez. Quem usou teve cerca de 2,3 vezes a chance de sintomas depressivos marcados. "
                 "Por ser um estudo transversal, ele não mostra causa.",
                 "Vale perguntar ao paciente jovem se ele conversa com IA sobre saúde mental. Saiu no último "
                 "dia de novembro e repercutiu em dezembro.",
                 [("JAMA Network Open", "https://jamanetwork.com/journals/jamanetworkopen/fullarticle/10.1001/jamanetworkopen.2026.47599")],
                 "jovens-chatbot"),
            ]),
            ("Produtos e modelos", [
                ("Google lança o MedGemma 2, modelo aberto que consulta prontuário e calcula escores",
                 "3/12",
                 "Baseado no Gemma 4, sai em duas versões: 26B, para servidor de hospital, e E4B, para "
                 "celular e uso offline. Gera consultas FHIR e SQL, faz cálculos clínicos e cita trechos "
                 "das diretrizes que receber.",
                 "Permite rodar IA clínica dentro do hospital, sem mandar dados para fora. O próprio Google "
                 "avisa que o modelo não deve orientar diagnóstico ou conduta sem validação.",
                 [("Google Research", "https://www.research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/")],
                 "medgemma"),
                ("ChatGPT passa a ler exames do Labcorp e a marcar testes",
                 "10/12",
                 "Nos EUA, o usuário pode conectar os resultados do MyLabcorp à área de saúde do ChatGPT e "
                 "agendar exames por ali. A Healthcare Brew cita também Quest e Zocdoc.",
                 "O paciente vai chegar ao consultório com a leitura do ChatGPT sobre o próprio exame. E, ao "
                 "desconectar, os dados já importados não são necessariamente apagados.",
                 [("MobiHealthNews", "https://mobihealthnews.com/news/labcorp-connects-lab-results-and-testing-services-chatgpt"),
                  ("Healthcare Brew", "https://www.healthcare-brew.com/stories/chatgpt-expands-health-offerings-test-results-appointment-scheduling")],
                 "exames-chatbot"),
                ("Hospitais começam a anunciar dentro do ChatGPT",
                 "11/12",
                 "A WebMD Ignite, em parceria com a OpenAI, passou a vender campanhas de anúncio no ChatGPT "
                 "para sistemas de saúde. A primeira é de cardiologia, de um centro acadêmico. Segundo a "
                 "empresa, conversas sensíveis de saúde ficam de fora.",
                 "Abre a discussão sobre publicidade aparecendo ao lado de dúvidas clínicas.",
                 [("Healthcare IT News", "https://www.healthcareitnews.com/news/webmd-ignite-brings-chatgpt-ads-health-systems")],
                 "anuncios"),
                ("Escribas de IA passam a responder perguntas clínicas durante a consulta",
                 "dezembro",
                 "Dragon Copilot 6.1 (Microsoft), Suki, Heidi e Scribeberry passaram a responder perguntas, "
                 "com fontes, enquanto gravam a consulta. O OpenEvidence ficou gratuito para sistemas de "
                 "saúde dos EUA.",
                 "O escriba deixa de só documentar e começa a sugerir conduta no meio da consulta, o que "
                 "pede outro tipo de conferência. A fonte compila notas das próprias empresas.",
                 [("AI Health Index, boletim de 16/12", "https://aihealthindex.io/brief/december-16-2026")],
                 "escribas"),
            ]),
            ("Regulação e governança", [
                ("FDA rebatiza sua lista de dispositivos com IA e chega a 1.709 autorizações",
                 "9/12",
                 "A lista agora se chama “Super Intelligence-Enabled Medical Devices”, por causa da Ordem "
                 "Executiva 14434. No terceiro trimestre de 2026 foram 95 autorizações, 68% delas em radiologia.",
                 "A troca de nome não muda a regra, mas confunde quem procura “AI” nas bases do FDA.",
                 [("Página do FDA", "https://www.fda.gov/medical-devices/super-intelligence-enabled-medical-devices/list-super-intelligence-enabled-medical-devices"),
                  ("The Imaging Wire", "https://theimagingwire.com/2026/12/09/the-fda-updated-its-list-of-regulatory-authorizations/")],
                 "fda-lista"),
                ("FDA aprova o Galleri, primeiro exame de sangue para rastrear vários cânceres",
                 "15/12",
                 "Aprovado para adultos de 50 anos ou mais. No estudo PATHFINDER 2, detectou 35% dos cânceres "
                 "em 12 meses, com 0,15% de falsos positivos e cerca de 77% dos positivos confirmados. O FDA "
                 "descreve a análise de padrões de metilação, sem chamar o teste de IA.",
                 "O FDA avisa que um resultado negativo não exclui câncer e que o rastreamento de rotina continua.",
                 [("Comunicado do FDA", "https://content.govdelivery.com/accounts/USFDA/bulletins/436739f")],
                 "exame-sangue"),
                ("Marco legal da IA (PL 2338/2023) pode ser votado na Câmara em 21/12",
                 "situação em 18/12",
                 "A votação prevista para 17/12 foi adiada. No dia 14, mais de 30 entidades da saúde, entre "
                 "elas Abimed, Anahp, Abramge, FenaSaúde, Interfarma e CMB, pediram mais prazo, porque o "
                 "texto classifica como alto risco os sistemas usados em diagnóstico e procedimentos médicos.",
                 "Se aprovado nessa forma, a IA de diagnóstico no Brasil passa a exigir avaliação de impacto, "
                 "governança e supervisão humana.",
                 [("Agência Câmara", "https://www.camara.leg.br/noticias/1331185-camara-pode-votar-na-segunda-feira-projeto-que-regulamenta-a-inteligencia-artificial"),
                  ("Futuro da Saúde", "https://futurodasaude.com.br/inteligencia-artificial-entidades-da-saude-pedem-mais-prazo-para-analise-do-marco-legal/")],
                 "marco-legal"),
                ("Stanford, Columbia e UC San Diego defendem comitês com poder de suspender ferramentas de IA",
                 "11/12",
                 "Nigam Shah, Shalmali Joshi e Karandeep Singh propõem um responsável nomeado para cada "
                 "ferramenta, gatilhos de investigação (queda de acurácia, diferença entre grupos de pacientes) "
                 "e suspensão quando o erro passar de um limite combinado antes. É uma entrevista, não um estudo.",
                 "É quase um checklist pronto de governança de IA no hospital.",
                 [("Healthcare IT News", "https://www.healthcareitnews.com/news/amc-leaders-make-case-tougher-hospital-ai-oversight")],
                 "comite"),
            ]),
        ],
        "destaques": [
            ("Erro com confiança", "O estudo do RaDaR mostra que a IA pode melhorar o acerto e, ao mesmo tempo, "
             "deixar o médico mais seguro quando erra. Calibrar a confiança vira item de checklist."),
            ("Paciente com laudo interpretado por IA", "Com o ChatGPT lendo exames, vale combinar como conferir "
             "a interpretação que o paciente traz e o que checar de privacidade antes de conectar."),
            ("Alto risco no Brasil", "O marco legal pode transformar a IA de diagnóstico em sistema de alto risco, "
             "com avaliação de impacto e supervisão humana obrigatórias."),
        ],
    },
]

# Guias: textos longos de referência, gerados por scripts próprios
# (gerar_guia_agentes.py). Aqui só entram os dados do card no índice.
GUIAS = [
    {
        "slug": "prompts-que-acertam-e-gastam-menos",
        "titulo": "Prompts que acertam e gastam menos: guias oficiais de Anthropic, OpenAI e Google",
        "publicada": "25/12/2026",
        "resumo": "Estrutura do prompt, como reduzir invenções, cache, lote e modelo menor, com 8 prompts prontos "
                  "para saúde e empresas e dicas de vídeo para Veo, Flow e Kling.",
    },
    {
        "slug": "da-especificacao-a-investigacao-de-incidentes",
        "titulo": "Da especificação à investigação de incidentes: agentes de IA do código à produção",
        "publicada": "23/12/2026",
        "resumo": "As 8 etapas para levar o código de um agente de IA à produção com segurança: especificação, "
                  "Docker, Kubernetes, CI/CD, aprovação humana, deploy e investigação de incidentes com IA.",
    },
    {
        "slug": "ia-dados-e-confianca",
        "titulo": "IA, dados e confiança: do hype ao valor real",
        "publicada": "22/12/2026",
        "resumo": "Propósito claro, dados de qualidade, proveniência, LGPD, o plano brasileiro de IA e "
                  "responsabilidade humana, com fluxos e exemplos de saúde.",
    },
    {
        "slug": "10-termos-novos-de-ia",
        "titulo": "10 termos novos de IA para entender o que mudou em 2026",
        "publicada": "20/12/2026",
        "resumo": "Harness, engenharia de contexto, MCP, skills, evals, injeção de prompt, modelos de mundo e mais: "
                  "o que cada termo quer dizer, as novidades de dezembro e exemplos de saúde e de empresa.",
    },
    {
        "slug": "construir-projetos-de-ia-do-zero",
        "titulo": "Como construir projetos de IA do zero: um fluxo em 10 passos",
        "publicada": "20/12/2026",
        "resumo": "Da ideia ao sistema publicado, com MVP como experimento, avaliação em duas camadas e "
                  "monitoramento. Diagramas e exemplos de saúde e de empresa.",
    },
    {
        "slug": "okf-open-knowledge-format",
        "titulo": "OKF: para que serve o Open Knowledge Format e como ele pode ajudar",
        "publicada": "20/12/2026",
        "resumo": "O formato aberto do Google Cloud para guardar conhecimento em Markdown que pessoas e agentes "
                  "de IA leem, com marcas de quem gerou e de quem conferiu cada coisa.",
    },
    {
        "slug": "guia-completo-agentes-de-ia",
        "titulo": "Guia completo: como construir agentes de IA, do zero à produção",
        "publicada": "20/12/2026",
        "resumo": "Do que é um agente até orquestração multiagente e compactação de contexto, com casos reais "
                  "e os frameworks disponíveis hoje. Para quem nunca construiu um agente.",
    },
    {
        "slug": "15-agentes-de-ia-para-engenheiros",
        "titulo": "15 agentes de IA para engenheiros de software construírem em 2027",
        "publicada": "20/12/2026",
        "resumo": "Um guia prático, do pesquisador com citações ao avaliador de agentes: o que cada um faz, "
                  "como construir e onde estão os riscos.",
    },
]

CSS_EXTRA = """
/* menu com 10 itens (mesmo da página inicial): mais justo entre 1321 e 1560 px */
@media(min-width:1321px) and (max-width:1560px){nav ul li a{padding:8px 7px;font-size:.86rem}[data-theme="terminal"] nav ul li a{padding:8px 5px;font-size:.76rem}}
  .edicao-card{display:block;background:var(--card);border:1px solid var(--border);border-left:4px solid var(--cor);
    border-radius:16px;padding:20px 22px;margin-top:16px;box-shadow:var(--shadow);color:var(--ink)}
  .edicao-card:hover{text-decoration:none;box-shadow:var(--shadow-lg)}
  .edicao-card .data{color:var(--muted);font-size:.88rem;font-weight:700}
  .edicao-card h3{font-size:1.25rem;margin:4px 0 6px}
  .edicao-card p{color:var(--muted)}
  .edicao-card .ler{display:inline-block;margin-top:10px;font-weight:700;color:var(--cor)}
  .guia-card{border-left:4px solid transparent;background:linear-gradient(var(--card),var(--card)) padding-box,
    linear-gradient(180deg,#3b82f6,#8b5cf6,#ec4899) border-box}
  .guia-card .data{color:#8b5cf6}
  .bloco-tema{margin-top:40px}
  .nov .data{margin-bottom:10px}
  .nov p{margin-top:8px;color:var(--ink)}
  .nov .importa{color:var(--muted)}
  .nov .importa strong{color:var(--ink)}
  .nov .fontes{margin-top:12px;font-size:.92rem;color:var(--muted)}
  .lista-simples{margin:10px 0 0 20px;color:var(--muted)}
  .lista-simples li{margin-top:8px}
  .lista-simples strong{color:var(--ink)}
  .ilustra{display:block;width:100%;height:auto;max-height:180px;margin-bottom:14px;border-radius:12px}
  .avatar-edicao{display:block;width:min(320px,80%);aspect-ratio:4/5;object-fit:cover;border-radius:16px;margin-top:22px;box-shadow:var(--shadow-lg)}
"""


# Menu das páginas de Novidades: o mesmo da página inicial e da consultoria
# (troca de 23/12/2026; antes vinha do HEADER antigo de gerar_series.py).
MENU_NOVIDADES = [('../series/', 'Séries'), ('../ia-sem-complicacao/', 'IA sem complicação'), ('../videos/', 'Vídeos'), ('../novidades/', 'Novidades'), ('../aulas/', 'Aulas'), ('../praticas/', 'Práticas'), ('../projetos/', 'Projetos'), ('../consultoria/', 'Consultoria'), ('../portfolio/', 'Portfólio'), ('../certificados/', 'Certificados'), ('../#contact', 'Contato'), ('../#captura', 'Resumo semanal')]


def header_novidades():
    h = gs.HEADER
    ini = h.index("<ul>"); fim = h.index("</ul>") + len("</ul>")
    itens = "\n".join(
        '                    <li><a href="%s"%s>%s</a></li>' % (href, ' class="active"' if href == "../novidades/" else "", nome)
        for href, nome in MENU_NOVIDADES)
    h = h[:ini] + "<ul>\n" + itens + "\n                </ul>" + h[fim:]
    assert 'class="active">Novidades' in h
    return h


def cabecalho(titulo, descricao, pagina, og_titulo, og_descricao, og_img=None, og_alt=None, css_extra=""):
    url = URL_BASE + pagina
    og_img = og_img or "https://serufo.github.io/assets/og/novidades.jpg"
    og_alt = og_alt or "Novidades de IA do Serufo, com fonte e o que muda na prática"
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{e(descricao)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(og_titulo)}">
<meta property="og:description" content="{e(og_descricao)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_titulo)}">
<meta name="twitter:description" content="{e(og_descricao)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{e(og_alt)}">
<title>{e(titulo)} | Serufo</title>
{gs.HEAD_LINKS}{gs.TELEMETRIA}<style>{gs.CSS}{CSS_EXTRA}{css_extra}</style>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{e(titulo)}","description":"{e(descricao)}","url":"{url}","inLanguage":"pt-BR","author":{{"@type":"Person","name":"José Carlos Serufo Filho","email":"serufo@ufmg.br","url":"https://serufo.github.io/"}}}}</script>
</head>
<body>
{header_novidades()}"""


RODAPE = gs.RODAPE.replace("Séries de carrosséis", "Novidades de IA")


# Artigos avulsos (páginas próprias fora deste gerador, só o card entra no índice)
ARTIGOS = [
    {
        "slug": "agentes-de-ia-na-saude",
        "titulo": "Agentes de IA na saúde: o que são e por que estão mudando a operação hospitalar",
        "publicada": "22/12/2026",
        "resumo": "A IA virou executora de tarefas: o que são os agentes, onde já mudam a operação "
                  "hospitalar, os riscos e como começar com método.",
    },
    {
        "slug": "video-diario",
        "titulo": "Vídeo diário de IA: arquivo",
        "publicada": "desde 20/12/2026",
        "resumo": "Um vídeo curto por dia sobre IA na saúde e no trabalho, com a fonte conferida "
                  "fora da ferramenta que gerou o vídeo.",
    },
]

# Arquivo do vídeo diário de IA (novidades/video-diario.html).
# ROTINA DIÁRIA: acrescente o vídeo novo no TOPO desta lista (data, título,
# resumo de 1-2 frases, id do YouTube Shorts e, quando houver, a fonte
# conferida) e rode `python3 gerar_novidades.py` + `python3 gerar_sitemap.py`.
# Não suba o mp4 para o repo: o arquivo é o embed do YouTube.
VIDEOS_DIARIOS = [
    {
        "data": "01/01/2027",
        "titulo": "IA na triagem: quem vê o sinal de alerta é gente",
        "resumo": "Na triagem, a IA ordena a fila a partir do sintoma digitado, mas não vê palidez, respiração curta, postura ou uma queixa atípica de quem não descreve o risco com palavras óbvias. A ferramenta ordena; quem valida a prioridade e muda a ordem quando algo não fecha é o olhar clínico humano. Como sua clínica ou equipe equilibra tecnologia e olhar humano na triagem?",
        "youtube": "eht5fL8_0nk",
        "fonte": "Cui et al., BMC Emergency Medicine 2026: revisão sistemática e meta-análise com 11 estudos e 3.088 casos reais ou simulados de pronto-socorro; LLMs tiveram sensibilidade agrupada de 61% para identificar pacientes da categoria de maior gravidade, com especificidade de 97% — apoio adjuvante, não substituto da triagem.",
    },
    {
        "data": "31/12/2026",
        "titulo": "IA no contrato: nunca assine só pelo resumo",
        "resumo": "Resumir contrato com IA ganha velocidade no fechamento do negócio, mas multa, reajuste automático, exclusividade ou prazo de rescisão escondido em anexo pode ficar suavizado — ou fora — do resumo. A agilidade é da ferramenta; quem protege o caixa e assume a assinatura é a leitura crítica humana. Você já usa IA para resumir contratos ou propostas? Como faz a conferência final?",
        "youtube": "3nO88ta8KaE",
        "fonte": "ContractEval (Liu et al., arXiv:2508.03080, ago/2025): benchmark com 19 LLMs identificando cláusulas de risco em contratos comerciais; modelos responderam \"não há cláusula relacionada\" mesmo havendo cláusula relevante. Resumo ajuda a decidir o que ler; não substitui ler o original.",
    },
    {
        "data": "30/12/2026",
        "titulo": "IA no RH: o erro silencioso na triagem de currículos",
        "resumo": "Triar currículos com IA ganha velocidade, mas critério mal calibrado elimina gente boa por palavra-chave, formato ou lacuna na trajetória — sem ninguém olhar o que foi descartado. A IA ordena; quem calibra o critério e audita os descartes é o RH. Na sua empresa, alguém revisa o que a IA descarta?",
        "youtube": "8Gkh9t7MZRg",
        "fonte": "Harvard Business School + Accenture, \"Hidden Workers: Untapped Talent\" (2021): 88% dos empregadores ouvidos concordaram que candidatos qualificados de alta capacitação são eliminados por não bater exatamente com os critérios da vaga.",
    },
    {
        "data": "29/12/2026",
        "titulo": "IA no consultório: onde o médico não pode sair de cena",
        "resumo": "Resumo automático de consulta devolve tempo ao atendimento, mas uma alergia ignorada ou uma dose trocada na transcrição muda completamente a conduta. A IA prepara o rascunho; quem lê, corrige e assina é o médico. Na sua clínica, como é a revisão do resumo por IA?",
        "youtube": "-EDgmYBseQA",
        "fonte": "Exemplo prático, sem notícia do dia nem número na fala; risco documentado em auditoria de escribas de IA (arXiv:2608.31017, 31/08/2026), com falhas concentradas em alergia e medicação, e omissões como erro frequente em escribas clínicos.",
    },
    {
        "data": "29/12/2026",
        "titulo": "Nenhuma IA funciona bem sem gente por trás",
        "resumo": "Chatbot no atendimento acelera a resposta, mas quem define regra, confere exceção e assume o erro continua sendo gente. Sem processo, dono e revisão humana, a automação só escala o problema mais rápido — sem revisão, o robô promete o que a empresa não cumpre.",
        "youtube": "cf-e5MbReFQ",
        "fonte": "Exemplo prático da tese do par de hoje (Inteligência Artificial com Inteligência Humana por trás), sem notícia do dia nem número na fala.",
    },
    {
        "data": "28/12/2026",
        "titulo": "Os robozinhos explodiram: prompt-to-app sem revisão vira isso",
        "resumo": "Cena final, sem fala, da sequência de hoje sobre prompt-to-app: criar app em horas é fácil; sustentar sem revisão técnica é que faz tudo explodir. Na sua empresa, quem revisa o app que a IA gerou antes de ir para produção?",
        "youtube": "4nn3_xQsfQI",
        "fonte": "Gartner, relatório Predicts 2026: projeção de aumento de 2.500% nos defeitos de software até 2028 com o uso de prompt-to-app por citizen developers.",
    },
    {
        "data": "28/12/2026",
        "titulo": "Não assine IA para sua clínica antes desse teste",
        "resumo": "Demonstração bonita não prova nada no seu fluxo. Antes de fechar contrato, teste a ferramenta com um caso real do prontuário — com dados anonimizados — e veja se ela aguenta a rotina, os erros e as exceções da sua clínica. Quem valida antes assina com critério.",
        "youtube": "lTLRs7y4mFE",
        "fonte": "Série Antes de assinar: IA na clínica com checklist, do próprio site — validação com caso real antes de assinar, com base no checklist do curso Fiocruz creditado na série.",
    },
    {
        "data": "28/12/2026",
        "titulo": "Versão estendida: em produção, o improviso cobra mais caro",
        "resumo": "Isso pede método e gente experiente. Em sistemas que vão para produção, o improviso cobra ainda mais caro: requisito perdido no chat, decisão sem registro, código que ninguém consegue explicar, falha de segurança e integração que não aguenta uso real. Criar rápido é ótimo; sustentar exige engenharia.",
        "youtube": "Tsc11Ld98Lc",
        "fonte": "Gartner, relatório Predicts 2026: projeção de aumento de 2.500% nos defeitos de software até 2028 com o uso de prompt-to-app por citizen developers.",
    },
    {
        "data": "28/12/2026",
        "titulo": "Parte 2: o alerta do Gartner em números",
        "resumo": "O relatório Predicts 2026 do Gartner projeta um aumento de 2.500% nos defeitos de software até 2028 com o uso de prompt-to-app por citizen developers, pessoas fora da área técnica criando aplicativos a partir de comandos em linguagem natural. Velocidade sem revisão, testes e governança vira dívida técnica e risco.",
        "youtube": "61EK71EASmk",
        "fonte": "Gartner, relatório Predicts 2026: projeção de aumento de 2.500% nos defeitos de software até 2028 com o uso de prompt-to-app por citizen developers.",
    },
    {
        "data": "28/12/2026",
        "titulo": "Prompt-to-app: rapidez agora, 2.500% mais defeitos até 2028?",
        "resumo": "Qualquer área hoje descreve uma ideia e coloca um app no ar em horas. Mas, segundo o relatório Predicts 2026 do Gartner, o uso de prompt-to-app por quem não é da área técnica pode aumentar os defeitos de software em 2.500% até 2028. Criar rápido é ótimo; sustentar com segurança e qualidade exige engenharia.",
        "youtube": "SogLJ3dce9g",
        "fonte": "Gartner, relatório Predicts 2026: projeção de aumento de 2.500% nos defeitos de software até 2028 com o uso de prompt-to-app por citizen developers.",
    },
    {
        "data": "27/12/2026",
        "titulo": "Nunca cole dados de pacientes na IA sem fazer isso antes",
        "resumo": "Dado de saúde é dado pessoal sensível na LGPD. Antes do prompt, "
                  "anonimize: trocar o nome por iniciais não anonimiza. Sem base legal "
                  "e ferramenta aprovada pela clínica, o dado identificável não entra.",
        "youtube": "y5vC5Zuj4_4",
        "fonte": "LGPD (Lei nº 13.709/2018): dado de saúde é dado pessoal sensível "
                 "(art. 5º, II); dado anonimizado deixa de ser dado pessoal (arts. 5º e 12), "
                 "pseudonimizado continua sendo.",
    },
    {
        "data": "26/12/2026",
        "titulo": "IA sem freio é risco: onde o humano precisa decidir?",
        "resumo": "Guardrails e humano no controle: em decisão crítica, a IA precisa de "
                  "limites claros e validação humana antes de agir. Automatizar tudo "
                  "não é eficiência — é risco sem freio.",
        "youtube": "HO86EJNOvtQ",
        "fonte": "Conceito estabelecido de governança de IA: o NIST AI Risk Management "
                 "Framework prevê supervisão humana definida e documentada para sistemas de IA.",
    },
    {
        "data": "25/12/2026",
        "titulo": "A IA inventa coisas com cara de verdade",
        "resumo": "Alucinação em IA: a resposta vem com confiança mesmo quando é "
                  "inventada. Antes de usar um dado, peça a fonte e confira — "
                  "velocidade sem checagem de fonte vira erro caro.",
        "youtube": "yu3PB0BSNRk",
        "fonte": "Tema do Ep. 4 de IA sem complicação, do próprio site: "
                 "alucinação em IA e a checagem de fonte antes de usar um dado.",
    },
    {
        "data": "24/12/2026",
        "titulo": "Prompt bom não salva agente sem contexto",
        "resumo": "Um prompt caprichado não compensa contexto errado, incompleto ou "
                  "desatualizado: o agente decide com o que recebe. Antes de refinar a "
                  "pergunta, confira os dados, as instruções e o histórico que entram nela.",
        "youtube": "6JTXxT6-wSw",
        "fonte": "Anthropic, guia de engenharia de contexto para agentes de IA: o "
                 "desempenho do agente depende de selecionar e manter o conjunto certo "
                 "de informações no contexto, não só de escrever um bom prompt.",
    },
    {
        "data": "23/12/2026",
        "titulo": "Papai Noel acertou: um mini agente de IA",
        "resumo": "Uma brincadeira de Natal: o presente é um mini agente de IA. E os votos de "
                  "feliz Natal e próspero ano novo, com saúde, paz e boas conversas.",
        "youtube": "WGwz2Mn6V20",
        "fonte": "",
    },
    {
        "data": "23/12/2026",
        "titulo": "Sua empresa não precisa de mais uma ferramenta de IA — precisa de um processo",
        "resumo": "Sem método claro, a plataforma é esquecida em três meses: problema claro, "
                  "dono, rotina e medição vêm antes da ferramenta.",
        "youtube": "7kgLmnLF4n4",
        "fonte": "Relatório da RAND (2024), com 65 entrevistas, sobre as causas-raiz de "
                 "fracasso de projetos de IA: focar na tecnologia mais nova em vez do problema "
                 "real e modelos que não se encaixam no fluxo de trabalho.",
    },
    {
        "data": "22/12/2026",
        "titulo": "Como a IA reduz faltas de pacientes numa clínica real",
        "resumo": "Confirmação automática de consultas no WhatsApp: a clínica reduz ausências "
                  "sem sobrecarregar a recepção, e a equipe ganha tempo para o acolhimento.",
        "youtube": "taCnc1deH8Q",
        "fonte": "Lembretes por WhatsApp reduziram o absenteísmo em Ribeirão Preto (2022-2023, "
                 "cerca de 245 mil mensagens): atenção primária 17,97% de faltas com lembrete "
                 "contra 21,07% sem; especialidades 13,26% contra 23,37%.",
    },
    {
        "data": "21/12/2026",
        "titulo": "Você deixaria a IA mexer no seu código sozinha?",
        "resumo": "Com MCP, agentes de IA leem e editam arquivos direto no projeto. A regra: "
                  "sandbox para isolar, testes para validar e revisão humana antes do merge.",
        "youtube": "r8yOW9_SIhw",
        "fonte": "",
    },
    {
        "data": "20/12/2026",
        "titulo": "3 regras antes de usar IA na sua empresa",
        "resumo": "Proteja dados sensíveis, valide cada resposta e mantenha a decisão final humana.",
        "youtube": "4IfgWZptVWE",
        "fonte": "",
    },
    {
        "data": "20/12/2026",
        "titulo": "Na urgência, IA sem supervisão humana é risco",
        "resumo": "Em urgência, cada segundo conta e cada decisão também: IA exige rigor, validação e supervisão humana o tempo todo.",
        "youtube": "ef5IP7J0t7E",
        "fonte": "",
    },
    {
        "data": "20/12/2026",
        "titulo": "IA na empresa: reunião resumida, decisão acelerada",
        "resumo": "Resumo de reuniões, análise de dados e automação de tarefas repetitivas: o ganho real é a decisão estratégica mais rápida.",
        "youtube": "ei4zW3ZIHzs",
        "fonte": "",
    },
    {
        "data": "20/12/2026",
        "titulo": "IA na saúde: diagnóstico mais preciso, médico mais presente",
        "resumo": "A IA não substitui o médico: diagnóstico apoiado por dados e menos burocracia devolvem tempo para olhar para o paciente.",
        "youtube": "0lbTEG-rOdE",
        "fonte": "",
    },
]


def pagina_indice():
    cards = []
    for ed in EDICOES:
        cards.append(f"""    <a class="edicao-card" href="{ed['slug']}.html">
      <span class="data">Publicada em {ed['publicada']} · {html.escape(ed['periodo'])}</span>
      <h3>{html.escape(ed['titulo'])}</h3>
      <p>{html.escape(ed['resumo'])}</p>
      <span class="ler">Ler a edição →</span>
    </a>""")
    artigos = []
    for a in ARTIGOS:
        artigos.append(f"""    <a class="edicao-card" href="{a['slug']}.html">
      <span class="data">Artigo · {a['publicada']}</span>
      <h3>{html.escape(a['titulo'])}</h3>
      <p>{html.escape(a['resumo'])}</p>
      <span class="ler">Ler o artigo →</span>
    </a>""")
    guias = []
    for g in GUIAS:
        guias.append(f"""    <a class="edicao-card guia-card" href="{g['slug']}.html">
      <span class="data">Guia · publicado em {g['publicada']}</span>
      <h3>{html.escape(g['titulo'])}</h3>
      <p>{html.escape(g['resumo'])}</p>
      <span class="ler">Ler o guia →</span>
    </a>""")
    titulo = "Novidades de IA"
    desc = ("O que saiu de mais novo em inteligência artificial, com foco em saúde: pesquisa, "
            "produtos e regulação, cada novidade com fonte e o que muda na prática.")
    return cabecalho(titulo, desc, "", "Novidades de IA, com fonte e o que muda na prática | Serufo", desc) + f"""<main style="--cor:{COR}">
  <div class="hero">
    <div class="kicker">Radar de IA</div>
    <h1>Novidades</h1>
    <p>O que saiu de mais novo em inteligência artificial, com foco em saúde. Cada edição reúne pesquisa,
    produtos e regulação, e cada novidade vem com a fonte e com o que ela muda para quem atende pacientes
    ou trabalha com IA.</p>
  </div>
  <section>
    <h2>Artigos</h2>
{chr(10).join(artigos)}
  </section>
  <section>
    <h2>Edições</h2>
    <p class="serie-desc">A mais recente primeiro.</p>
{chr(10).join(cards)}
  </section>
  <section>
    <h2>Guias</h2>
    <p class="serie-desc">Textos de referência para estudar com calma.</p>
{chr(10).join(guias)}
  </section>
  <div class="nota"><strong>Quer o passo a passo para usar IA com segurança?</strong> As <a href="../series/">Séries</a>
  explicam, um episódio por dia, como validar a IA antes de assinar, como ela aprende com os dados e muito mais.</div>
{bloco_acompanhe()}
{gs.barra_compartilhar("Novidades de IA, com fonte e o que muda na prática | Serufo", URL_BASE)}
</main>
""" + RODAPE


def pagina_video_diario():
    itens = []
    for v in VIDEOS_DIARIOS:
        fonte = (f'<p class="importa"><strong>Fonte conferida:</strong> {html.escape(v["fonte"])}</p>'
                 if v.get("fonte") else "")
        itens.append(f"""    <article class="episodio nov">
      <div class="num">{html.escape(v['data'])}</div>
      <h3>{html.escape(v['titulo'])}</h3>
      <div style="max-width:360px;margin:14px auto;aspect-ratio:9/16">
        <iframe src="https://www.youtube.com/embed/{v['youtube']}" title="{html.escape(v['titulo'])}"
          style="width:100%;height:100%;border:0;border-radius:16px" loading="lazy"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture"
          allowfullscreen></iframe>
      </div>
      <p>{html.escape(v['resumo'])}</p>
      {fonte}
      <div class="fontes"><a href="https://youtube.com/shorts/{v['youtube']}" target="_blank" rel="noopener">Ver no YouTube</a></div>
    </article>""")
    titulo = "Vídeo diário de IA: arquivo"
    desc = ("Arquivo do vídeo diário de IA do Serufo: um vídeo curto por dia sobre IA na saúde "
            "e no trabalho, com a fonte conferida.")
    return cabecalho(titulo, desc, "video-diario.html",
                     "Vídeo diário de IA — arquivo | Serufo", desc) + f"""<main style="--cor:{COR}">
  <div class="hero">
    <div class="kicker">Novidades · Vídeo diário</div>
    <h1>Vídeo diário de IA</h1>
    <p>Um vídeo curto por dia, gerado com IA e publicado depois da minha conferência da fonte.
    Aqui fica o arquivo, do mais recente para o mais antigo.</p>
  </div>
  <section>
{chr(10).join(itens)}
  </section>
{bloco_acompanhe()}
{gs.barra_compartilhar("Vídeo diário de IA — arquivo | Serufo", URL_BASE + "video-diario.html")}
</main>
""" + RODAPE


def bloco_item(n, item):
    titulo, data, fato, importa, fontes, chave = item
    links = " · ".join(f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(nome)}</a>'
                       for nome, u in fontes)
    rotulo = "Fonte" if len(fontes) == 1 else "Fontes"
    return f"""    <article class="episodio nov">
      {ILUSTRACOES[chave]()}
      <div class="num">NOVIDADE {n}</div>
      <h3>{html.escape(titulo)}</h3>
      <div class="data">{html.escape(data)}</div>
      <p>{html.escape(fato)}</p>
      <p class="importa"><strong>Por que importa:</strong> {html.escape(importa[:1].lower() + importa[1:])}</p>
      <div class="fontes">{rotulo}: {links}</div>
    </article>"""


def avatar_html(ed):
    if not ed.get("avatar"):
        return ""
    return (f'  <img class="avatar-edicao" src="../{html.escape(ed["avatar"])}" '
            f'alt="{html.escape(ed.get("avatar_alt", "Serufo"))}" loading="lazy">')


def bloco_acompanhe():
    return f"""  <section class="acompanhe" id="captura">
    <h2>Não perca a próxima edição</h2>
    <p>Siga nas redes para saber quando sair uma nova edição de Novidades e acompanhar as séries diárias:</p>
    <div class="botoes">
      <a class="btn" href="https://www.instagram.com/serufo/" target="_blank" rel="noopener">Instagram @serufo</a>
      <a class="btn" href="https://facebook.com/1601963861" target="_blank" rel="noopener">Facebook</a>
      <a class="btn" href="https://www.threads.net/@serufo" target="_blank" rel="noopener">Threads @serufo</a>
      <a class="btn" href="https://www.linkedin.com/in/jose-carlos-serufo-filho-01372825" target="_blank" rel="noopener">LinkedIn</a>
      <a class="btn" href="https://x.com/serufoia" target="_blank" rel="noopener">X @serufoia</a>
    </div>
    <h3 style="color:#fff;margin-top:26px">Receba o resumo semanal no seu e-mail</h3>
    <p>Toda semana: o resumo das séries, o material de apoio dos episódios e o aviso de turmas e cursos futuros. Sem spam.</p>
{gs.CAPTURA_FORM.replace('data-origem="series"', 'data-origem="novidades"')}
    <p style="margin-top:20px">Quer isso na sua instituição? <a href="../consultoria/">Conheça a consultoria em IA para saúde</a> ou escreva para <a href="mailto:serufo@ufmg.br">serufo@ufmg.br</a>.</p>
  </section>"""


def pagina_edicao(ed):
    n = 0
    blocos = []
    for tema, itens in ed["blocos"]:
        partes = []
        for item in itens:
            n += 1
            partes.append(bloco_item(n, item))
        blocos.append(f"""  <section class="bloco-tema">
    <h2>{html.escape(tema)}</h2>
{chr(10).join(partes)}
  </section>""")
    destaques = "\n".join(f"      <li><strong>{html.escape(t)}:</strong> {html.escape(x)}</li>"
                          for t, x in ed["destaques"])
    pagina = f"{ed['slug']}.html"
    og_titulo = f"{ed['titulo']} | Serufo"
    return cabecalho(ed["titulo"], ed["resumo"], pagina, og_titulo, ed["resumo"]) + f"""<main style="--cor:{COR}">
  <div class="hero">
    <div class="kicker">Novidades · {html.escape(ed['periodo'])}</div>
    <h1>{html.escape(ed['titulo'])}</h1>
    <p>{html.escape(ed['intro'])}</p>
  </div>
{avatar_html(ed)}
  <div class="info-serie">
    <div class="item"><span class="rotulo">Período</span><span class="valor">{html.escape(ed['periodo'])}</span></div>
    <div class="item"><span class="rotulo">Publicada em</span><span class="valor">{ed['publicada']}</span></div>
    <div class="item"><span class="rotulo">Novidades</span><span class="valor">{n}</span></div>
  </div>
{chr(10).join(blocos)}
  <section>
    <h2>O que vale levar para a prática</h2>
    <ul class="lista-simples">
{destaques}
    </ul>
  </section>
  <a class="voltar" href="./">← Todas as edições</a>
{bloco_acompanhe()}
{gs.barra_compartilhar(og_titulo, URL_BASE + pagina)}
</main>
""" + RODAPE


def gerar_og():
    """Imagem de prévia 1200x630, no estilo de gerar_og.py (sem foto)."""
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    acc = tuple(int(COR.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (10, 14, 22))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=acc)
    d.rectangle([0, H - 14, W, H], fill=acc)
    x = 64
    d.text((x, 72), "RADAR DE IA", font=ImageFont.truetype(fb, 30), fill=acc)
    d.text((x, 130), "Novidades", font=ImageFont.truetype(fb, 96), fill=(255, 255, 255))
    y = 270
    for linha in ["O que saiu de mais novo em IA na saúde,", "com fonte e o que muda na prática."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 36), fill=(203, 213, 225))
        y += 50
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=acc)
    p = os.path.join(BASE, "assets", "og", "novidades.jpg")
    img.save(p, quality=82, optimize=True)
    return p


CLIQUE_REDES = "for(var i=0;i<redes.length;i++){ if(href.indexOf(redes[i]+'.com') !== -1){ gtag('event','clique_rede_social',{rede:redes[i]}); return; } }"
CLIQUE_NOVIDADES = "\n    if(href.indexOf('/novidades') !== -1 || href.indexOf('novidades/') !== -1){ gtag('event','clique_secao',{secao:'novidades'}); return; }"


def _ajustes(h):
    # Mesmo evento de clique das páginas já publicadas.
    if CLIQUE_NOVIDADES.strip() not in h:
        h = h.replace(CLIQUE_REDES, CLIQUE_REDES + CLIQUE_NOVIDADES, 1)
    return h


def main(argv=None):
    """Sem argumentos: regrava tudo. Com --so-edicao SLUG: grava só essa edição
    (o índice fica como está; acrescente o card à mão no topo de Edições).
    Depois rode aplicar_privacidade.py no arquivo e gerar_sitemap.py."""
    import sys
    argv = sys.argv[1:] if argv is None else argv
    so = argv[argv.index("--so-edicao") + 1] if "--so-edicao" in argv else None
    os.makedirs(OUT, exist_ok=True)
    gerados = []
    for ed in EDICOES:
        if so and ed["slug"] != so:
            continue
        caminho = os.path.join(OUT, f"{ed['slug']}.html")
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(_ajustes(_tema(pagina_edicao(ed))))
        gerados.append(caminho)
    if so:
        for c in gerados:
            print(f"{os.path.getsize(c) / 1024:8.0f} KB  {os.path.relpath(c, BASE)}")
        return
    vd = os.path.join(OUT, "video-diario.html")
    with open(vd, "w", encoding="utf-8") as f:
        f.write(_ajustes(_tema(pagina_video_diario())))
    gerados.append(vd)
    indice = os.path.join(OUT, "index.html")
    with open(indice, "w", encoding="utf-8") as f:
        f.write(_ajustes(_tema(pagina_indice())))
    gerados.append(indice)
    gerados.append(gerar_og())
    for c in gerados:
        print(f"{os.path.getsize(c) / 1024:8.0f} KB  {os.path.relpath(c, BASE)}")


if __name__ == "__main__":
    main()

    # páginas regeradas perdem o botão de conta e os comentários: põe de volta
    import aplicar_conta_menu, aplicar_interacoes
    _feitos = [a for a in aplicar_interacoes.paginas() if aplicar_interacoes.aplicar(a)]
    aplicar_conta_menu.rodar()
    import subprocess, sys as _sys  # e o link da política de privacidade no rodapé
    subprocess.run([_sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aplicar_privacidade.py')], check=False)
