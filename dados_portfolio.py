# -*- coding: utf-8 -*-
"""Dados do portfólio e da aba Certificados (fonte única para gerar_portfolio.py).

Regra: só título, instituição, data, carga horária e papel. Nunca CPF, RG,
matrícula, código de verificação ou outro número de documento, e nunca os PDFs.
Datas no formato AAAA-MM-DD (ou AAAA-MM / AAAA quando o documento não diz o dia).
"""

# tipo: formacao | docencia | curso | evento | trabalho | palestra | banca
CERTIFICADOS = [
    # ---------------- 2026 ----------------
    dict(data="2026-12-03", fim="2026-12-13", tipo="curso", ch=45,
         titulo="Introdução à Inteligência Artificial aplicada à saúde",
         inst="Fundação Oswaldo Cruz (Fiocruz), Campus Virtual",
         nota="Curso de atualização, desempenho de 100%"),
    dict(data="2026-11-30", tipo="curso", ch=40,
         titulo="Introdução à Inteligência Artificial para Predições em Vigilância em Saúde e Ambiente",
         inst="Ministério da Saúde (SVSA), Programa PROFEPI"),
    dict(data="2026-11-27", tipo="palestra",
         titulo="O que a IA aprende com os dados, e o que ela aprende errado?",
         inst="XI Encontro de Pesquisa do PPG em Infectologia e Medicina Tropical, Faculdade de Medicina da UFMG",
         nota="Palestrante na mesa-redonda IA e Medicina Tropical"),
    dict(data="2026-11-26", tipo="evento", ch=1,
         titulo="Reunião científica do C-IA Saúde: Falsos médicos no YouTube",
         inst="Centro de Inovação em IA para a Saúde (CI-IA Saúde), UFMG"),
    dict(data="2026-11-16", tipo="banca",
         titulo="Desenvolvimento e avaliação de fluxo assistido por inteligência artificial para produção de relatórios técnico-científicos baseados em literatura científica",
         inst="Trabalho de conclusão de curso, Farmácia, UFMG",
         nota="Candidato: André Carvalho Baumgratz de Miranda"),
    dict(data="2026-09-17", tipo="evento", ch=8.5,
         titulo="IV Simpósio do CI-IA Saúde: IA e Saúde no Brasil, como avançar?",
         inst="CI-IA Saúde, UFMG"),
    dict(data="2026-09-02", tipo="docencia",
         titulo="Professor voluntário no PPG em Ciências da Saúde: Infectologia e Medicina Tropical",
         inst="Faculdade de Medicina da UFMG", nota="Desde setembro de 2026, 4 horas por semana"),
    dict(data="2026-08-28", tipo="evento", ch=1,
         titulo="Café com IA: Dados pra quê? IA pra quem? Viés, soberania e curadoria humana de datasets",
         inst="Série Café com IA"),
    dict(data="2026-08-04", tipo="evento", ch=8,
         titulo="II Workshop RALI do INCT em IA Responsável para Linguística Computacional",
         inst="Departamento de Ciência da Computação da UFMG"),
    dict(data="2026-07-30", tipo="banca",
         titulo="Uma proposta de língua franca para laboratórios utilizando projeto conceitual",
         inst="Defesa de doutorado, PPG em Bioinformática, UFMG",
         nota="Candidato: Paulo Henrique Otoni Ribeiro"),
    dict(data="2026-07", tipo="curso",
         titulo="Laboratório de Aprendizagem em IA: crie seu primeiro aplicativo com o Antigravity 2.0",
         inst="Google (Google Developer Experts)"),
    dict(data="2026-06-26", tipo="evento", ch=1,
         titulo="Café com IA: Narrative Spread and Audience Targeting in Social Media",
         inst="Série Café com IA"),
    dict(data="2026-06-11", tipo="evento", ch=5,
         titulo="Seminário Eleições em Tempos de Desinformação: riscos e desafios em 2026",
         inst="Belo Horizonte"),
    dict(data="2026-05-22", tipo="evento", ch=1,
         titulo="Café com IA: A fauna brasileira de LLMs e a importância dos benchmarks",
         inst="Série Café com IA"),
    # ---------------- 2025 ----------------
    dict(data="2025-09-29", tipo="trabalho",
         titulo="Avaliando as limitações e potenciais do algoritmo kNN na imputação de dados clínicos",
         inst="40º Simpósio Brasileiro de Banco de Dados (SBBD)", nota="Coautor, artigo curto"),
    dict(data="2025-09-25", tipo="trabalho",
         titulo="Potenciais do kNN na imputação em bases de dados clínicos",
         inst="III Simpósio do CI-IA Saúde, UFMG", nota="Coautor"),
    dict(data="2025-09-25", tipo="evento", ch=9,
         titulo="III Simpósio do CI-IA Saúde: IA responsável na saúde, da pesquisa à prática clínica",
         inst="CI-IA Saúde, UFMG"),
    dict(data="2025-09-02", tipo="evento", ch=4,
         titulo="Workshop hands-on: modelo de Expected Goals (xG) no futebol",
         inst="Departamento de Ciência da Computação da UFMG"),
    dict(data="2025-08-20", tipo="curso",
         titulo="Introduction to Machine Learning: Art of the Possible", inst="AWS Training and Certification"),
    dict(data="2025-08-13", tipo="curso",
         titulo="Security, Compliance, and Governance for AI Solutions", inst="AWS Training and Certification"),
    dict(data="2025-08-13", tipo="curso",
         titulo="Introduction to Generative AI: Art of the Possible", inst="AWS Training and Certification"),
    dict(data="2025-08-13", tipo="curso",
         titulo="Introduction to Amazon Athena", inst="AWS Training and Certification"),
    dict(data="2025-08-13", tipo="curso",
         titulo="Introduction to Database Migration", inst="AWS Training and Certification"),
    # ---------------- 2024 ----------------
    dict(data="2024-12-18", tipo="banca",
         titulo="Uma proposta de língua franca para laboratórios utilizando projeto conceitual",
         inst="Qualificação de doutorado, PPG em Bioinformática, UFMG",
         nota="Candidato: Paulo Henrique Otoni Ribeiro"),
    dict(data="2024-08-07", tipo="curso", ch=15,
         titulo="Proteção de dados em pesquisas na saúde", inst="CI-IA Saúde, UFMG"),
    dict(data="2024-07-30", tipo="curso", ch=10,
         titulo="Bootcamp Nexa: Machine Learning para iniciantes na AWS", inst="DIO e Nexa"),
    dict(data="2024-07-17", tipo="curso", ch=6,
         titulo="Fundamentos de Machine Learning e IAs generativas", inst="DIO"),
    dict(data="2024-07-16", tipo="curso", ch=1, titulo="Processamento de linguagem natural", inst="DIO"),
    dict(data="2024-07-16", tipo="curso", titulo="IA generativa", inst="DIO"),
    dict(data="2024-07-15", tipo="curso", ch=1, titulo="Algoritmos e aprendizado de máquina", inst="DIO"),
    dict(data="2024-07-15", tipo="curso", titulo="Introdução ao SageMaker Canvas", inst="DIO"),
    dict(data="2024-07-15", tipo="curso", titulo="Low Code", inst="DIO"),
    dict(data="2024-07-15", tipo="curso", ch=1,
         titulo="Bootcamps DIO: educação gratuita e empregabilidade", inst="DIO"),
    dict(data="2024-05-10", tipo="curso", ch=9, titulo="Fundamentos de JavaScript funcional", inst="COD3R"),
    dict(data="2024-04-30", tipo="curso", ch=4, titulo="Produtividade com VS Code", inst="COD3R"),
    dict(data="2024-04-29", tipo="curso", ch=6, titulo="Curso intensivo de Next.js e React", inst="COD3R"),
    dict(data="2024-04-15", tipo="evento", ch=10, titulo="PyStack Week 10.0 (Python e Django)", inst="Pythonando"),
    # ---------------- 2023 ----------------
    dict(data="2023-07-14", tipo="banca",
         titulo="Padrões e funcionalidades para sistemas de registro eletrônico de saúde",
         inst="Defesa de mestrado, PPG em Bioinformática, UFMG",
         nota="Candidato: Fabio Antônio da Silva Buritis"),
    dict(data="2023-03-06", fim="2023-03-10", tipo="evento", ch=4,
         titulo="DCC Week 2023: ensino, pesquisa e inovação",
         inst="Departamento de Ciência da Computação da UFMG"),
    # ---------------- 2020 ----------------
    dict(data="2020-11", tipo="curso", ch=180, titulo="Como ensinar a distância", inst="UNIASSELVI"),
    dict(data="2020-09-28", fim="2020-10-02", tipo="evento", ch=20,
         titulo="Data Universe: ciência de dados, engenharia de dados e BI",
         inst="Instituto de Gestão e Tecnologia da Informação (IGTI)"),
    # ---------------- 2019 ----------------
    dict(data="2019-03-07", tipo="curso", ch=1,
         titulo="Khapacitar: formação de professores na Khan Academy", inst="Khan Academy"),
    dict(data="2019-02-22", tipo="curso", ch=40, titulo="Desenho de jogos", inst="Instituto TIM (TIM Tec)"),
    dict(data="2019-02-20", tipo="curso", ch=40, titulo="Programação de games", inst="Instituto TIM (TIM Tec)"),
    # ---------------- 2018 ----------------
    dict(data="2018-12-11", tipo="curso", ch=20, titulo="DevOps Essentials", inst="4Linux"),
    dict(data="2018-12-02", tipo="evento", ch=10,
         titulo="5º Seminário Nacional de Tecnologias na Educação (SENATED)", inst="SENATED"),
    dict(data="2018-05-08", tipo="evento", titulo="Cloud OnBoard", inst="Google Cloud, Belo Horizonte"),
    dict(data="2018-04-16", tipo="curso", ch=30,
         titulo="O setor de games no Brasil: panorama, carreiras e oportunidades", inst="UFRGS (Lúmina)"),
    dict(data="2018-03-19", tipo="curso", ch=15, titulo="Gestão de processos", inst="Sebrae/SC"),
    dict(data="2018-03-11", tipo="curso", ch=2, titulo="AngularJS na prática", inst="Guia Código"),
    dict(data="2018-01-05", tipo="curso", titulo="JavaScript Tutorial", inst="SoloLearn"),
    # ---------------- 2017 ----------------
    dict(data="2017-12-29", tipo="curso", ch=40, titulo="HTML5", inst="Curso em Vídeo"),
    dict(data="2017-05-15", fim="2017-07-17", tipo="curso", ch=30,
         titulo="Produção de materiais didáticos para a educação a distância",
         inst="Centro de Apoio à Educação a Distância (CAED), UFMG"),
    # ---------------- 2016 ----------------
    dict(data="2016-12-01", tipo="docencia", ch=16,
         titulo="Tutor no curso Uso de aplicativos móveis para troca de dados em saúde",
         inst="Centro de Informática em Saúde (CINS), Faculdade de Medicina da UFMG"),
    dict(data="2016-11-27", tipo="trabalho",
         titulo="Avaliação da produtividade de hospitais brasileiros pela metodologia DRG",
         inst="XV Congresso Brasileiro de Informática em Saúde (CBIS 2016)", nota="Apresentação oral, autor"),
    dict(data="2016-11-27", fim="2016-11-30", tipo="evento", ch=24,
         titulo="XV Congresso Brasileiro de Informática em Saúde (CBIS 2016)", inst="CBIS 2016"),
    dict(data="2016-08-17", tipo="curso", ch=60, titulo="Sistemas operacionais", inst="Softex (BrasilMaisTI)"),
    dict(data="2016-08-17", tipo="curso", ch=1.5, titulo="Aprendendo a programar", inst="Softex (BrasilMaisTI) e Microsoft"),
    # ---------------- 2015 ----------------
    dict(data="2015-10-25", fim="2016-12-08", tipo="formacao", ch=490,
         titulo="Especialização em Informática em Saúde", inst="Universidade Federal de São Paulo (UNIFESP)"),
]

