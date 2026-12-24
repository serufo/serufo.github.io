# Dados da página "Curso de ciência de dados" (praticas/curso-ciencia-de-dados.html).
# Os notebooks ficam no repositório serufo/datascience_course; aqui só a ordem,
# títulos em português e as ligações com a seção Práticas.
# "dados": True marca notebooks que leem arquivos da própria pasta do repositório.

REPO = "serufo/datascience_course"
RAMO = "master"

MODULOS = [
    {
        "id": "pre-requisitos", "curto": "Pré-requisitos", "num": "00", "nome": "Pré-requisitos", "ic": "fa-screwdriver-wrench",
        "desc": "Python do zero, a matemática que aparece nos modelos (álgebra linear, cálculo numérico e otimização) e a ligação do Python com bancos SQL.",
        "praticas": ["01-python-para-dados", "02-numpy-e-pandas"],
        "grupos": [
            ("Python", [
                ("00-pre-requisitos/1-python/Aula_01.ipynb", "Aula 1: tipos de dados em Python", "aula"),
                ("00-pre-requisitos/1-python/Aula_02.ipynb", "Aula 2: fluxo do programa e estruturas de controle", "aula"),
            ]),
            ("Matemática", [
                ("00-pre-requisitos/2-math/algebra_linear_com_numpy.ipynb", "Álgebra linear com NumPy", "aula"),
                ("00-pre-requisitos/2-math/linear_algebra.ipynb", "Álgebra linear: conceitos", "aula"),
                ("00-pre-requisitos/2-math/orth_proj.ipynb", "Projeções ortogonais e aplicações", "aula"),
                ("00-pre-requisitos/2-math/calculo_numérico.ipynb", "Cálculo numérico: raízes e integrais", "aula"),
                ("00-pre-requisitos/2-math/otimização-I.ipynb", "Otimização I", "aula"),
                ("00-pre-requisitos/2-math/otimização-II.ipynb", "Otimização II: com restrições de igualdade", "aula"),
                ("00-pre-requisitos/2-math/otimização-III.ipynb", "Otimização III: otimização dinâmica", "aula"),
                ("00-pre-requisitos/2-math/otimização-IV.ipynb", "Otimização IV: otimização dinâmica com incerteza", "aula"),
            ]),
            ("SQL", [
                ("00-pre-requisitos/3-sql/0_conectando_python_em_db_sql.ipynb", "Conectando o Python a um banco SQL", "aula", True),
            ]),
        ],
    },
    {
        "id": "eda-estatistica", "curto": "Estatística univariada", "num": "01", "nome": "Python, análise exploratória e estatística univariada", "ic": "fa-chart-simple",
        "desc": "Medidas de centralidade e dispersão, pandas, probabilidade, distribuições, inferência, testes A/B e ANOVA, e SQL integrado ao pandas.",
        "praticas": ["02-numpy-e-pandas", "03-visualizacao-de-dados", "05-estatistica-para-dados", "r1-analise-exploratoria-em-r"],
        "grupos": [
            ("Descrever os dados", [
                ("01-python-EDA-stat-univariada/01 Centralidade/aula_centralidade.ipynb", "Introdução à ciência de dados e medidas de centralidade", "aula"),
                ("01-python-EDA-stat-univariada/01 Centralidade/exercicios_dicionarios.ipynb", "Exercícios de Python: dicionários", "exercício"),
                ("01-python-EDA-stat-univariada/02 Dispersão Associação/aula_dispersao.ipynb", "Dispersão e associação", "aula"),
                ("01-python-EDA-stat-univariada/02 Dispersão Associação/correlações_deepdive.ipynb", "Correlação zero não quer dizer sem relação", "aula"),
            ]),
            ("Pandas", [
                ("01-python-EDA-stat-univariada/03 Pandas/pandas101.ipynb", "Pandas 1: trabalhando com DataFrames", "aula", True),
                ("01-python-EDA-stat-univariada/03 Pandas/pandas102.ipynb", "Pandas 2: modelagem de dados", "aula"),
                ("01-python-EDA-stat-univariada/03 Pandas/Pandas Handson.ipynb", "Laboratório de pandas", "exercício", True),
                ("01-python-EDA-stat-univariada/03 Pandas/Pandas Handson Solução.ipynb", "Laboratório de pandas: solução", "solução", True),
            ]),
            ("Probabilidade e distribuições", [
                ("01-python-EDA-stat-univariada/04 Probabilidades/Probabilidades.ipynb", "Probabilidade", "aula"),
                ("01-python-EDA-stat-univariada/05 Distribuições/aula_distribuicoes.ipynb", "Distribuições de probabilidade", "aula"),
                ("01-python-EDA-stat-univariada/05 Distribuições/exercicios_distribuicoes.ipynb", "Exercícios de distribuições", "exercício"),
                ("01-python-EDA-stat-univariada/05 Distribuições/exercicios_distribuicoes_solucao.ipynb", "Exercícios de distribuições: solução", "solução"),
                ("01-python-EDA-stat-univariada/miscelânia/Teorema_limite_central_e_lei_grandes_numeros.ipynb", "Lei dos grandes números e teorema central do limite", "aula"),
                ("01-python-EDA-stat-univariada/miscelânia/paradoxo_de_simpson.ipynb", "Paradoxo de Simpson", "aula"),
                ("01-python-EDA-stat-univariada/miscelânia/simulando_montyhall.ipynb", "Simulando o problema de Monty Hall", "aula"),
            ]),
            ("Inferência", [
                ("01-python-EDA-stat-univariada/06 Inferência 1/aula_inferencia_1.ipynb", "Introdução à inferência estatística", "aula", True),
                ("01-python-EDA-stat-univariada/06 Inferência 1/NBA.ipynb", "Exercício: dados da NBA", "exercício"),
                ("01-python-EDA-stat-univariada/06 Inferência 1/NBA_solucao.ipynb", "Exercício: dados da NBA, solução", "solução"),
                ("01-python-EDA-stat-univariada/06 Inferência 1/San_Francisco_Salary.ipynb", "Exercício: salários de São Francisco", "exercício"),
                ("01-python-EDA-stat-univariada/06 Inferência 1/San_Francisco_Salary_solucao.ipynb", "Exercício: salários de São Francisco, solução", "solução"),
                ("01-python-EDA-stat-univariada/06 Inferência 1/kc_house_data.ipynb", "Exercício: preços de casas", "exercício"),
                ("01-python-EDA-stat-univariada/06 Inferência 1/kc_house_data Solução.ipynb", "Exercício: preços de casas, solução", "solução"),
                ("01-python-EDA-stat-univariada/07 Inferência 2/aula_inferencia_2.ipynb", "Inferência 2: testes de hipótese", "aula"),
                ("01-python-EDA-stat-univariada/07 Inferência 2/erro tipo I e erro tipo II.ipynb", "Erro tipo I e erro tipo II", "aula"),
                ("01-python-EDA-stat-univariada/07 Inferência 2/inferencia_2_anova.ipynb", "Comparando médias com ANOVA", "aula"),
                ("01-python-EDA-stat-univariada/07 Inferência 2/Inferencia_2_AB_example-blue_green_button.ipynb", "Teste A/B bayesiano: botão azul ou verde", "aula"),
            ]),
            ("SQL com pandas", [
                ("01-python-EDA-stat-univariada/08 SQL1/Teoria de SGBDs e comparação entre SQL e Pandas.ipynb", "Bancos de dados e a comparação entre SQL e pandas", "aula", True),
                ("01-python-EDA-stat-univariada/08 SQL1/SQL, aula de queries.ipynb", "Consultas SQL integradas ao Python e ao pandas", "aula", True),
                ("01-python-EDA-stat-univariada/08 SQL1/SQL, exercícios.ipynb", "Exercícios de SQL", "exercício", True),
            ]),
        ],
    },
    {
        "id": "estatistica-multivariada", "curto": "Regressão", "num": "02", "nome": "Estatística multivariada e regressão", "ic": "fa-chart-line",
        "desc": "Da correlação à regressão múltipla, não linearidades, interações, regressão logística e os sete pecados da regressão.",
        "praticas": ["06-regressao", "07-classificacao-e-metricas", "s4-progressao-do-diabetes"],
        "grupos": [
            ("Regressão linear", [
                ("02-stat-multivariada/01 De Correlação para Regressão/regressao_simples.ipynb", "Da correlação à regressão linear simples", "aula"),
                ("02-stat-multivariada/02 Regressão Linear Multipla/reg_mult.ipynb", "Regressão linear múltipla", "aula"),
                ("02-stat-multivariada/02 Regressão Linear Multipla/exercicios.ipynb", "Exercícios de regressão múltipla", "exercício"),
                ("02-stat-multivariada/02 Regressão Linear Multipla/exercicios_possivel_solucao.ipynb", "Exercícios de regressão múltipla: solução", "solução"),
                ("02-stat-multivariada/02 Regressão Linear Multipla/exercicio_titulos_fazem_diferenca.ipynb", "Exercício: títulos fazem diferença?", "exercício", True),
                ("02-stat-multivariada/02 Regressão Linear Multipla/exercicio_titulos_fazem_diferenca_possivel_solucao.ipynb", "Exercício: títulos fazem diferença? Solução", "solução"),
            ]),
            ("Modelagem", [
                ("02-stat-multivariada/03 Modelagem - Capturando não lineariedades/aula-modelagem1.ipynb", "Capturando não linearidades", "aula", True),
                ("02-stat-multivariada/03 Modelagem - Capturando não lineariedades/endogeneidade.ipynb", "Endogeneidade", "aula"),
                ("02-stat-multivariada/04 Modelagem - Capturando Interações/aula_modelagem2.ipynb", "Capturando interações: tarifas de táxi em Nova York", "aula", True),
                ("02-stat-multivariada/08 Requisitos Regressao- Os sete pecados/7pecados_regrossoes.ipynb", "Os sete pecados da regressão", "aula"),
            ]),
            ("Variável resposta binária", [
                ("02-stat-multivariada/05 Variavel Dependente Binaria 1/aula_logit.ipynb", "Regressão logística", "aula", True),
                ("02-stat-multivariada/06 Variavel Dependente Binaria 2/aula_logit2.ipynb", "A função sigmoide na regressão logística", "aula", True),
            ]),
        ],
    },
    {
        "id": "ml-tabular", "curto": "ML tabular", "num": "03", "nome": "Machine learning com dados tabulares", "ic": "fa-table",
        "desc": "Gradiente descendente, validação, regularização, compressão e agrupamento, classificação e métricas, balanceamento, busca de hiperparâmetros, árvores e conjuntos, pipelines, explicabilidade e seleção de variáveis.",
        "praticas": ["07-classificacao-e-metricas", "08-validacao-e-pipelines", "09-arvores-e-conjuntos", "10-nao-supervisionado", "13-explicabilidade-e-equidade", "s2-imputacao-selecao-e-kfold", "s5-busca-de-algoritmos-e-hiperparametros"],
        "grupos": [
            ("Fundamentos", [
                ("03-machine-learning-tabular-crossection/01 -Introdução ao Machine Learning/machine_learning_intro.ipynb", "Introdução ao machine learning", "aula"),
                ("03-machine-learning-tabular-crossection/02 - Gradient_Descent/gradient_descent_supervised.ipynb", "Gradiente descendente no aprendizado supervisionado", "aula"),
                ("03-machine-learning-tabular-crossection/02 - Gradient_Descent/gradient_descent_unsupervised.ipynb", "Gradiente descendente no aprendizado não supervisionado", "aula"),
                ("03-machine-learning-tabular-crossection/03 - Validating_Models/pratica_guiada_1.ipynb", "Validação de modelos com validação cruzada", "aula"),
                ("03-machine-learning-tabular-crossection/03 - Validating_Models/pratica_guiada_2.ipynb", "Prática guiada: dígitos escritos à mão", "aula"),
                ("03-machine-learning-tabular-crossection/03 - Validating_Models/exercicio.ipynb", "Exercícios de validação", "exercício", True),
                ("03-machine-learning-tabular-crossection/04 - Regularization/regularizacao.ipynb", "Regularização", "aula", True),
                ("03-machine-learning-tabular-crossection/Miscelânia/Dimensionalidade/maldicao_da_dimensionalidade.ipynb", "Maldição da dimensionalidade", "aula"),
            ]),
            ("Não supervisionado", [
                ("03-machine-learning-tabular-crossection/05 - Data_Compression/data_compression_theory.ipynb", "Compressão de dados e redução de dimensionalidade", "aula", True),
                ("03-machine-learning-tabular-crossection/06 - Clustering/01/clustering_1.ipynb", "Agrupamento 1", "aula", True),
                ("03-machine-learning-tabular-crossection/06 - Clustering/02/clustering_2.ipynb", "Agrupamento 2", "aula", True),
            ]),
            ("Classificação", [
                ("03-machine-learning-tabular-crossection/07 - Classification_1 - O que é Diferente/classification_1_binary_1.ipynb", "Classificação: o que muda em relação à regressão", "aula", True),
                ("03-machine-learning-tabular-crossection/07 - Classification_1 - O que é Diferente/titanic.ipynb", "Classificação com o Titanic", "aula", True),
                ("03-machine-learning-tabular-crossection/08 - Classification_2 - Métricas/métricas.ipynb", "Métricas de avaliação dos modelos", "aula", True),
                ("03-machine-learning-tabular-crossection/09 - Balanceamento/classification_2_binary_2.ipynb", "Classes desbalanceadas", "aula", True),
            ]),
            ("Ajuste e conjuntos", [
                ("03-machine-learning-tabular-crossection/10 - Parametrização/GridSearch.ipynb", "Busca de hiperparâmetros com GridSearchCV", "aula"),
                ("03-machine-learning-tabular-crossection/10 - Parametrização/optimizer.ipynb", "Otimização bayesiana no lugar da busca em grade", "aula"),
                ("03-machine-learning-tabular-crossection/11 - Decision Tree/decision_tree.ipynb", "Árvores de decisão", "aula", True),
                ("03-machine-learning-tabular-crossection/11 - Decision Tree/intro_ensemble.ipynb", "Teoria dos conjuntos de modelos (ensembles)", "aula"),
                ("03-machine-learning-tabular-crossection/12 - Ensambles 1/ensambles1.ipynb", "Conjuntos de modelos: bagging, florestas e boosting", "aula", True),
            ]),
            ("Pipelines, explicação e seleção", [
                ("03-machine-learning-tabular-crossection/14 - Pipelines/2018/pipelines.ipynb", "Pipelines na prática", "aula", True),
                ("03-machine-learning-tabular-crossection/14 - Pipelines/2018/pickle.ipynb", "Salvando o modelo com pickle", "aula"),
                ("03-machine-learning-tabular-crossection/14 - Pipelines/2018/carregando_modelo_salvo.ipynb", "Carregando um modelo salvo", "aula"),
                ("03-machine-learning-tabular-crossection/15 - Explaining Black Box Models/open_the_black_box.ipynb", "Abrindo a caixa-preta dos modelos", "aula"),
                ("03-machine-learning-tabular-crossection/15 - Explaining Black Box Models/other/comparando_diferentes_modelos_metricas.ipynb", "Laboratório: comparando modelos", "exercício", True),
                ("03-machine-learning-tabular-crossection/15 - Explaining Black Box Models/other/comparando_diferentes_modelos_feat_importance.ipynb", "Importância das variáveis em conjuntos de modelos", "aula", True),
                ("03-machine-learning-tabular-crossection/16 - Feature Selection/feature_selection.ipynb", "Seleção de variáveis", "aula", True),
            ]),
        ],
    },
    {
        "id": "series-temporais", "curto": "Séries temporais", "num": "04", "nome": "Séries temporais", "ic": "fa-clock-rotate-left",
        "desc": "Dados autocorrelacionados, decomposição, modelos ARIMA e SARIMAX com variáveis externas.",
        "praticas": ["s7-sindrome-gripal-serie-temporal", "e6-previsao-de-demanda"],
        "grupos": [
            ("Séries temporais", [
                ("04-machine-learning-tabular-panel-timeseries/02 - Auto Correlated Variables/time_series_theory.ipynb", "Séries temporais 1: introdução e primeiros modelos", "aula"),
                ("04-machine-learning-tabular-panel-timeseries/01 - Auto Correlated Variables/time_series.ipynb", "Séries temporais na prática", "aula", True),
                ("04-machine-learning-tabular-panel-timeseries/02 - Auto Correlated Variables/time_series_practice.ipynb", "Prática de séries temporais", "exercício", True),
                ("04-machine-learning-tabular-panel-timeseries/01 - Auto Correlated Variables/kaggle_with_sarimax.ipynb", "SARIMAX com variáveis externas", "aula", True),
            ]),
        ],
    },
    {
        "id": "ml-nao-tabular", "curto": "Imagens e texto", "num": "05", "nome": "Machine learning com imagens, texto e sequências", "ic": "fa-image",
        "desc": "Redes recorrentes para sequências, redes convolucionais para imagens e processamento de linguagem natural.",
        "praticas": ["11-redes-neurais", "12-texto-e-busca", "e2-atendimento-ao-cliente"],
        "grupos": [
            ("Dados não tabulares", [
                ("05-machine-learning-nao-tabular/00-tabular-auto-correlacionado/rnns.ipynb", "Redes neurais recorrentes", "aula", True),
                ("05-machine-learning-nao-tabular/01-imagem/compviz_01.ipynb", "Visão computacional: rede convolucional com dígitos", "aula"),
                ("05-machine-learning-nao-tabular/02-texto/01_NLP_01/class_1.ipynb", "Linguagem natural 1", "aula"),
                ("05-machine-learning-nao-tabular/02-texto/02_NLP_02/nlp_2.ipynb", "Linguagem natural 2: pré-processamento e modelos modernos", "aula", True),
            ]),
        ],
    },
    {
        "id": "derivando-modelos", "curto": "Modelos por dentro", "num": "06", "nome": "Derivando os modelos", "ic": "fa-square-root-variable",
        "desc": "Os modelos por dentro: regressão linear, árvores de decisão, Naive Bayes e redes neurais construídos passo a passo.",
        "praticas": ["06-regressao", "09-arvores-e-conjuntos", "11-redes-neurais"],
        "grupos": [
            ("Modelos por dentro", [
                ("06-derivando-modelos/01_regressoes_lineares/regressao_simples.ipynb", "Regressão linear por dentro", "aula", True),
                ("06-derivando-modelos/02_arvores_decisao/decision_tree.ipynb", "Árvores de decisão por dentro", "aula", True),
                ("06-derivando-modelos/04_bayes/Naive_Bayes.ipynb", "Naive Bayes", "aula"),
                ("06-derivando-modelos/05_redes_neurais/redes_neurais_01.ipynb", "Redes neurais 1", "aula"),
            ]),
        ],
    },
    {
        "id": "recomendacao", "curto": "Recomendação", "num": "07", "nome": "Sistemas de recomendação", "ic": "fa-thumbs-up",
        "desc": "Sistemas que preveem o que cada cliente quer: filtragem colaborativa, conteúdo e avaliação.",
        "praticas": ["e5-sistema-de-recomendacao"],
        "grupos": [
            ("Recomendação", [
                ("07-sistemas-recomendação/01_Recommendation_Systems/recomendacao.ipynb", "Sistemas de recomendação 1", "aula", True),
                ("07-sistemas-recomendação/02_Recommendation_Systems/recomendacao.ipynb", "Sistemas de recomendação 2", "aula", True),
            ]),
        ],
    },
    {
        "id": "visualizacao", "curto": "Visualização", "num": "09", "nome": "Visualização de dados", "ic": "fa-chart-pie",
        "desc": "Matplotlib, seaborn, Bokeh, GeoPandas, HoloViews, Kepler e Folium, de gráficos estáticos a mapas interativos.",
        "praticas": ["03-visualizacao-de-dados", "14-graficos-interativos-e-paineis", "e1-bi-painel-de-vendas"],
        "grupos": [
            ("Gráficos", [
                ("09-Viz/01_matplotlib/0_matplotlib_overview.ipynb", "Matplotlib: visão geral", "aula"),
                ("09-Viz/02_seaborn/viz_seaborn_1.ipynb", "Seaborn 1", "aula", True),
                ("09-Viz/02_seaborn/viz_seaborn_2.ipynb", "Seaborn 2", "aula"),
                ("09-Viz/02_seaborn/viz_seaborn_3.ipynb", "Seaborn 3: anotações e textos", "aula", True),
                ("09-Viz/03_bokeh/01_bokeh.ipynb", "Bokeh: gráficos interativos", "aula", True),
                ("09-Viz/08_holoviews/01_holoviews_apply_to_pandas.ipynb", "HoloViews com pandas", "aula"),
            ]),
            ("Mapas", [
                ("09-Viz/06_geopandas/00_geopandas.ipynb", "Análises espaciais com GeoPandas", "aula", True),
                ("09-Viz/09_kepler/00_kepler.ipynb", "Mapas com Kepler", "aula", True),
                ("09-Viz/12_folium/00_folium.ipynb", "Mapas com Folium", "aula", True),
                ("09-Viz/12_folium/02_folium.ipynb", "Folium: traçando rotas", "aula", True),
            ]),
        ],
    },
    {
        "id": "dados", "curto": "Engenharia de dados", "num": "98", "nome": "Fontes e engenharia de dados", "ic": "fa-database",
        "desc": "SQLite com pandas, consumo e criação de APIs, raspagem da web, grafos com NetworkX e processamento distribuído com Dask.",
        "praticas": ["02-numpy-e-pandas"],
        "grupos": [
            ("Obter dados", [
                ("98-dados/Datasets/SQLite e Pandas.ipynb", "SQLite com pandas", "aula", True),
                ("98-dados/api/consultando APIs/apis.ipynb", "O que é uma API e como consultar", "aula", True),
                ("98-dados/api/criando APIs/criando_modelo_ml.ipynb", "Criando um modelo para servir numa API", "aula", True),
                ("98-dados/api/criando APIs/webservice.ipynb", "Criando um serviço web", "aula"),
                ("98-dados/scraping/bs4.ipynb", "Raspagem da web com Requests e Beautiful Soup", "aula"),
            ]),
            ("Grafos", [
                ("98-dados/grafos/grafos.ipynb", "Grafos", "aula", True),
                ("98-dados/grafos/basic-network-analysis-tutorial.ipynb", "Análise de redes: tutorial básico", "aula", True),
            ]),
            ("Dask", [
                ("98-dados/programacao_distribuida_com_DASK/Dask_consolidado_portugues.ipynb", "Dask em português: material consolidado", "aula"),
                ("98-dados/programacao_distribuida_com_DASK/00_overview.ipynb", "Dask: visão geral", "aula"),
                ("98-dados/programacao_distribuida_com_DASK/04_dataframe.ipynb", "Dask DataFrame", "aula"),
                ("98-dados/programacao_distribuida_com_DASK/08_machine_learning.ipynb", "Machine learning com Dask", "aula"),
            ]),
        ],
    },
]
