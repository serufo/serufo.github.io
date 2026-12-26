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

def _tema(html):
    # Tema verde do site (claro verde, escuro azul, terminal).
    return _aplicar_tema(html)[0]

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
MENU_NOVIDADES = [('../series/', 'Séries'), ('../ia-sem-complicacao/', 'IA sem complicação'), ('../videos/', 'Vídeos'), ('../novidades/', 'Novidades'), ('../aulas/', 'Aulas'), ('../consultoria/', 'Consultoria'), ('../portfolio/', 'Portfólio'), ('../certificados/', 'Certificados'), ('../#contact', 'Contato'), ('../#captura', 'Resumo semanal')]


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


def main():
    os.makedirs(OUT, exist_ok=True)
    gerados = []
    for ed in EDICOES:
        caminho = os.path.join(OUT, f"{ed['slug']}.html")
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(_tema(pagina_edicao(ed)))
        gerados.append(caminho)
    vd = os.path.join(OUT, "video-diario.html")
    with open(vd, "w", encoding="utf-8") as f:
        f.write(_tema(pagina_video_diario()))
    gerados.append(vd)
    indice = os.path.join(OUT, "index.html")
    with open(indice, "w", encoding="utf-8") as f:
        f.write(_tema(pagina_indice()))
    gerados.append(indice)
    gerados.append(gerar_og())
    for c in gerados:
        print(f"{os.path.getsize(c) / 1024:8.0f} KB  {os.path.relpath(c, BASE)}")


if __name__ == "__main__":
    main()