TIPOS = {
    "formacao": ("Formação", "fa-graduation-cap"),
    "curso": ("Cursos", "fa-book-open"),
    "evento": ("Eventos", "fa-users"),
    "trabalho": ("Trabalhos", "fa-file-lines"),
    "palestra": ("Palestras", "fa-microphone"),
    "banca": ("Bancas", "fa-scale-balanced"),
    "docencia": ("Docência", "fa-chalkboard-user"),
}

# Linha do tempo do portfólio. cat: formacao | carreira | pesquisa | docencia | conteudo
LINHA_DO_TEMPO = [
    dict(ano="2026", cat="docencia", titulo="Professor voluntário na pós da Faculdade de Medicina da UFMG",
         texto="PPG em Ciências da Saúde: Infectologia e Medicina Tropical."),
    dict(ano="2026", cat="pesquisa", titulo="Palestra no XI Encontro de Pesquisa do PPG em Infectologia",
         texto="O que a IA aprende com os dados, e o que ela aprende errado?"),
    dict(ano="2026", cat="pesquisa", titulo="Bancas de doutorado e de TCC",
         texto="Doutorado em Bioinformática e TCC de Farmácia, ambos na UFMG."),
    dict(ano="2026", cat="pesquisa", titulo="MIST-Saúde no SBCAS 2026",
         texto="Ferramenta de imputação de dados clínicos com o modelo fundacional TabPFN, feita no CI-IA Saúde da UFMG."),
    dict(ano="2026", cat="conteudo", titulo="Séries diárias, guias e site em quatro idiomas",
         texto="{series} séries e {guias} guias abertos sobre IA responsável, com aulas e materiais livres."),
    dict(ano="2026", cat="formacao", titulo="IA aplicada à saúde (Fiocruz) e IA em vigilância (Ministério da Saúde)",
         texto="85 horas de atualização, com 100% de desempenho no curso da Fiocruz."),
    dict(ano="2025", cat="pesquisa", titulo="Avatares inteligentes na 2ª Jornada de Saúde Digital da SBIS",
         texto="Avatar de atendimento com LLM, RAG e checagem da validade dos documentos clínicos, em outubro."),
    dict(ano="2025", cat="pesquisa", titulo="Artigo no SBBD sobre kNN na imputação de dados clínicos",
         texto="40º Simpósio Brasileiro de Banco de Dados, com trabalho também no III Simpósio do CI-IA Saúde."),
    dict(ano="2024", cat="pesquisa", titulo="Bolsa FAPEMIG de desenvolvimento em ciência, tecnologia e inovação",
         texto="Na UFMG, de 2024 a 2025."),
    dict(ano="2023", cat="pesquisa", titulo="Banca de mestrado em Bioinformática, UFMG",
         texto="Padrões e funcionalidades para sistemas de registro eletrônico de saúde."),
    dict(ano="2022", cat="pesquisa", titulo="Artigo no Journal of Health Informatics",
         texto="Viabilidade de uma interface digital para a passagem de plantão médico numa maternidade da UFMG."),
    dict(ano="2021", cat="pesquisa", titulo="Publicação no MEDINFO 2021",
         texto="Sistema para estruturar, armazenar e georreferenciar dados de vigilância do vetor da dengue."),
    dict(ano="2020", cat="carreira", titulo="Diretor de tecnologia (CTO) em saúde",
         texto="Arquitetura analítica, BI, modelos preditivos e produtos de dados, de 2020 até hoje."),
    dict(ano="2019", cat="formacao", titulo="Doutorado em Infectologia e Medicina Tropical, UFMG",
         texto="Tese sobre registro eletrônico para a continuidade do cuidado ao paciente."),
    dict(ano="2018", cat="pesquisa", titulo="GLOBIN no CBIS 2018",
         texto="Conteúdo e funções de um aplicativo com avatar para jovens com doença falciforme."),
    dict(ano="2017", cat="docencia", titulo="Professor na Faculdade de Ciências Sociais Aplicadas de BH",
         texto="Sistemas operacionais, aplicativos móveis e jogos, algoritmos e estruturas de dados (2017–2020)."),
    dict(ano="2017", cat="pesquisa", titulo="Bolsa FAPEMIG de gestão em ciência e tecnologia",
         texto="Na UFMG, em 2017."),
    dict(ano="2017", cat="pesquisa", titulo="Artigo no Brazilian Journal of Microbiology",
         texto="Sorovares de leptospirose em Minas Gerais de 2008 a 2012."),
    dict(ano="2016", cat="pesquisa", titulo="Apresentação oral no CBIS 2016",
         texto="Produtividade de hospitais brasileiros pela metodologia DRG."),
    dict(ano="2016", cat="docencia", titulo="Tutor no Centro de Informática em Saúde da Medicina UFMG",
         texto="Curso de extensão sobre aplicativos móveis para troca de dados em saúde."),
    dict(ano="2016", cat="formacao", titulo="Especialização em Informática em Saúde, UNIFESP",
         texto="490 horas, concluída em dezembro de 2016."),
    dict(ano="2014", cat="formacao", titulo="Mestrado em Infectologia e Medicina Tropical, UFMG",
         texto="Dissertação sobre a produtividade de hospitais brasileiros pela metodologia DRG, com 145.710 altas."),
    dict(ano="2013", cat="formacao", titulo="Pós-graduação em Infectologia e Medicina Tropical, UFMG",
         texto="Mestrado e doutorado de 2013 a 2019."),
    dict(ano="2010", cat="carreira", titulo="Consultor na IAG Saúde",
         texto="Segurança segundo as normas da SBIS e BI com Pentaho (2010–2012)."),
    dict(ano="2010", cat="formacao", titulo="Bacharel em Ciência da Computação, UFMG",
         texto="Curso iniciado em 2003."),
    dict(ano="2009", cat="carreira", titulo="Gerente de tecnologia",
         texto="Santa Clara Construção e Incorporação (2009–2011)."),
    dict(ano="2007", cat="carreira", titulo="Diretor-presidente da Incubadora de Empresas Tecnológicas da UFMG",
         texto="2007–2008."),
    dict(ano="2003", cat="carreira", titulo="Presidente da UFMG Informática Júnior",
         texto="De 2003 a 2007."),
]

