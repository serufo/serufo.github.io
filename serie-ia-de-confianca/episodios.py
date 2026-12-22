"""Série IA de confiança: texto dos 10 episódios (7 slides + legenda cada).

Fonte única para o Claude Doc e para a prévia dos carrosséis.
Cada slide: (título, texto). Datas às 17h (America/Sao_Paulo).
"""

SERIE = "IA de confiança"
SUBTITULO = "propósito, dados e responsabilidade"
HORARIO = "17h"
CONVITE = "Receba o resumo semanal das séries por e-mail: link na bio."

EPISODIOS = [
    {
        "n": 1, "data": "16/01/2027", "titulo": "Não é hype: a IA é uma transformação contínua",
        "slides": [
            ("Hype passa. Transformação fica.",
             "A IA não é uma onda que vai embora. Mas ela só gera valor com propósito, dados confiáveis e alguém responsável."),
            ("A adoção não parou",
             "Em 2024, 78% das organizações usavam IA. Em 2023 eram 55%."),
            ("Ficou mais barato usar",
             "Rodar um modelo do nível do GPT-3.5 custava US$ 20 por milhão de tokens em 2022. Em 2024, US$ 0,07. Uma queda de mais de 280 vezes."),
            ("A saúde está no meio disso",
             "A FDA aprovou 223 dispositivos médicos com IA em 2023. Em 2015 foram 6."),
            ("Os problemas também cresceram",
             "Foram 233 incidentes de IA registrados em 2024, um recorde e 56,4% a mais que em 2023."),
            ("O que separa valor de hype",
             "Propósito claro, dados confiáveis, regras e uma pessoa que responde pelo resultado. É o caminho desta série, em 10 episódios."),
            ("E você?",
             "Na sua rotina, a IA já é ferramenta de trabalho ou ainda é promessa? Conta nos comentários."),
        ],
        "legenda": ("A IA não é hype: é uma transformação tecnológica contínua. A adoção cresceu, o custo caiu e a "
                    "saúde já tem centenas de dispositivos com IA aprovados. Mas os incidentes cresceram junto. "
                    "Nesta série, IA de confiança, vamos ver o que transforma IA em valor real: propósito, dados "
                    "confiáveis e responsabilidade. Fonte: AI Index 2025, Stanford HAI."),
        "fonte": "AI Index 2025, Stanford HAI",
    },
    {
        "n": 2, "data": "17/01/2027", "titulo": "Propósito antes do modelo",
        "slides": [
            ("Qual problema essa IA resolve?",
             "Se a resposta for \"usar IA\", o projeto já começou errado."),
            ("Três perguntas antes de comprar",
             "Que tarefa ela faz? Quem vai usar? Como você vai saber se funcionou?"),
            ("Exemplo: glosas",
             "Glosa é o valor que a operadora se recusa a pagar ao hospital. Muitas nascem de diferenças entre o prontuário e a conta."),
            ("A medida certa",
             "O valor não é quantas vezes usamos IA. É quantas glosas foram evitadas e quanto tempo a equipe deixou de gastar com recurso."),
            ("Exemplo: conciliação medicamentosa",
             "Comparar o que o paciente usa em casa com o que foi prescrito na internação. A medida: discrepâncias encontradas e revisadas pelo farmacêutico."),
            ("Às vezes a resposta é não",
             "Se uma regra simples ou uma planilha resolvem, a IA só acrescenta custo e risco."),
            ("E o seu projeto?",
             "Qual é a medida de valor dele? Escreve nos comentários."),
        ],
        "legenda": ("IA só gera valor quando resolve um problema que dá para medir. Antes de escolher o modelo, "
                    "defina a tarefa, quem usa e como saber se funcionou. Na saúde, dois bons exemplos: reduzir "
                    "glosas e apoiar a conciliação medicamentosa, sempre com a medida certa e a revisão de quem entende."),
        "fonte": "Guia IA, dados e confiança, em Novidades",
    },
    {
        "n": 3, "data": "18/01/2027", "titulo": "Lixo trabalhado: dado ruim, resposta bonita",
        "slides": [
            ("Modelo avançado com dado ruim entrega lixo trabalhado",
             "Não sai uma resposta ruim com cara de ruim. Sai um texto fluente, bem formatado e convincente, em cima de um erro."),
            ("O que é dado ruim",
             "Incompleto, desatualizado, mal rotulado ou coletado em outra população, diferente da que vai usar a IA."),
            ("92% já passaram por isso",
             "Num estudo do Google, 92% de 53 profissionais de IA em áreas de alto risco, como saúde, relataram uma cascata de dados."),
            ("O que é uma cascata",
             "Um problema pequeno nos dados que passa de etapa em etapa e cresce até virar um erro grande no resultado."),
            ("Exemplo inventado",
             "A alergia fica só no texto livre. A extração não a encontra, a base mostra o paciente sem alergia e a IA não alerta na prescrição."),
            ("Três perguntas para qualquer base",
             "De onde veio? Quem conferiu? Quando foi atualizada pela última vez?"),
            ("E no seu serviço?",
             "Quem cuida da qualidade dos dados? Conta nos comentários."),
        ],
        "legenda": ("Quanto melhor o modelo, mais bonito o erro. Sem dados bons e confiáveis, até a IA mais avançada "
                    "entrega lixo trabalhado. Um estudo do Google com 53 profissionais de áreas de alto risco mostrou "
                    "que 92% já viveram uma cascata de dados. Fonte: Sambasivan e colegas, CHI 2021."),
        "fonte": "Sambasivan e colegas, Data Cascades in High-Stakes AI, CHI 2021",
    },
    {
        "n": 4, "data": "19/01/2027", "titulo": "Garimpo: a pepita em trilhões de documentos",
        "slides": [
            ("Minerar dados é garimpar",
             "Trilhões de documentos, registros e mensagens. No meio do cascalho, algumas pepitas de conhecimento útil."),
            ("A mineração é só uma etapa",
             "Desde 1996 ela é descrita como parte de um processo maior: a descoberta de conhecimento em bases de dados."),
            ("O caminho do garimpo",
             "Selecionar, limpar, transformar, minerar e interpretar. Nessa ordem."),
            ("A maior parte é cascalho",
             "Quase todo o trabalho fica antes da mineração: separar o que interessa, tirar duplicados, padronizar termos."),
            ("Exemplo inventado",
             "Em milhares de evoluções clínicas, a mineração encontra possíveis reações adversas que nunca foram notificadas."),
            ("Cuidado com o ouro de tolo",
             "O achado só vale depois que alguém que entende do assunto confere, caso a caso. Na farmacovigilância, é o farmacêutico."),
            ("E nos seus dados?",
             "Qual seria a pepita escondida nos dados do seu serviço? Escreve nos comentários."),
        ],
        "legenda": ("Mineração de dados é garimpo: muito cascalho para pouco ouro, e o ouro precisa ser conferido. "
                    "O processo de descoberta de conhecimento tem cinco etapas, e a maior parte do trabalho está antes "
                    "da mineração. Fonte: Fayyad, Piatetsky-Shapiro e Smyth, AI Magazine, 1996."),
        "fonte": "Fayyad, Piatetsky-Shapiro e Smyth, AI Magazine, 1996",
    },
    {
        "n": 5, "data": "20/01/2027", "titulo": "De onde veio esse dado?",
        "slides": [
            ("Você confiaria num exame sem saber o laboratório?",
             "Com dados de IA deveria ser igual."),
            ("Proveniência é a história do dado",
             "Quem criou, de onde foi tirado, com que licença, quando e que transformações sofreu até chegar ao modelo."),
            ("Essa história costuma se perder",
             "Uma auditoria de mais de 1.800 bases de texto achou a licença ausente em mais de 70% dos casos nas plataformas."),
            ("E muitas vezes errada",
             "Na mesma auditoria, a categoria da licença estava errada em mais de 50% das bases."),
            ("Exemplo inventado",
             "Uma base de laudos \"pública\" que, na verdade, saiu de um hospital sem anonimização adequada."),
            ("A ficha mínima de uma base",
             "Origem, data, licença ou base legal, população e tratamento. Cinco linhas que evitam muito problema."),
            ("E a sua base?",
             "Ela tem ficha? Conta nos comentários."),
        ],
        "legenda": ("Proveniência é saber de onde veio o dado, com que licença e como foi transformado. Sem isso, "
                    "não dá para saber se o dado podia ser usado nem se ele representa os seus pacientes. Fonte: "
                    "Longpre e colegas, Nature Machine Intelligence, 2024."),
        "fonte": "Longpre e colegas, Nature Machine Intelligence, 2024",
    },
    {
        "n": 6, "data": "21/01/2027", "titulo": "Além do chatbot e do RPA: IA agêntica com governança",
        "slides": [
            ("O robô que trava na primeira exceção",
             "Quem trabalha com faturamento ou farmácia já viu: a automação para quando aparece um caso fora do roteiro."),
            ("Chatbot engessado e RPA",
             "Um responde só o que está no roteiro. O outro repete cliques fixos. Os dois param diante do inesperado."),
            ("IA agêntica",
             "Compreende o contexto, planeja os passos, usa ferramentas e executa a tarefa do início ao fim, sob rígidos parâmetros de governança."),
            ("Caso 1: redução de glosas",
             "Auditoria e conciliação contínua entre prontuário e faturamento. O agente aponta a divergência e mostra a evidência."),
            ("Caso 2: eficiência assistencial",
             "Apoio à avaliação farmacêutica e checagem da conciliação medicamentosa, item a item, com a fonte de cada informação."),
            ("As regras do agente",
             "O que pode ler, o que só pode sugerir, o que nunca altera sozinho e quem aprova. Tudo registrado."),
            ("E no seu serviço?",
             "Onde um robô rígido trava hoje? Conta nos comentários."),
        ],
        "legenda": ("Ao contrário de chatbots engessados ou automações rígidas, a IA agêntica compreende o contexto, "
                    "opera sob rígidos parâmetros de governança e executa tarefas do início ao fim. Na saúde, dois "
                    "bons usos: reduzir glosas e apoiar a conciliação medicamentosa, sempre com uma pessoa aprovando."),
        "fonte": "Exemplos de Serufo; guia IA, dados e confiança",
    },
    {
        "n": 7, "data": "22/01/2027", "titulo": "\"Até 30%\": como conferir uma promessa",
        "slides": [
            ("\"Até 30% menos tempo administrativo\"",
             "Promessas assim são comuns. A palavra \"até\" merece atenção."),
            ("O que \"até\" pode esconder",
             "A média? O melhor caso? Um único cliente? Sem essa resposta, o número não diz muito."),
            ("O que um ensaio mediu",
             "A UCLA sorteou 238 médicos em três grupos: duas ferramentas de transcrição por IA e um grupo sem ferramenta."),
            ("O resultado",
             "Uma ferramenta reduziu o tempo de documentação em 9,5%. A outra, 1,7%, sem diferença estatística."),
            ("O que ficou fora da conta",
             "O tempo de corrigir o rascunho da IA não entrou na medida. E imprecisões apareceram ocasionalmente."),
            ("Quatro perguntas para qualquer promessa",
             "Quem mediu? Comparado com o quê? Em quantas pessoas e por quanto tempo? O que ficou de fora?"),
            ("E você?",
             "Qual promessa de IA você gostaria de ver testada? Escreve nos comentários."),
        ],
        "legenda": ("Descomprimir a equipe é um dos benefícios mais importantes da IA na saúde, e por isso merece "
                    "medida séria. Num ensaio randomizado com 238 médicos, as ferramentas reduziram o tempo de "
                    "documentação em 9,5% e 1,7%. Fonte: Lukac e colegas, NEJM AI, 2025."),
        "fonte": "Lukac e colegas, NEJM AI, 2025",
    },
    {
        "n": 8, "data": "23/01/2027", "titulo": "O plano brasileiro e o Centro de Transparência Algorítmica",
        "slides": [
            ("Quem confere a IA que chega ao mercado?",
             "Confiança não depende só de cada hospital. Depende de o país ter capacidade técnica para avaliar."),
            ("O Plano Brasileiro de IA",
             "R$ 23 bilhões previstos de 2024 a 2028, em cinco eixos. Nome oficial: IA para o Bem de Todos."),
            ("O eixo da governança",
             "Regulação e governança têm R$ 103 milhões, menos de 0,5% do total previsto."),
            ("O Centro Nacional de Transparência Algorítmica e IA Confiável",
             "Anunciado em agosto de 2026, com R$ 50 milhões do FNDCT e conduzido por pesquisadores da UFMG."),
            ("O que ele faz",
             "Análises técnicas sobre riscos e falhas de modelos de IA do mercado. Fiscalizar e punir continua com as autoridades."),
            ("O que muda para a saúde",
             "Uma referência independente, além da palavra do fornecedor, sobre como os modelos falham."),
            ("E você?",
             "Que tipo de modelo de IA você gostaria de ver avaliado? Conta nos comentários."),
        ],
        "legenda": ("O Plano Brasileiro de IA prevê o Centro Nacional de Transparência Algorítmica e IA Confiável, "
                    "com função técnico-científica: analisar riscos e falhas de modelos do mercado. Fontes: PBIA "
                    "2024-2028, Agência Gov e Exame (agosto de 2026)."),
        "fonte": "PBIA 2024-2028; Agência Gov e Exame, agosto de 2026",
    },
    {
        "n": 9, "data": "24/01/2027", "titulo": "LGPD e segurança no dia a dia",
        "slides": [
            ("O que você cola no chat sai do seu controle",
             "Dado de paciente num chat público é dado que você não sabe mais onde está."),
            ("Dado de saúde é dado sensível",
             "Na LGPD, exige base legal específica e cuidados maiores de segurança."),
            ("O direito de revisão",
             "Pelo art. 20 da LGPD, o titular pode pedir revisão de decisões tomadas só por tratamento automatizado dos seus dados."),
            ("Três atitudes de segurança",
             "Usar só ambientes aprovados pela instituição, acesso mínimo para pessoas e agentes, e registro de quem fez o quê."),
            ("E o marco legal da IA?",
             "O PL 2338/2023 teve urgência aprovada na Câmara em dezembro de 2026, e a votação ficou para fevereiro de 2027."),
            ("Regras de bolso",
             "Nada identificável em ferramenta não aprovada. Revisão humana em toda decisão. Registro sempre. Dúvida, pergunte ao encarregado de dados."),
            ("E na sua instituição?",
             "Existe regra escrita para uso de IA? Conta nos comentários."),
        ],
        "legenda": ("LGPD e segurança não são burocracia: são o que permite usar IA com dados de saúde sem expor "
                    "pacientes. Dado de saúde é sensível, e o art. 20 garante revisão de decisões automatizadas. Fonte: LGPD, art. 20."),
        "nota": "Conferir a situação do marco legal da IA na semana da publicação.",
        "fonte": "LGPD, art. 20 (Lei 13.853/2019); Metrópoles, 21/12/2026",
    },
    {
        "n": 10, "data": "25/01/2027", "titulo": "Quem responde?",
        "slides": [
            ("A IA sugere. Alguém assina.",
             "A responsabilidade por uma conduta, uma conta ou um laudo não passa para o software."),
            ("Supervisão humana de verdade",
             "Quem revisa sabe o que procurar, tem tempo para revisar e tem autoridade para recusar a sugestão."),
            ("Carimbo não é revisão",
             "Um revisor sobrecarregado que aprova tudo para dar conta da fila não está supervisionando."),
            ("O checklist de confiança",
             "Propósito, qualidade dos dados, proveniência, segurança e LGPD, responsável nomeado e monitoramento."),
            ("Exemplo",
             "Na conciliação medicamentosa, o farmacêutico responde pela avaliação. Na glosa, o faturista responde pelo ajuste."),
            ("O que vimos em 10 episódios",
             "Transformação contínua, propósito, dados, garimpo, proveniência, agentes, promessas, plano nacional, LGPD e responsabilidade."),
            ("Continue com a gente",
             "Receba o resumo semanal das séries por e-mail e leia o guia completo em Novidades."),
        ],
        "legenda": ("A IA sugere, alguém assina. Fechamos a série IA de confiança com o checklist de seis perguntas "
                    "para usar IA com propósito, dados confiáveis e responsabilidade humana. O guia completo, com "
                    "fluxos e fontes, está em Novidades no site."),
        "fonte": "Síntese da série",
    },
]