CATEGORIAS = {
    "formacao": ("Formação", "fa-graduation-cap"),
    "carreira": ("Carreira", "fa-briefcase"),
    "pesquisa": ("Pesquisa", "fa-flask"),
    "docencia": ("Docência", "fa-chalkboard-user"),
    "conteudo": ("Conteúdo aberto", "fa-bullhorn"),
}

# Publicações e projetos, agrupados por linha de pesquisa.
# Fontes conferidas em 25/12/2026: os PDFs do Drive e as páginas oficiais (SOL/SBC, JHI, SciELO,
# protocols.io, arXiv, Repositório UFMG, SBIS). "resumo" em texto próprio, só com números
# que estão no trabalho. "caso" é a chave de um estudo de caso do site (ESTUDOS_DE_CASO).
LINHAS_PESQUISA = [
    dict(id="registro", nome="Registro eletrônico e continuidade do cuidado", ic="fa-file-medical",
         texto="Do papel ao prontuário: como a passagem de plantão médico pode ficar mais segura e rastreável."),
    dict(id="dados-ia", nome="Dados clínicos e IA", ic="fa-brain",
         texto="Dados faltantes, qualidade de dados e modelos fundacionais tabulares no CI-IA Saúde da UFMG."),
    dict(id="apps", nome="Aplicativos e sistemas para a saúde", ic="fa-mobile-screen-button",
         texto="Ferramentas digitais pensadas com quem vai usar: pacientes, equipes e a vigilância."),
    dict(id="drg", nome="Gestão hospitalar e DRG", ic="fa-hospital",
         texto="Produtividade de hospitais brasileiros medida pela metodologia do Diagnosis Related Groups."),
    dict(id="infecto", nome="Doenças infecciosas", ic="fa-virus",
         texto="Epidemiologia de doenças infecciosas em Minas Gerais."),
]

# tipo: revista | evento | ferramenta | protocolo | tese | dissertacao | preprint | apresentacao
TIPOS_PUB = {
    "revista": "Artigo em revista", "evento": "Artigo em evento", "ferramenta": "Ferramenta",
    "protocolo": "Protocolo", "tese": "Tese", "dissertacao": "Dissertação", "preprint": "Preprint",
    "apresentacao": "Apresentação em evento",
}

PUBLICACOES = [
    # ---- Registro eletrônico e continuidade do cuidado
    dict(linha="registro", ano="2022", tipo="revista",
         titulo="A feasibility analysis of digital interface to transfer information during doctors’ handovers",
         autores=["José Carlos Serufo Filho", "Bruna Barbosa Coimbra", "Denise Utsch Gonçalves",
                  "Vitor Barbosa Abrantes", "Zilma Silveira Nogueira Reis"],
         onde="Journal of Health Informatics (SBIS), v. 14, n. 1, p. 35–40",
         resumo="Antes de implantar a passagem de plantão digital numa maternidade terciária da UFMG, "
                "analisamos 251 registros escritos de plantões obstétricos e levamos protótipos de tela a 7 médicos. "
                "O requisito central é integrar o sistema ao prontuário eletrônico, e os médicos aceitaram bem "
                "campos no padrão SBAR já preenchidos com dados do prontuário.",
         links=[("Ler o artigo", "https://www.jhi.sbis.org.br/index.php/jhi-sbis/article/view/902")],
         caso="plantao"),
    dict(linha="registro", ano="2019", tipo="tese",
         titulo="Registro eletrônico para a continuidade do cuidado ao paciente: um caso de uso para a passagem de plantão",
         autores=["José Carlos Serufo Filho"],
         onde="Tese de doutorado, PPG em Ciências da Saúde: Infectologia e Medicina Tropical, Faculdade de Medicina da UFMG. "
              "Orientação de Zilma Silveira Nogueira Reis e coorientação de Denise Utsch Gonçalves",
         resumo="A tese mediu a qualidade da informação escrita na passagem de plantão obstétrica antes de um sistema "
                "ligado ao prontuário, com revisão de literatura, levantamento de requisitos, validação de telas e a fase "
                "inicial de um estudo antes e depois. Nos 251 registros analisados, os itens do SBAR apareceram de 77,5% a "
                "99,6% das vezes, e cada sessão durou em média 17,4 minutos.",
         links=[("Repositório UFMG", "https://hdl.handle.net/1843/74974")],
         caso="plantao"),
    dict(linha="registro", ano="2019", tipo="protocolo",
         titulo="Electronic Record for Continuity of Patient Care: A use case for Doctor’s handovers, in a tertiary maternity",
         autores=["José Carlos Serufo Filho", "Denise D. Utsch Gonçalves", "Zilma Reis"],
         onde="protocols.io",
         resumo="Protocolo do estudo controlado antes e depois sobre as sessões de passagem de plantão na Maternidade do "
                "Hospital das Clínicas da UFMG. Descreve como cronometrar a sessão, contar interrupções e avaliar o "
                "documento escrito, para medir qualidade, duração, rastreabilidade e segurança.",
         links=[("Ver o protocolo", "https://doi.org/10.17504/protocols.io.vq7e5zn")]),
    dict(linha="registro", ano="2019", tipo="protocolo",
         titulo="Feasibility of a connected interface implementation to foster the continuity of inpatient care: "
                "a pilot protocol for physicians handovers, in a tertiary maternity",
         autores=["José Carlos Serufo Filho", "Denise D. Utsch Gonçalves", "Vitor Barbosa Abrantes",
                  "Bruna Barbosa Coimbra", "Zilma Reis"],
         onde="protocols.io",
         resumo="Protocolo piloto que acompanha o anterior e trata da viabilidade de implantar a interface conectada "
                "ao prontuário na passagem de plantão médico da mesma maternidade.",
         links=[("Ver o protocolo", "https://doi.org/10.17504/protocols.io.yewftfe")]),
    # ---- Dados clínicos e IA
    dict(linha="dados-ia", ano="2026", tipo="ferramenta",
         titulo="MIST-Saúde: uma ferramenta flexível de imputação semântica de dados clínicos tabulares",
         autores=["Arthur Henrique Quaresma", "Caio Fabri", "Davi Augusto Rodrigues", "Izadora Ganem",
                  "Guilherme Dal Bianco", "José Carlos Serufo Filho", "Leonardo Rocha", "Milena Marcolino",
                  "Marcos André Gonçalves"],
         onde="Anais Estendidos do XXVI Simpósio Brasileiro de Computação Aplicada à Saúde (SBCAS 2026), "
              "Trilha de Ferramentas e Aplicações, p. 168–173",
         resumo="Ferramenta para preencher dados ausentes em tabelas clínicas, que reúne métodos clássicos (média, KNN, "
                "MissForest, MICE e GAIN) e um conjunto baseado no modelo fundacional TabPFN. Vem como biblioteca Python, "
                "API e interface web, e foi apresentada com uma coorte de cerca de 16 mil pacientes internados por COVID-19 "
                "em 25 hospitais.",
         links=[("Ler o artigo", "https://sol.sbc.org.br/index.php/sbcas_estendido/article/view/43818")]),
    dict(linha="dados-ia", ano="2025", tipo="evento",
         titulo="Avaliando as limitações e potenciais do algoritmo k-vizinhos mais próximos (kNN) na imputação de dados clínicos",
         autores=[],
         onde="40º Simpósio Brasileiro de Banco de Dados (SBBD 2025), artigo curto",
         resumo="",
         links=[("Ler o artigo", "https://sol.sbc.org.br/index.php/sbbd/article/view/37288")]),
    # ---- Aplicativos e sistemas para a saúde
    dict(linha="apps", ano="2025", tipo="apresentacao",
         titulo="Avatares inteligentes para comunicação e engajamento de pacientes ao tratamento em saúde",
         autores=["José Carlos Serufo Filho", "Luciano Romero Soares de Lima"],
         onde="2ª Jornada de Saúde Digital da Sociedade Brasileira de Informática em Saúde (SBIS), outubro de 2025",
         resumo="Proposta de um avatar de atendimento que conversa por texto, voz e imagem e ancora cada resposta nos "
                "documentos do paciente, com um modelo de linguagem e busca por RAG. Antes de responder, o sistema confere "
                "a data de validade de cada documento: se a receita venceu, o avatar avisa e orienta o paciente a procurar o médico.",
         links=[],
         caso="avatares"),
    dict(linha="apps", ano="2021", tipo="evento",
         titulo="A System for Structuring, Storage and Georeferenciation of Dengue Vector Surveillance Data",
         autores=[],
         onde="MEDINFO 2021: One World, One Health (Studies in Health Technology and Informatics, v. 290)",
         resumo="", links=[]),
    dict(linha="apps", ano="2018", tipo="evento",
         titulo="GLOBIN: conteúdo e funcionalidades para um aplicativo em doença falciforme",
         autores=["Sônia Aparecida dos Santos Pereira", "José Carlos Serufo Filho", "Sumaya Giarola Cecilio",
                  "Ilka Afonso Reis", "Heloísa de Carvalho Torres"],
         onde="XVI Congresso Brasileiro de Informática em Saúde (CBIS 2018), Fortaleza, anais a partir da p. 513",
         resumo="Com 21 jovens de 13 a 24 anos atendidos no Hemocentro de Belo Horizonte, o estudo definiu o conteúdo de um "
                "aplicativo com avatar para o autocuidado na doença falciforme. Os jovens pediram lembretes de remédio e "
                "de hidratação, apoio para lidar com a dor, registro do ânimo e contato com outros jovens e com a equipe; "
                "todos quiseram um avatar personalizado.",
         links=[("Anais do CBIS 2018 (PDF)", "https://www.sbis.org.br/biblioteca_virtual/cbis/Anais_CBIS_2018_Artigos_Completos.pdf")],
         caso="globin"),
    # ---- Gestão hospitalar e DRG
    dict(linha="drg", ano="2016", tipo="evento",
         titulo="Avaliação da produtividade de hospitais brasileiros pela metodologia do Diagnosis Related Group (DRG)",
         autores=["José Carlos Serufo Filho", "Renato Camargos Couto"],
         onde="XV Congresso Brasileiro de Informática em Saúde (CBIS 2016), Goiânia, apresentação oral, p. 19–28",
         resumo="Com 145.710 internações de 2012 a 2014 classificadas em 424 DRG, o trabalho comparou o tempo de internação "
                "com o de hospitais americanos. A permanência passou da mediana americana em 63,7% dos DRG clínicos e em "
                "34,2% dos cirúrgicos, e a complexidade dos casos explica só parte dessa diferença.",
         links=[("Versão preprint no arXiv", "https://arxiv.org/abs/1412.3801")]),
    dict(linha="drg", ano="2014", tipo="dissertacao",
         titulo="Avaliação da produtividade de hospitais brasileiros pela metodologia do Diagnosis Related Groups: "
                "145.710 altas em 116 hospitais",
         autores=["José Carlos Serufo Filho"],
         onde="Dissertação de mestrado, PPG em Ciências da Saúde: Infectologia e Medicina Tropical, Faculdade de Medicina da UFMG. "
              "Orientação de Renato Camargos Couto e coorientação de Fernando Martín Biscione",
         resumo="Estudo transversal com 145.710 altas de hospitais de Minas Gerais e Goiás, de 2012 a 2014, que comparou a "
                "produtividade do leito com a de hospitais americanos pela metodologia DRG. A produtividade ficou abaixo, "
                "sobretudo no tratamento clínico, e a complexidade dos casos explica só parte da diferença, o que mostra "
                "espaço para melhorar os processos.",
         links=[("Repositório UFMG", "https://hdl.handle.net/1843/BUBD-9VVLMF")]),
    dict(linha="drg", ano="2014", tipo="preprint",
         titulo="Evaluation of the productivity of Brazilian hospitals by the methodology of diagnosis related group (DRG)",
         autores=["José Carlos Serufo Filho", "Renato Camargos Couto", "Tania Moreira Grillo"],
         onde="arXiv:1412.3801",
         resumo="Versão preprint, em português, do estudo que depois foi apresentado no CBIS 2016.",
         links=[("Ler no arXiv", "https://arxiv.org/abs/1412.3801")]),
    # ---- Doenças infecciosas
    dict(linha="infecto", ano="2017", tipo="revista",
         titulo="Human leptospirosis: occurrence of serovars of Leptospira spp. in the state of Minas Gerais, Brazil, from 2008 to 2012",
         autores=["Marluce Aparecida Assunção Oliveira", "Élida Aparecida Leal", "Max Assunção Correia",
                  "José Carlos Serufo Filho", "Ricardo Souza Dias", "José Carlos Serufo"],
         onde="Brazilian Journal of Microbiology, v. 48, n. 3, p. 483–488",
         resumo="Estudo dos soros de 4.654 pacientes com suspeita de leptospirose enviados à Fundação Ezequiel Dias de 2008 a "
                "2012. Foram 597 reagentes no teste MAT, com predomínio de Icterohaemorrhagiae, e 85,1% dos casos reagentes "
                "eram homens.",
         links=[("Ler o artigo", "https://doi.org/10.1016/j.bjm.2016.12.010")]),
]

# Estudos de caso do site ligados a publicações. Deixe a URL vazia até a página existir.
ESTUDOS_DE_CASO = {
    "plantao": ("Aula: passagem de plantão", "../aulas/informatica-em-saude/passagem-de-plantao.html"),
    "globin": ("Estudo de caso: o app GLOBIN", "../globin/"),
    "avatares": ("Resumo e vídeo do trabalho", "../avatares-inteligentes/"),
}
