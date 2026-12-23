# Conteúdo das aulas "Conceitos de IA" (texto próprio, baseado no compêndio
# "Revisão Completa de Conceitos de IA" do Prof. Serufo).

MODULOS = [
    ("Fundamentos", "De onde veio a IA, o que ela pretende ser e como classificá-la."),
    ("IA simbólica", "Conhecimento escrito em regras e a busca pelo melhor caminho."),
    ("Aprendizado supervisionado", "Modelos que aprendem com exemplos rotulados e como medi-los."),
    ("Aprendizado não supervisionado", "Encontrar grupos e estrutura em dados sem rótulo."),
    ("Deep learning", "Redes neurais, imagens, sequências e a arquitetura Transformer."),
    ("Tópicos avançados", "Linguagem, visão, IA generativa, dados distribuídos e explicações."),
]

# (número, módulo, título, resumo, minutos)
PLANO = [
    (1, 1, "De Dartmouth ao verão da IA", "Como o campo nasceu em 1956, os dois invernos e os três pilares do progresso.", 6),
    (2, 1, "Máquinas pensam? Turing, Searle e a IA forte", "O jogo da imitação, o quarto chinês e por que o debate voltou com os LLMs.", 7),
    (3, 1, "Tipos de IA e o caminho para a AGI", "IA estreita, geral e superinteligência, e o que falta para a AGI.", 6),
    (4, 2, "Sistemas especialistas e ontologias", "Regras SE-ENTÃO, RDF e OWL, e como validar conhecimento escrito à mão.", 8),
    (5, 2, "Busca: Dijkstra e A*", "Caminho mais curto, heurísticas admissíveis e um demonstrador para comparar.", 7),
    (6, 3, "Regressão e árvores de decisão", "Prever números e classes; por que árvores sozinhas decoram os dados.", 7),
    (7, 3, "Matriz de confusão e métricas de classificação", "Acurácia, precisão, revocação, F1 e AUC, e quando cada uma engana.", 8),
    (8, 3, "Métricas de regressão e validação cruzada", "MAE, RMSE e R²; holdout, k-fold, estratificado e leave-one-out.", 7),
    (9, 4, "Agrupamento: K-Means e DBSCAN", "Grupos por centro ou por densidade, e o método do cotovelo.", 7),
    (10, 4, "PCA e como validar agrupamentos", "Reduzir dimensões; silhueta, Davies-Bouldin e ARI.", 7),
    (11, 5, "Como uma rede neural aprende", "Neurônios, camadas, função de perda, retropropagação e gradiente.", 7),
    (12, 5, "CNNs: redes que enxergam", "Convolução, pooling e a hierarquia de características em imagens.", 7),
    (13, 5, "RNNs, LSTMs e Transformers", "Memória em sequências, o gradiente que some e a auto-atenção.", 8),
    (14, 6, "Linguagem natural: embeddings, BERT e BLEU", "Do TF-IDF ao BERT, e como medir tradução automática.", 8),
    (15, 6, "Visão computacional: U-Net, IoU, Dice e mAP", "Segmentar imagens médicas e medir sobreposição e detecção.", 8),
    (16, 6, "IA generativa: GANs, difusão e LLMs", "Como modelos criam conteúdo e como avaliar com IS e FID.", 8),
    (17, 6, "Aprendizagem federada", "Treinar entre hospitais sem tirar os dados de lá.", 6),
    (18, 6, "IA explicável: LIME e SHAP", "Explicar uma previsão e julgar se a explicação é fiel.", 7),
]

AULAS = {}

AULAS[1] = dict(
    objetivos=[
        "Situar o nascimento da IA no workshop de Dartmouth, em 1956.",
        "Entender por que o campo passou por dois invernos.",
        "Reconhecer os três pilares que explicam o momento atual.",
    ],
    corpo="""
<h2>Um nome escolhido de propósito</h2>
<p>A inteligência artificial ganhou nome antes de ganhar resultados. Em 1955, John McCarthy, Marvin Minsky, Nathaniel Rochester e Claude Shannon escreveram a proposta de um encontro de verão no Dartmouth College, nos Estados Unidos. Foi nesse texto que McCarthy usou a expressão "inteligência artificial", escolhida por ser neutra e não se confundir com a cibernética ou a teoria dos autômatos.</p>
<p>A proposta partia de uma aposta ousada: todo aspecto da aprendizagem, ou de qualquer outra marca da inteligência, poderia ser descrito com tanta precisão que uma máquina seria capaz de simulá-lo. Os temas listados ainda soam atuais: linguagem, redes neurais, abstração, criatividade e máquinas que melhoram a si mesmas.</p>
<p>O encontro de 1956 durou cerca de oito semanas e foi mais uma longa conversa de ideias do que um projeto com entregas. Mesmo assim, deu ao campo um nome, uma agenda e uma comunidade de pesquisadores.</p>

<h2>Otimismo, depois inverno</h2>
<p>Entre 1956 e o começo dos anos 1970, os programas de IA resolviam problemas de álgebra, provavam teoremas de geometria e davam os primeiros passos em linguagem. Com financiamento farto de agências como a DARPA, muitos pesquisadores previram uma máquina plenamente inteligente em menos de 20 anos.</p>
<p>A previsão subestimou o mundo real. Críticas como o relatório Lighthill, no Reino Unido, e a pressão do Congresso americano levaram a cortes fortes por volta de 1974. Foi o primeiro <strong>inverno da IA</strong>.</p>
<p>Nos anos 1980, o campo voltou com os <strong>sistemas especialistas</strong>, programas de regras que viraram produto, e com um grande programa do governo japonês. A indústria chegou a bilhões de dólares. No início dos anos 1990, esses sistemas se mostraram caros de manter e limitados ao seu nicho, e veio o segundo inverno.</p>

<div class="linha-tempo" role="list" aria-label="Linha do tempo da IA">
  <div role="listitem"><b>1956</b><span>Workshop de Dartmouth dá nome ao campo</span></div>
  <div role="listitem"><b>1974</b><span>Cortes de verba: primeiro inverno</span></div>
  <div role="listitem"><b>Anos 1980</b><span>Sistemas especialistas viram indústria</span></div>
  <div role="listitem"><b>Início dos 1990</b><span>Custo e limites: segundo inverno</span></div>
  <div role="listitem"><b>Anos 2010</b><span>Deep learning com GPUs e muitos dados</span></div>
  <div role="listitem"><b>2017</b><span>Arquitetura Transformer, base dos LLMs</span></div>
</div>

<h2>O verão atual e os três pilares</h2>
<p>A fase atual começou nos anos 2000 e acelerou na década de 2010. Ela não veio de um único algoritmo, mas do encontro de três pilares:</p>
<ul>
  <li><strong>Algoritmos:</strong> métodos matemáticos sólidos de aprendizado de máquina, o deep learning e, em 2017, o Transformer.</li>
  <li><strong>Computação:</strong> hardware potente, sobretudo as GPUs, que fazem milhares de contas em paralelo.</li>
  <li><strong>Dados:</strong> conjuntos imensos, coletados em escala.</li>
</ul>
<p>A lição dessa história é que uma boa ideia pode ficar parada por anos até que a computação e os dados alcancem o que ela precisa. As redes neurais, por exemplo, vinham sendo estudadas desde os anos 1940 e 1950 e só mostraram sua força quando os outros dois pilares chegaram.</p>
""",
    saude="""<p>O ciclo de promessa e frustração também acontece dentro de hospitais e clínicas. Diante de uma ferramenta nova, vale fazer as perguntas dos três pilares: os dados usados para treinar se parecem com os nossos pacientes? Temos a infraestrutura para rodar e manter a ferramenta? O algoritmo foi validado na tarefa que queremos?</p>""",
    frase="A IA avança quando algoritmos, computação e dados amadurecem juntos; quando um deles falta, as promessas esfriam.",
    quiz=[
        ("Por que McCarthy escolheu a expressão \"inteligência artificial\"?", "Por ser um nome neutro, que separava o novo campo da cibernética e da teoria dos autômatos."),
        ("O que levou ao primeiro inverno da IA?", "Promessas grandes que não se cumpriram, críticas como o relatório Lighthill e cortes de financiamento por volta de 1974."),
        ("Quais são os três pilares do progresso em IA?", "Avanços em algoritmos, poder de computação e disponibilidade de dados."),
    ],
    serie=None,
)

AULAS[2] = dict(
    objetivos=[
        "Explicar o Teste de Turing e o que ele mede.",
        "Contar o argumento do quarto chinês e sua conclusão.",
        "Diferenciar IA forte de IA fraca.",
    ],
    corpo="""
<h2>O jogo da imitação</h2>
<p>Em 1950, no artigo "Computing Machinery and Intelligence", Alan Turing achou a pergunta "as máquinas podem pensar?" vaga demais para ser útil, porque nem "máquina" nem "pensar" tinham definição clara. Ele propôs trocar a pergunta por um teste.</p>
<p>No <strong>jogo da imitação</strong>, hoje chamado de <strong>Teste de Turing</strong>, um juiz humano conversa por texto com dois interlocutores, uma pessoa e uma máquina, sem saber quem é quem. Se o juiz não consegue distinguir a máquina de forma confiável, ela passa no teste.</p>
<p>Turing não dizia que uma máquina aprovada pensa como nós. Ele oferecia um critério prático, baseado no comportamento que podemos observar, e não em estados internos que não conseguimos ver.</p>
<p>O teste recebe duas críticas principais. Ele premia a imitação, e uma máquina poderia enganar o juiz sem entender o que diz. E ele olha só para texto, deixando de fora percepção, movimento e outras formas de inteligência.</p>

<h2>O quarto chinês</h2>
<p>Em 1980, o filósofo John Searle propôs a crítica mais conhecida. Imagine uma pessoa que só fala inglês, trancada numa sala. Pela fresta da porta, ela recebe papéis com símbolos chineses, que para ela são rabiscos. Ela também tem um livro de regras, em inglês, que diz quais símbolos devolver para cada combinação recebida.</p>
<p>Seguindo as regras, ela devolve respostas que um falante nativo aceitaria. Quem está do lado de fora acha que ali dentro alguém entende chinês. Mas a pessoa não entende uma palavra: só manipula símbolos.</p>
<p>A conclusão de Searle é que um programa também só manipula símbolos. A <strong>sintaxe</strong>, as regras de manipulação, não basta para produzir <strong>semântica</strong>, o significado.</p>

<h2>IA forte e IA fraca</h2>
<ul>
  <li><strong>IA forte:</strong> um computador com o programa certo não apenas simula uma mente, ele <em>é</em> uma mente, com compreensão real.</li>
  <li><strong>IA fraca:</strong> o computador simula o pensamento. A compreensão é "como se", mas a simulação continua sendo uma ferramenta poderosa para estudar a mente e resolver problemas.</li>
</ul>
<p>Searle aceita a IA fraca e rejeita a forte. Para ele, o significado depende de processos biológicos que um programa puramente sintático não reproduz. Houve réplicas famosas. A <strong>resposta dos sistemas</strong> diz que a pessoa não entende, mas a sala inteira, com o livro e os papéis, entende. A <strong>resposta do robô</strong> diz que a compreensão surgiria se o sistema tivesse sensores e agisse no mundo.</p>
<p>O debate voltou com força. Os grandes modelos de linguagem conversam com uma fluência que passa em variantes do Teste de Turing, e a pergunta de Searle continua aberta: isso é compreensão ou uma simulação sintática muito sofisticada?</p>
""",
    saude="""<p>Fluência não é prova de acerto. Um resumo clínico bem escrito por um modelo de linguagem pode conter um erro dito com toda a confiança. Por isso, em saúde, o que conta é o desempenho medido na tarefa, com casos reais e conferência por especialistas, e não a impressão que a conversa deixa.</p>""",
    frase="Parecer que entende não é o mesmo que entender, e em saúde o que vale é o desempenho medido.",
    quiz=[
        ("O que o Teste de Turing avalia, segundo o próprio Turing?", "O comportamento observável: se a máquina consegue se passar por humana numa conversa por texto, sem afirmar nada sobre o que se passa dentro dela."),
        ("Qual é a conclusão do quarto chinês?", "Que manipular símbolos por regras (sintaxe) não é suficiente para entender o significado (semântica)."),
        ("Qual a diferença entre IA forte e IA fraca?", "A forte afirma que o programa certo é uma mente de verdade; a fraca diz que ele apenas simula o pensamento, o que já é muito útil."),
    ],
    serie=None,
)

AULAS[3] = dict(
    objetivos=[
        "Classificar sistemas de IA por capacidade e por funcionalidade.",
        "Reconhecer que a IA em uso hoje é estreita.",
        "Listar as três frentes que separam o presente da AGI.",
    ],
    corpo="""
<h2>Por capacidade</h2>
<ul>
  <li><strong>IA estreita (ANI):</strong> feita e treinada para uma tarefa bem definida, como reconhecer rostos, recomendar filmes ou jogar Go. Na classificação clássica, toda a IA que existe hoje está aqui.</li>
  <li><strong>IA geral (AGI):</strong> teórica. Seria capaz de aprender e resolver qualquer problema intelectual que uma pessoa resolve, em qualquer área. É o objetivo declarado de vários laboratórios grandes.</li>
  <li><strong>Superinteligência (ASI):</strong> hipotética. Superaria as pessoas em praticamente tudo, da criatividade à resolução de problemas.</li>
</ul>

<h2>Por funcionalidade</h2>
<ul>
  <li><strong>Máquinas reativas:</strong> sem memória, só reagem ao estímulo atual. O Deep Blue, que venceu Garry Kasparov no xadrez em 1997, é o exemplo clássico.</li>
  <li><strong>Memória limitada:</strong> usam o passado recente para decidir, como o carro autônomo que acompanha a velocidade dos outros carros. A maior parte da IA atual está aqui.</li>
  <li><strong>Teoria da mente:</strong> ainda teórica. Entenderia emoções, crenças e intenções de outros seres.</li>
  <li><strong>Autoconsciente:</strong> teria consciência de si. Por enquanto, é ficção científica.</li>
</ul>

<h2>O que separa o presente da AGI</h2>
<p>As previsões para a chegada da AGI vão de poucos anos a nunca. Há mais acordo sobre o que precisaria avançar:</p>
<ol>
  <li><strong>Algoritmos.</strong> Muitos pesquisadores duvidam que só aumentar os modelos atuais leve a uma generalização parecida com a humana. Estudam-se arquiteturas cognitivas, que imitam processos de pensamento, e a <strong>IA incorporada</strong>, que defende que a inteligência precisa de um corpo e de sensores para se desenvolver. Esse debate segue em aberto.</li>
  <li><strong>Computação.</strong> As GPUs viabilizaram o salto recente; a AGI provavelmente exigiria outro salto do mesmo tamanho. A computação quântica é citada como candidata, mas ainda está no começo.</li>
  <li><strong>Avaliação.</strong> Definir e medir a AGI já é um problema. O Teste de Turing é considerado insuficiente. Há propostas como os níveis de desempenho do Google DeepMind, de "emergente" a "super-humano", e testes práticos como o "Teste Ikea": montar um móvel a partir do manual, o que exige percepção, destreza e leitura de diagramas.</li>
</ol>
<p>Os modelos de linguagem atuais alcançam nível humano em vários testes de leitura e raciocínio, mas ainda falham em senso comum e em planejamento robusto. É um sinal de que o caminho até a AGI está longe do fim.</p>
""",
    saude="""<p>Toda ferramenta de IA em uso clínico é estreita. Um modelo que lê retinografias para retinopatia diabética faz só isso, e foi testado num certo tipo de câmera e de população. Antes de adotar, a pergunta útil é: para qual tarefa exata ela foi feita, e em quais pacientes foi validada?</p>""",
    frase="A IA de hoje é estreita: excelente na tarefa para a qual foi treinada e testada, e sem garantia fora dela.",
    quiz=[
        ("Em qual categoria por capacidade está a IA usada hoje?", "IA estreita (ANI), feita para tarefas específicas."),
        ("O Deep Blue é que tipo de máquina, pela funcionalidade?", "Uma máquina reativa: não guarda experiências passadas para decidir."),
        ("Quais são as três frentes que precisariam avançar para chegar à AGI?", "Algoritmos, infraestrutura de computação e formas de avaliar e medir a AGI."),
    ],
    serie=None,
)

AULAS[4] = dict(
    objetivos=[
        "Descrever as duas peças de um sistema especialista.",
        "Explicar o que é uma ontologia e como RDF e OWL a representam.",
        "Saber como validar conhecimento escrito em regras e ontologias.",
    ],
    corpo="""
<h2>Conhecimento escrito em símbolos</h2>
<p>Antes do aprendizado de máquina dominar, a principal aposta da IA era a abordagem simbólica, apelidada de GOFAI ("good old-fashioned AI"). A ideia: representar o conhecimento do mundo com símbolos e regras lógicas explícitas, e deixar o computador raciocinar sobre eles. Esse campo se chama <strong>representação de conhecimento e raciocínio</strong>. Ele perdeu espaço, mas volta hoje em abordagens híbridas, que juntam redes neurais e símbolos.</p>

<h2>Sistemas especialistas</h2>
<p>Foram o primeiro grande sucesso comercial da IA, nos anos 1980. Um sistema especialista imita a decisão de um especialista humano num domínio estreito e tem duas peças:</p>
<ul>
  <li><strong>Base de conhecimento:</strong> fatos e regras no formato SE-ENTÃO, como "SE febre E tosse seca, ENTÃO considerar infecção viral". Essas regras saem de entrevistas longas com especialistas, um trabalho chamado engenharia do conhecimento.</li>
  <li><strong>Motor de inferência:</strong> o programa que aplica as regras aos fatos de um caso, como os sintomas de um paciente, e chega a uma conclusão ou recomendação.</li>
</ul>
<p>Foram usados em apoio ao diagnóstico, como o CaDeT, voltado à detecção precoce de câncer, em análise de crédito e em suporte técnico.</p>

<h3>Como validar um sistema especialista</h3>
<ol>
  <li>Comparar com um painel de especialistas independentes, num conjunto de casos de teste, olhando tanto as conclusões quanto o raciocínio.</li>
  <li>Medir <strong>precisão</strong> (quantas conclusões estão corretas), <strong>completude</strong> (se responde a todos os casos relevantes) e <strong>consistência</strong> (se não se contradiz).</li>
  <li>Revisar a base de conhecimento: os fatos estão certos e as regras são logicamente válidas?</li>
  <li>Testar o motor de inferência: ele aplica as regras do jeito certo?</li>
</ol>

<h2>Ontologias</h2>
<p>Se o sistema especialista guarda o "como fazer", a ontologia guarda o "o que é". Ela define formalmente os <strong>conceitos</strong> de um domínio (classes), suas <strong>propriedades</strong> e as <strong>restrições</strong> entre eles (axiomas), de modo que pessoas e máquinas compartilhem o mesmo vocabulário.</p>
<ul>
  <li><strong>RDF:</strong> representa o conhecimento como um grafo de triplas (sujeito, predicado, objeto). Exemplo: (MarieCurie, é_um, Cientista).</li>
  <li><strong>OWL:</strong> acrescenta expressividade e uma semântica formal baseada em lógicas de descrição. Um programa chamado raciocinador deduz fatos que ninguém escreveu. Se toda Cientista é Pessoa e Marie Curie é Cientista, ele conclui que Marie Curie é Pessoa.</li>
</ul>
<p>Um detalhe importante do OWL é a <strong>suposição de mundo aberto</strong>. Num banco de dados comum, o que não está registrado é tratado como falso. Numa ontologia OWL, o que não pode ser provado fica apenas desconhecido.</p>

<h3>Como validar uma ontologia</h3>
<ul>
  <li><strong>Consistência lógica:</strong> o raciocinador procura contradições, como um indivíduo que pertence a duas classes declaradas como disjuntas.</li>
  <li><strong>Correção do domínio:</strong> especialistas conferem se os conceitos e relações representam bem o mundo real e se cobrem o que o uso pretendido precisa.</li>
</ul>
""",
    saude="""<p>A saúde é um dos lugares onde a IA simbólica mais deixou marcas. O MYCIN, criado em Stanford nos anos 1970, recomendava antibióticos para infecções com regras escritas por infectologistas. Hoje, terminologias como a SNOMED CT são construídas sobre lógica de descrição, a mesma base do OWL. E a suposição de mundo aberto tem uma tradução clínica direta: a falta de registro de alergia no prontuário não prova que o paciente não tem alergia.</p>""",
    frase="Regras e ontologias tornam o conhecimento explícito e auditável, mas só valem se especialistas conferirem o conteúdo e um raciocinador conferir a lógica.",
    quiz=[
        ("Quais são as duas peças de um sistema especialista?", "A base de conhecimento, com fatos e regras SE-ENTÃO, e o motor de inferência, que aplica as regras ao caso."),
        ("O que é uma tripla RDF?", "Uma afirmação no formato (sujeito, predicado, objeto), que forma um grafo de conhecimento."),
        ("O que diz a suposição de mundo aberto?", "Que aquilo que não pode ser provado verdadeiro é desconhecido, e não falso."),
    ],
    serie=("Episódio 2: Representação do Conhecimento", "28/12/2026"),
)

AULAS[5] = dict(
    objetivos=[
        "Entender como o algoritmo de Dijkstra encontra caminhos mais curtos.",
        "Ver como a heurística do A* economiza trabalho.",
        "Saber quando o A* garante a melhor rota.",
    ],
    corpo="""
<h2>Busca como resolução de problemas</h2>
<p>Encontrar a rota mais curta num mapa ou a sequência de jogadas para vencer uma partida são problemas de busca. Em geral, eles são representados como um <strong>grafo</strong>: pontos (nós) ligados por arestas, cada uma com um custo, como distância ou tempo.</p>

<h2>Dijkstra: explorar em todas as direções</h2>
<p>Concebido por Edsger Dijkstra em 1956, o algoritmo encontra o caminho mais curto de uma origem para todos os outros nós, desde que nenhuma aresta tenha custo negativo.</p>
<ol>
  <li>A origem recebe distância 0 e todos os outros nós, infinito.</li>
  <li>A cada passo, escolhe o nó ainda não visitado com a menor distância provisória.</li>
  <li>Para cada vizinho dele, calcula a distância passando por ali. Se for menor que a anotada, atualiza.</li>
  <li>Marca o nó como visitado e repete até visitar todos.</li>
</ol>
<p>Dijkstra é uma busca <strong>não informada</strong>: ele não sabe para onde fica o destino e se espalha em círculos a partir da origem. Isso é ótimo quando se quer a rota para todos os destinos, como em roteamento de redes.</p>

<h2>A*: uma estimativa que aponta o destino</h2>
<p>O A* ("A estrela"), publicado em 1968, é uma busca <strong>informada</strong>. Para cada nó <em>n</em>, ele soma o custo já percorrido com uma estimativa do que falta:</p>
<p class="formula">f(n) = g(n) + h(n)</p>
<ul>
  <li><strong>g(n):</strong> custo real da origem até <em>n</em>, como no Dijkstra.</li>
  <li><strong>h(n):</strong> a heurística, uma estimativa do custo de <em>n</em> até o destino.</li>
</ul>
<p>O A* sempre expande o nó com menor <em>f(n)</em>, e por isso caminha em direção ao destino. Dijkstra é um caso particular do A* em que a heurística vale sempre zero.</p>

<div class="demo" id="demo">
  <div class="demo-topo">
    <p class="demo-titulo">Compare no grid: a origem está à esquerda e o destino à direita, com uma parede no meio.</p>
    <div class="action-buttons">
      <button type="button" class="btn btn-secondary" id="btnDij">Rodar Dijkstra</button>
      <button type="button" class="btn btn-primary" id="btnA">Rodar A*</button>
    </div>
  </div>
  <div class="grade" id="grade" aria-hidden="true"></div>
  <p class="demo-saida" id="saida" role="status">Escolha um algoritmo para ver quantas casas ele explora.</p>
</div>

<h2>Quando o A* garante a melhor rota</h2>
<p>Validar um algoritmo de busca é verificar duas garantias: <strong>completude</strong> (se existe caminho, ele acha) e <strong>otimalidade</strong> (o caminho achado é o mais curto). O A* tem as duas se a heurística for <strong>admissível</strong>, ou seja, se nunca superestimar o custo real. A distância em linha reta num mapa é admissível, porque nenhuma rota real é mais curta que ela.</p>
<p>Se a heurística também for <strong>consistente</strong>, a estimativa num nó nunca passa do custo de dar um passo mais a estimativa no vizinho. Aí o A* também nunca precisa reprocessar um nó já visitado.</p>
<div class="tabela-wrap">
<table>
  <thead><tr><th></th><th>Dijkstra</th><th>A*</th></tr></thead>
  <tbody>
    <tr><td>Tipo de busca</td><td>Não informada</td><td>Informada, com heurística</td></tr>
    <tr><td>Melhor uso</td><td>Rotas para todos os destinos</td><td>Rota entre dois pontos</td></tr>
    <tr><td>Exemplos</td><td>Roteamento de redes</td><td>Jogos, robótica, navegação</td></tr>
  </tbody>
</table>
</div>
""",
    saude="""<p>Rotas de ambulância, transporte de pacientes entre unidades e logística de materiais são problemas de caminho mais curto. A lição de validação vale para qualquer sistema de rotas: se a estimativa usada superestima o custo, por exemplo ignorando um atalho real, o sistema pode escolher uma rota pior sem avisar.</p>""",
    frase="Dijkstra explora tudo ao redor da origem; o A* usa uma estimativa honesta do que falta para chegar mais rápido à mesma resposta.",
    quiz=[
        ("Por que Dijkstra é chamado de busca não informada?", "Porque não usa nenhuma estimativa da direção do destino e se expande igualmente em todas as direções."),
        ("O que significa f(n) = g(n) + h(n) no A*?", "O custo já percorrido até n somado à estimativa do custo de n até o destino."),
        ("Que condição garante que o A* encontre o caminho mais curto?", "A heurística ser admissível, isto é, nunca superestimar o custo real até o destino."),
    ],
    serie=("Episódio 1: Algoritmos de Busca", "27/12/2026"),
    demo=True,
)

AULAS[6] = dict(
    objetivos=[
        "Diferenciar regressão (prever um número) de classificação (prever uma classe).",
        "Entender como a regressão logística transforma uma soma em probabilidade.",
        "Saber por que uma árvore de decisão sozinha tende a decorar os dados.",
    ],
    corpo="""
<h2>Aprender com exemplos rotulados</h2>
<p>No aprendizado supervisionado, o modelo recebe exemplos com a resposta certa, os <strong>rótulos</strong>, e aprende uma regra que leva das entradas às saídas. Há dois tipos de tarefa:</p>
<ul>
  <li><strong>Regressão:</strong> prever um valor contínuo, como o preço de um imóvel ou a temperatura de amanhã.</li>
  <li><strong>Classificação:</strong> prever uma categoria, como spam ou não spam.</li>
</ul>

<h2>Regressão linear e regressão logística</h2>
<p>A <strong>regressão linear</strong> supõe que a saída é uma combinação linear das entradas e prevê um número.</p>
<p>A <strong>regressão logística</strong>, apesar do nome, é um modelo de classificação. Ela calcula a mesma soma ponderada das entradas e passa o resultado por uma <strong>função sigmoide</strong>, que espreme qualquer número para o intervalo entre 0 e 1. O resultado é lido como a probabilidade de o caso pertencer à classe positiva. Por dentro, o modelo supõe uma relação linear entre as entradas e o logaritmo da razão de chances (log-odds). Para decidir a classe, aplica-se um limiar, em geral 0,5.</p>

<h2>Árvores de decisão</h2>
<p>A árvore de decisão funciona como um fluxograma. O <strong>nó raiz</strong> contém todos os dados. Cada <strong>nó interno</strong> faz uma pergunta sobre uma característica, como "idade maior que 30?", e cada resposta leva a um ramo. Os <strong>nós folha</strong> dão o resultado.</p>
<p>Para crescer, o algoritmo escolhe, em cada nó, a característica e o ponto de corte que melhor separam os dados, medindo a pureza dos grupos com o índice de Gini ou a entropia. Em árvores de classificação, a folha devolve a classe mais comum; em árvores de regressão, a média dos valores. O algoritmo CART faz os dois tipos.</p>
<p>A grande vantagem é a interpretabilidade: dá para ler e desenhar a lógica, por isso se fala em modelo "caixa-branca".</p>

<h3>O ponto fraco e como validar</h3>
<p>Uma árvore pode continuar se dividindo até acertar cada exemplo de treino, e aí decora os dados em vez de aprender um padrão: é o <strong>superajuste</strong> (overfitting). Ela também é instável, porque pequenas mudanças nos dados geram árvores muito diferentes. As defesas são:</p>
<ul>
  <li><strong>Poda:</strong> cortar ramos que pouco ajudam a prever.</li>
  <li><strong>Critérios de parada:</strong> limitar a profundidade ou exigir um mínimo de exemplos por folha.</li>
  <li><strong>Conjuntos (ensembles):</strong> combinar muitas árvores, como no Random Forest, para um resultado mais estável.</li>
</ul>
<p>Em todos os casos, o desempenho tem de ser medido em dados que o modelo não viu no treino. As próximas duas aulas mostram como.</p>
""",
    saude="""<p>Uma regressão linear pode estimar o tempo de internação; uma regressão logística, a probabilidade de readmissão em 30 dias; uma árvore, uma regra de triagem que a equipe consegue ler. A árvore é atraente justamente por ser legível, mas uma árvore funda que acerta 100% no treino é um alerta de superajuste, não de qualidade.</p>""",
    frase="Regressão prevê números, classificação prevê classes, e um modelo que acerta tudo no treino precisa provar que acerta fora dele.",
    quiz=[
        ("A regressão logística é usada para regressão ou classificação?", "Para classificação: ela estima a probabilidade de um caso pertencer a uma classe."),
        ("O que faz a função sigmoide?", "Transforma qualquer número num valor entre 0 e 1, que é lido como probabilidade."),
        ("Cite duas formas de conter o superajuste de uma árvore.", "Poda, limitar a profundidade ou o mínimo de exemplos por folha, e usar conjuntos como o Random Forest."),
    ],
    serie=("Episódio 3: Aprendizado Supervisionado", "29/12/2026"),
)

AULAS[7] = dict(
    objetivos=[
        "Ler uma matriz de confusão.",
        "Calcular e interpretar acurácia, precisão, revocação e F1.",
        "Entender o que a curva ROC e a AUC resumem.",
    ],
    corpo="""
<h2>A matriz de confusão</h2>
<p>Quase toda métrica de classificação nasce de uma tabela 2x2 que cruza o que o modelo previu com o que era verdade:</p>
<ul>
  <li><strong>Verdadeiro positivo (VP):</strong> previu positivo e era positivo.</li>
  <li><strong>Verdadeiro negativo (VN):</strong> previu negativo e era negativo.</li>
  <li><strong>Falso positivo (FP):</strong> previu positivo, mas era negativo. É o erro tipo I.</li>
  <li><strong>Falso negativo (FN):</strong> previu negativo, mas era positivo. É o erro tipo II.</li>
</ul>

<h2>As métricas</h2>
<div class="tabela-wrap">
<table>
  <thead><tr><th>Métrica</th><th>Fórmula</th><th>Pergunta que responde</th></tr></thead>
  <tbody>
    <tr><td>Acurácia</td><td>(VP + VN) / total</td><td>Quantas previsões acertou?</td></tr>
    <tr><td>Precisão</td><td>VP / (VP + FP)</td><td>Dos que chamou de positivo, quantos eram?</td></tr>
    <tr><td>Revocação</td><td>VP / (VP + FN)</td><td>Dos positivos reais, quantos achou?</td></tr>
    <tr><td>F1</td><td>2 × P × R / (P + R)</td><td>Precisão e revocação estão equilibradas?</td></tr>
  </tbody>
</table>
</div>
<ul>
  <li><strong>Acurácia</strong> é boa para uma visão geral, mas engana quando as classes são desbalanceadas. Se 99% dos casos são negativos, um modelo que sempre responde "negativo" tem 99% de acurácia e não serve para nada.</li>
  <li><strong>Precisão</strong> importa quando o falso positivo custa caro, como um e-mail importante jogado no spam.</li>
  <li><strong>Revocação</strong> (ou sensibilidade) importa quando o falso negativo custa caro, como deixar de diagnosticar um paciente doente.</li>
  <li><strong>F1</strong> é a média harmônica das duas e só fica alta se ambas forem altas. É uma boa escolha com classes desbalanceadas.</li>
</ul>

<h2>Um exemplo com números</h2>
<p>Imagine um rastreamento em 1.000 pessoas, das quais 10 têm a doença. O modelo acerta 8 doentes (VP = 8), deixa passar 2 (FN = 2), alarma 50 pessoas saudáveis (FP = 50) e libera corretamente 940 (VN = 940).</p>
<div class="linha-tempo" role="list" aria-label="Métricas do exemplo">
  <div role="listitem"><b>Acurácia 94,8%</b><span>Parece ótima, mas é puxada pelos 940 negativos.</span></div>
  <div role="listitem"><b>Revocação 80%</b><span>Achou 8 de cada 10 doentes.</span></div>
  <div role="listitem"><b>Precisão 13,8%</b><span>De cada 58 alarmes, só 8 eram doença.</span></div>
  <div role="listitem"><b>F1 23,5%</b><span>Mostra o desequilíbrio que a acurácia esconde.</span></div>
</div>

<h2>Curva ROC e AUC</h2>
<p>Quase todo classificador dá uma pontuação, e o limiar decide o que vira positivo. A <strong>curva ROC</strong> mostra, para cada limiar, a taxa de verdadeiros positivos (revocação) contra a taxa de falsos positivos (FP / (FP + VN)). A <strong>AUC</strong>, a área sob essa curva, é a probabilidade de o modelo dar nota maior a um positivo sorteado do que a um negativo sorteado. Vale 1 num modelo perfeito e 0,5 num modelo que chuta.</p>
<p>A AUC é ótima para comparar modelos sem escolher limiar. Com classes muito desbalanceadas, a curva de precisão e revocação costuma ser mais informativa.</p>
""",
    saude="""<p>Na clínica, revocação é a sensibilidade, e a taxa de verdadeiros negativos é a especificidade. A escolha da métrica é uma escolha clínica: num rastreamento, perder um doente costuma custar mais, e a sensibilidade pesa; num exame que leva a uma cirurgia, o falso positivo pesa mais. Por isso, um artigo que mostra só a acurácia de um modelo para uma doença rara deixa a pergunta principal sem resposta.</p>""",
    frase="A métrica certa é a que mede o erro que mais custa, e a acurácia sozinha quase nunca é ela.",
    quiz=[
        ("Por que a acurácia engana em classes desbalanceadas?", "Porque um modelo que sempre prevê a classe majoritária já tem acurácia alta, mesmo sem encontrar nenhum positivo."),
        ("Quando a revocação é a métrica mais importante?", "Quando o falso negativo custa caro, como deixar de diagnosticar alguém doente."),
        ("O que significa uma AUC de 0,5?", "Que o modelo não separa as classes melhor do que o acaso."),
    ],
    serie=("Episódio 3: Aprendizado Supervisionado", "29/12/2026"),
)

AULAS[8] = dict(
    objetivos=[
        "Escolher entre MAE, MSE, RMSE e R² para avaliar uma regressão.",
        "Entender holdout, k-fold, k-fold estratificado e leave-one-out.",
        "Saber por que a validação mede generalização, e não memória.",
    ],
    corpo="""
<h2>Medindo o erro de uma regressão</h2>
<ul>
  <li><strong>MAE (erro absoluto médio):</strong> a média dos erros em valor absoluto. Fica na mesma unidade do que se prevê e é pouco afetado por valores extremos.</li>
  <li><strong>MSE (erro quadrático médio):</strong> a média dos erros ao quadrado. Pune muito os erros grandes e fica numa unidade ao quadrado, o que dificulta a leitura.</li>
  <li><strong>RMSE:</strong> a raiz do MSE. Volta à unidade original e continua punindo erros grandes.</li>
  <li><strong>R² (coeficiente de determinação):</strong> a fração da variação dos dados que o modelo explica. Um R² de 0,75 explica 75% da variabilidade. Não é uma medida de erro, e pode ficar negativo num modelo muito ruim. O <strong>R² ajustado</strong> penaliza variáveis inúteis e é melhor para comparar modelos com números diferentes de variáveis.</li>
</ul>
<p>Um exemplo mostra a diferença. Se quatro previsões erram por 2, 2, 2 e 10 dias, o MAE é 4 dias e o RMSE é cerca de 5,3 dias. O RMSE subiu por causa de um único erro grande. Se errar feio de vez em quando é grave, olhe o RMSE; se todo erro pesa igual, o MAE é mais fácil de explicar.</p>

<h2>Estratégias de validação</h2>
<p>O que interessa não é o desempenho nos dados de treino, e sim em dados novos. As estratégias de validação estimam essa capacidade de <strong>generalizar</strong>:</p>
<ul>
  <li><strong>Holdout:</strong> separa os dados em treino e teste, por exemplo 80% e 20%. É rápido, mas o resultado muda conforme o sorteio da divisão.</li>
  <li><strong>Validação cruzada k-fold:</strong> divide os dados em k partes (em geral 5 ou 10), treina k vezes deixando uma parte de fora para teste a cada vez, e tira a média das k medidas. É o padrão de referência.</li>
  <li><strong>K-fold estratificado:</strong> mantém em cada parte a mesma proporção de classes do conjunto todo. É essencial quando uma classe é rara, para não haver partes sem nenhum caso dela.</li>
  <li><strong>Leave-one-out:</strong> o caso extremo, com k igual ao número de exemplos. Cada rodada testa um único exemplo. É caro, mas útil para conjuntos muito pequenos.</li>
</ul>
""",
    saude="""<p>Em dados de saúde, dois cuidados se somam aos do compêndio. Primeiro, quando o mesmo paciente tem vários registros, todos eles devem ficar na mesma parte da divisão; senão o modelo vê o paciente no treino e "reconhece" no teste. Segundo, a validação cruzada dentro de um hospital não substitui a validação externa, em outro hospital e outra população, antes do uso clínico.</p>""",
    frase="Escolha a métrica pelo tipo de erro que importa e valide em dados que o modelo nunca viu.",
    quiz=[
        ("Qual métrica pune mais os erros grandes, MAE ou RMSE?", "O RMSE, porque eleva os erros ao quadrado antes de tirar a média."),
        ("Como funciona a validação cruzada k-fold?", "Divide os dados em k partes, treina k vezes deixando uma parte diferente para teste e tira a média dos resultados."),
        ("Quando usar o k-fold estratificado?", "Quando as classes são desbalanceadas, para que cada parte tenha a mesma proporção de classes do conjunto todo."),
    ],
    serie=("Episódio 3: Aprendizado Supervisionado", "29/12/2026"),
)

AULAS[9] = dict(
    objetivos=[
        "Explicar o objetivo do agrupamento em dados sem rótulo.",
        "Seguir os passos do K-Means e escolher k pelo método do cotovelo.",
        "Saber quando o DBSCAN funciona melhor que o K-Means.",
    ],
    corpo="""
<h2>Descobrir estrutura sem rótulos</h2>
<p>No aprendizado não supervisionado, os dados não trazem a resposta certa. O objetivo é descobrir padrões. No <strong>agrupamento</strong> (clustering), queremos grupos em que os pontos de dentro sejam parecidos entre si e diferentes dos pontos de outros grupos.</p>

<h2>K-Means: grupos em torno de centros</h2>
<ol>
  <li>Escolha o número de grupos, <em>k</em>.</li>
  <li>Sorteie <em>k</em> pontos para serem os centros iniciais (centroides).</li>
  <li>Atribua cada ponto ao centro mais próximo, em geral pela distância euclidiana.</li>
  <li>Recalcule cada centro como a média dos pontos do seu grupo.</li>
  <li>Repita os passos 3 e 4 até os grupos pararem de mudar.</li>
</ol>
<h3>Como escolher k</h3>
<p>O <strong>método do cotovelo</strong> roda o K-Means para vários valores de <em>k</em>, por exemplo de 1 a 10, e calcula para cada um a soma dos quadrados das distâncias de cada ponto ao seu centro (WCSS). No gráfico de WCSS contra <em>k</em>, o ponto onde a queda desacelera, formando um "cotovelo", é a escolha usual.</p>
<p>O K-Means é rápido, mas supõe grupos redondos, de tamanho e densidade parecidos. Também depende do sorteio inicial e sofre com valores extremos.</p>

<h2>DBSCAN: grupos por densidade</h2>
<p>O DBSCAN não pede o número de grupos. Ele usa dois parâmetros: <strong>ε (epsilon)</strong>, o raio da vizinhança, e <strong>MinPts</strong>, o mínimo de pontos nesse raio para a região contar como densa. Cada ponto vira:</p>
<ul>
  <li><strong>Ponto central:</strong> tem pelo menos MinPts vizinhos, contando ele mesmo, dentro do raio.</li>
  <li><strong>Ponto de fronteira:</strong> está perto de um ponto central, mas não tem vizinhos suficientes.</li>
  <li><strong>Ruído:</strong> não é nem um nem outro.</li>
</ul>
<p>A partir de um ponto central, o algoritmo expande o grupo com todos os pontos densamente conectados. Por isso ele encontra grupos de formatos irregulares e separa o ruído explicitamente, o que o torna melhor para muitos dados reais.</p>
""",
    saude="""<p>Agrupar pacientes por exames, sinais e evolução pode revelar perfis que ninguém tinha nomeado, os chamados fenótipos. O DBSCAN tem uma vantagem extra: os pontos marcados como ruído são candidatos a casos atípicos que merecem um olhar clínico. Em ambos, o grupo só vale se fizer sentido para quem conhece os pacientes.</p>""",
    frase="O K-Means acha grupos redondos em torno de centros; o DBSCAN acha grupos de qualquer forma e separa o que é ruído.",
    quiz=[
        ("Qual parâmetro o K-Means exige que o DBSCAN não exige?", "O número de grupos, k."),
        ("Como o método do cotovelo ajuda a escolher k?", "Mostrando o ponto em que aumentar k deixa de reduzir muito a soma das distâncias ao centro (WCSS)."),
        ("O que o DBSCAN faz com pontos isolados?", "Classifica como ruído, em vez de forçá-los para dentro de um grupo."),
    ],
    serie=("Episódio 4: Não Supervisionado", "30/12/2026"),
)

AULAS[10] = dict(
    objetivos=[
        "Entender o que o PCA preserva ao reduzir dimensões.",
        "Seguir os cinco passos do PCA.",
        "Avaliar agrupamentos com silhueta, Davies-Bouldin e ARI.",
    ],
    corpo="""
<h2>Muitas variáveis, pouca clareza</h2>
<p>Dados reais costumam ter muitas características. A <strong>redução de dimensionalidade</strong> diminui o número de variáveis mantendo o essencial da estrutura. Isso ajuda contra a "maldição da dimensionalidade", reduz ruído, acelera modelos e permite visualizar dados em 2 ou 3 dimensões.</p>

<h2>PCA: novos eixos que guardam a variação</h2>
<p>A análise de componentes principais (PCA) encontra novos eixos, perpendiculares entre si, chamados <strong>componentes principais</strong>, ordenados pela quantidade de variação dos dados que cada um captura.</p>
<ol>
  <li><strong>Padronize</strong> os dados, para cada variável ter média zero e variância um. O PCA é sensível à escala.</li>
  <li><strong>Calcule a matriz de covariância</strong>, que descreve como as variáveis variam juntas.</li>
  <li><strong>Calcule autovetores e autovalores</strong>: os autovetores são as direções dos novos eixos; os autovalores, quanta variação cada um carrega.</li>
  <li><strong>Ordene</strong> os componentes do maior para o menor autovalor.</li>
  <li><strong>Projete</strong> os dados nos <em>k</em> primeiros componentes.</li>
</ol>

<h2>Como validar um agrupamento</h2>
<p>Sem rótulos, não há resposta certa para comparar. A avaliação usa medidas internas que olham para duas propriedades: <strong>coesão</strong> (pontos do mesmo grupo próximos) e <strong>separação</strong> (grupos distantes entre si).</p>
<ul>
  <li><strong>Silhueta:</strong> para cada ponto, compara <em>a</em>, a distância média aos pontos do próprio grupo, com <em>b</em>, a menor distância média a outro grupo: S = (b − a) / max(a, b). Perto de +1, o ponto está bem encaixado; perto de 0, está na fronteira; perto de −1, provavelmente está no grupo errado. A silhueta geral é a média de todos os pontos.</li>
  <li><strong>Índice de Davies-Bouldin:</strong> a semelhança média de cada grupo com o grupo mais parecido com ele. Quanto <strong>menor</strong>, melhor: grupos compactos e bem separados.</li>
  <li><strong>ARI (índice de Rand ajustado):</strong> quando existem rótulos verdadeiros, por exemplo num teste de referência, compara os grupos encontrados com eles, descontando o acaso.</li>
</ul>
""",
    saude="""<p>O PCA é comum para olhar dados de alta dimensão, como painéis de exames ou expressão gênica, num gráfico de duas dimensões. Uma boa silhueta mostra que os grupos são bem separados na matemática, mas não garante que tenham significado clínico. Essa segunda validação é sempre de especialistas.</p>""",
    frase="O PCA resume muitas variáveis em poucas sem perder a variação principal, e um bom agrupamento é coeso por dentro e separado por fora.",
    quiz=[
        ("Por que padronizar os dados antes do PCA?", "Porque o PCA é sensível à escala, e uma variável de valores grandes dominaria os componentes."),
        ("O que indica uma silhueta perto de −1?", "Que o ponto provavelmente foi colocado no grupo errado."),
        ("No índice de Davies-Bouldin, um valor maior é melhor ou pior?", "Pior: valores menores indicam grupos mais compactos e bem separados."),
    ],
    serie=("Episódio 4: Não Supervisionado", "30/12/2026"),
)

AULAS[11] = dict(
    objetivos=[
        "Descrever um neurônio artificial e as camadas de uma rede.",
        "Entender o papel da função de ativação.",
        "Seguir o ciclo de treino: propagação, perda, retropropagação e atualização.",
    ],
    corpo="""
<h2>O que é deep learning</h2>
<p>Deep learning é o aprendizado de máquina com <strong>redes neurais artificiais</strong> de várias camadas. A profundidade permite aprender, de forma automática, uma hierarquia de características: das mais simples às mais abstratas.</p>

<h2>Neurônios e camadas</h2>
<p>O <strong>neurônio</strong> artificial recebe entradas, multiplica cada uma por um <strong>peso</strong>, soma tudo, acrescenta um <strong>viés</strong> (bias) e passa o resultado por uma <strong>função de ativação</strong> não linear, como ReLU, sigmoide ou tangente hiperbólica. Sem essa não linearidade, uma rede de muitas camadas equivaleria a uma única conta linear.</p>
<ul>
  <li><strong>Camada de entrada:</strong> recebe os dados brutos, como os pixels de uma imagem.</li>
  <li><strong>Camadas ocultas:</strong> fazem a maior parte do cálculo. Ter várias delas é o que torna a rede "profunda".</li>
  <li><strong>Camada de saída:</strong> dá o resultado, como a probabilidade de a imagem conter um gato.</li>
</ul>

<h2>Como a rede aprende</h2>
<ol>
  <li><strong>Propagação direta:</strong> os dados atravessam a rede, camada por camada, e geram uma previsão.</li>
  <li><strong>Cálculo da perda:</strong> uma <strong>função de perda</strong> mede a distância entre a previsão e o rótulo.</li>
  <li><strong>Retropropagação:</strong> calcula-se quanto cada peso e cada viés contribuíram para a perda (o gradiente), levando o erro da saída para a entrada.</li>
  <li><strong>Atualização:</strong> pela <strong>descida do gradiente</strong>, os pesos são ajustados um pouco no sentido que reduz a perda.</li>
</ol>
<p>O ciclo se repete por muitas passagens pelos dados (épocas) até o modelo convergir. A validação segue as aulas 7 e 8: as mesmas métricas, medidas em dados que a rede não viu.</p>
""",
    saude="""<p>Uma rede neural tem milhões de pesos e aprende qualquer padrão que ajude a reduzir a perda, inclusive atalhos indesejados, como a marca do equipamento numa imagem ou o hospital de origem do exame. Por isso, em saúde, é preciso testar a rede em dados de outros lugares e conferir em que ela está se apoiando, assunto da aula 18.</p>""",
    frase="A rede aprende ajustando pesos para reduzir a perda, um pequeno passo de gradiente de cada vez.",
    quiz=[
        ("Para que serve a função de ativação?", "Para introduzir não linearidade, permitindo à rede aprender padrões complexos."),
        ("O que mede a função de perda?", "A diferença entre a previsão da rede e o valor real."),
        ("O que a retropropagação calcula?", "O gradiente da perda em relação a cada peso e viés, propagando o erro da saída para a entrada."),
    ],
    serie=None,
)

AULAS[12] = dict(
    objetivos=[
        "Explicar as três ideias que tornam as CNNs boas com imagens.",
        "Reconhecer as camadas de uma CNN típica.",
        "Saber como uma CNN de classificação é validada.",
    ],
    corpo="""
<h2>Redes feitas para grades</h2>
<p>As redes neurais convolucionais (CNNs) processam dados em forma de grade, como imagens, e são a base da visão computacional moderna. Três ideias explicam a vantagem sobre redes totalmente conectadas:</p>
<ol>
  <li><strong>Conectividade local:</strong> cada neurônio olha só uma pequena região da camada anterior, seu campo receptivo, porque pixels vizinhos são relacionados e bordas e texturas são locais.</li>
  <li><strong>Pesos compartilhados:</strong> o mesmo filtro percorre a imagem toda. Isso reduz muito o número de parâmetros e faz a rede reconhecer um objeto em qualquer posição (invariância à translação).</li>
  <li><strong>Hierarquia de características:</strong> as primeiras camadas detectam bordas e cores; as do meio, formas e texturas; as mais profundas, objetos inteiros.</li>
</ol>

<h2>As camadas de uma CNN</h2>
<ul>
  <li><strong>Entrada:</strong> a imagem como matriz de altura, largura e canais de cor.</li>
  <li><strong>Convolução:</strong> filtros pequenos deslizam sobre a imagem e geram mapas de características, que destacam onde aparece cada padrão, como uma borda vertical.</li>
  <li><strong>Ativação (ReLU):</strong> aplicada depois de cada convolução, para dar não linearidade.</li>
  <li><strong>Pooling:</strong> reduz a altura e a largura dos mapas, economizando cálculo e ajudando contra o superajuste. O max pooling, que guarda o maior valor de cada janela, é o mais comum.</li>
  <li><strong>Camadas totalmente conectadas:</strong> no fim, os mapas viram um vetor e essas camadas fazem a classificação.</li>
</ul>

<h2>Como validar</h2>
<p>Para classificar imagens, a validação usa as mesmas ferramentas das aulas 7 e 8: matriz de confusão, acurácia, precisão, revocação, F1, AUC e validação cruzada. Tarefas como segmentar e detectar objetos têm métricas próprias, vistas na aula 15.</p>
""",
    saude="""<p>CNNs estão por trás de muitas ferramentas de imagem médica, de radiografias de tórax a fotos de lesões de pele. Como a rede aprende tudo o que estiver na imagem, um conjunto de teste de outra instituição, com outros aparelhos e outra população, é a forma de saber se ela aprendeu a doença ou o contexto.</p>""",
    frase="A CNN aprende sozinha, camada a camada, das bordas aos objetos, usando o mesmo filtro em toda a imagem.",
    quiz=[
        ("O que significa peso compartilhado numa CNN?", "Que o mesmo filtro, com os mesmos pesos, é aplicado em todas as posições da imagem."),
        ("Para que serve a camada de pooling?", "Para reduzir o tamanho dos mapas de características, economizando cálculo e ajudando contra o superajuste."),
        ("Que métricas validam uma CNN que classifica imagens?", "As mesmas da classificação: matriz de confusão, precisão, revocação, F1, AUC, com validação cruzada."),
    ],
    serie=("Episódio 6: CNNs", "01/01/2027"),
)

AULAS[13] = dict(
    objetivos=[
        "Entender como uma RNN guarda memória de uma sequência.",
        "Explicar o problema do gradiente que some ou explode e como a LSTM o contorna.",
        "Descrever a auto-atenção e por que o Transformer substituiu as RNNs.",
    ],
    corpo="""
<h2>Quando a ordem importa</h2>
<p>Texto, fala e séries temporais são <strong>sequências</strong>: a ordem dos elementos muda o sentido. As redes neurais recorrentes (RNNs) foram feitas para isso.</p>

<h2>RNN: uma rede com memória</h2>
<p>A RNN tem um laço: a saída de um passo volta como entrada do passo seguinte. Com isso, ela mantém um <strong>estado oculto</strong>, uma espécie de memória do que já leu. Em cada passo <em>t</em>, o novo estado depende da entrada atual e do estado anterior:</p>
<p class="formula">h<sub>t</sub> = g(U·h<sub>t−1</sub> + W·x<sub>t</sub>)</p>
<p>As matrizes de pesos <em>U</em> e <em>W</em> são as mesmas em todos os passos. O treino usa a retropropagação através do tempo (BPTT), que "desdobra" a rede ao longo da sequência.</p>

<h3>O gradiente que some ou explode</h3>
<p>Na BPTT, os gradientes são multiplicados muitas vezes ao longo da sequência. Se forem menores que 1, encolhem até sumir, e a rede não aprende relações distantes. Se forem maiores que 1, explodem e o treino fica instável.</p>

<h2>LSTM: portões que decidem o que lembrar</h2>
<p>A LSTM, de Hochreiter e Schmidhuber (descrita em 1995 e publicada em 1997), resolve o problema com uma célula de três portões:</p>
<ul>
  <li><strong>Esquecimento:</strong> decide o que descartar da memória.</li>
  <li><strong>Entrada:</strong> decide o que guardar da entrada atual.</li>
  <li><strong>Saída:</strong> decide o que da memória vira saída e próximo estado.</li>
</ul>
<p>Assim, ela retém o que é relevante por longos trechos e captura dependências de longo prazo.</p>

<h2>Transformer: atenção a tudo de uma vez</h2>
<p>O Transformer, apresentado em 2017 no artigo "Attention Is All You Need", processa a sequência inteira de uma vez, em vez de passo a passo. Isso permite treinar em paralelo modelos e conjuntos de dados muito maiores. O mecanismo central é a <strong>auto-atenção</strong>:</p>
<ol>
  <li>De cada token saem três vetores: <strong>consulta</strong> (Q), <strong>chave</strong> (K) e <strong>valor</strong> (V).</li>
  <li>A consulta de um token é comparada, por produto escalar, com a chave de todos os outros.</li>
  <li>As pontuações são escaladas e passam por uma softmax, virando pesos que somam 1.</li>
  <li>A saída do token é a soma dos valores de todos os tokens, ponderada por esses pesos.</li>
</ol>
<p>A arquitetura original tem um <strong>codificador</strong> e um <strong>decodificador</strong>. A <strong>atenção multi-cabeça</strong> aprende vários tipos de relação ao mesmo tempo, e os <strong>embeddings posicionais</strong> informam a ordem das palavras, que a atenção sozinha não enxerga.</p>

<h2>Como validar</h2>
<p>Depende da tarefa. Para classificar sequências, como sentimento de um texto, usam-se as métricas da aula 7. Para tradução, a pontuação BLEU; para resumos, a família ROUGE. As duas aparecem na aula 14.</p>
""",
    saude="""<p>Sequências estão por toda a saúde: sinais vitais ao longo da internação, o traçado do ECG, a sequência de consultas e exames de um paciente e o próprio texto dos prontuários. LSTMs foram muito usadas em séries de sinais, e os Transformers hoje dominam o trabalho com texto clínico.</p>""",
    frase="RNNs leem em ordem e esquecem o que ficou longe; o Transformer olha para a sequência toda e decide, pela atenção, o que importa.",
    quiz=[
        ("O que é o estado oculto de uma RNN?", "Uma memória que resume as entradas anteriores e passa de um passo para o seguinte."),
        ("Que problema a LSTM foi criada para resolver?", "O do gradiente que some, que impedia as RNNs de aprender dependências de longo prazo."),
        ("Por que o Transformer treina mais rápido que uma RNN?", "Porque processa a sequência inteira em paralelo com a auto-atenção, em vez de um passo de cada vez."),
    ],
    serie=("Episódio 7: RNNs e Transformers", "02/01/2027"),
)

AULAS[14] = dict(
    objetivos=[
        "Listar as tarefas e o pré-processamento típicos de PLN.",
        "Comparar contagem de palavras, embeddings e o BERT.",
        "Entender como a pontuação BLEU avalia tradução e onde ela falha.",
    ],
    corpo="""
<h2>Tarefas e pré-processamento</h2>
<p>O processamento de linguagem natural (PLN) faz o computador entender e gerar linguagem humana. Entre as tarefas de compreensão estão classificar textos, analisar sentimento, reconhecer entidades nomeadas (pessoas, lugares, remédios) e extrair informações. Antes, o texto costuma passar por:</p>
<ul>
  <li><strong>Tokenização:</strong> dividir o texto em unidades, como palavras.</li>
  <li><strong>Remoção de stop words:</strong> tirar palavras muito comuns, como "o", "e", "um".</li>
  <li><strong>Lematização ou stemming:</strong> reduzir a palavra à forma base, como "correndo" para "correr".</li>
</ul>

<h2>De contagens a embeddings</h2>
<ul>
  <li><strong>Bag-of-words e TF-IDF:</strong> representam cada documento por contagens de palavras; o TF-IDF dá mais peso às palavras frequentes no documento e raras no conjunto. Geram vetores enormes e esparsos e perdem a ordem e o sentido.</li>
  <li><strong>Embeddings de palavras:</strong> vetores densos e menores em que palavras de sentido parecido ficam próximas, como "rei" e "rainha". O <strong>Word2Vec</strong> aprende com uma rede rasa, prevendo a palavra pelo contexto (CBOW) ou o contexto pela palavra (skip-gram). O <strong>GloVe</strong> aprende fatorando uma matriz de coocorrência de palavras.</li>
</ul>

<h2>BERT e o aprendizado por transferência</h2>
<p>O BERT usa o codificador do Transformer e popularizou uma ideia: pré-treinar um modelo grande uma vez, num corpus enorme, e depois <strong>ajustá-lo</strong> (fine-tuning) para cada tarefa com poucos dados rotulados. Ele lê a frase inteira de uma vez, nos dois sentidos, e por isso entende cada palavra pelo contexto completo.</p>
<p>O pré-treino tem duas tarefas. No <strong>modelo de linguagem mascarado</strong>, 15% dos tokens são escolhidos e, em geral, trocados por um marcador [MASK]; o modelo tem de adivinhar o original. Na <strong>previsão da próxima frase</strong>, ele recebe duas frases e diz se a segunda vem mesmo depois da primeira. Para classificar textos, acrescenta-se uma camada simples no topo e o conjunto todo é ajustado.</p>

<h2>Como validar</h2>
<p>Classificação de texto usa as métricas da aula 7. Para tradução automática, o padrão é a pontuação <strong>BLEU</strong>: ela mede quantos trechos de 1 a 4 palavras (n-gramas) da tradução da máquina aparecem em traduções de referência feitas por pessoas. A precisão é "modificada" para não premiar repetições, e uma <strong>penalidade de brevidade</strong> pune traduções curtas demais. O valor vai de 0 a 1.</p>
<p>O BLEU é barato e acompanha razoavelmente o julgamento humano, mas não olha sentido nem gramática, só sobreposição de palavras, e muda conforme a tokenização.</p>
""",
    saude="""<p>Boa parte da informação clínica está em texto livre: evoluções, laudos e sumários de alta. Reconhecer entidades como medicamentos, doses e diagnósticos é uma tarefa típica de PLN em saúde. E o limite do BLEU tem consequência prática: uma tradução de orientação ao paciente pode ter nota alta e trocar uma palavra que muda a dose. Texto para paciente precisa de revisão humana.</p>""",
    frase="Embeddings dão sentido às palavras, o BERT dá contexto, e o BLEU mede palavras em comum, não significado.",
    quiz=[
        ("Qual a principal limitação do TF-IDF?", "Gera vetores grandes e esparsos e perde a ordem e o sentido das palavras."),
        ("O que é fine-tuning no BERT?", "Ajustar o modelo já pré-treinado a uma tarefa específica com um conjunto rotulado pequeno."),
        ("O que o BLEU não avalia?", "O significado e a gramática; ele mede só a sobreposição de n-gramas com as traduções de referência."),
    ],
    serie=None,
)

AULAS[15] = dict(
    objetivos=[
        "Diferenciar classificação, detecção e segmentação de imagens.",
        "Explicar a arquitetura em U e as conexões de salto da U-Net.",
        "Calcular IoU e Dice e entender o cálculo do mAP.",
    ],
    corpo="""
<h2>Três tarefas de visão</h2>
<ul>
  <li><strong>Classificação:</strong> um rótulo para a imagem inteira.</li>
  <li><strong>Detecção de objetos:</strong> caixas em volta de cada objeto, com a classe de cada um.</li>
  <li><strong>Segmentação:</strong> um rótulo para <strong>cada pixel</strong>, desenhando o contorno exato.</li>
</ul>

<h2>U-Net</h2>
<p>A U-Net é uma CNN criada para segmentar imagens biomédicas, que depois se espalhou para outras áreas. O nome vem do formato:</p>
<ol>
  <li><strong>Caminho de contração (codificador):</strong> convoluções e max pooling que captam o contexto e reduzem a resolução.</li>
  <li><strong>Caminho de expansão (decodificador):</strong> aumenta de novo a resolução para localizar com precisão. A peça-chave são as <strong>conexões de salto</strong>, que trazem os mapas de alta resolução da contração para a expansão na mesma escala, recuperando detalhes finos, sobretudo nas bordas.</li>
</ol>
<p>Para treinar, cada imagem vem com uma <strong>máscara</strong>, uma imagem em que cada pixel diz a que classe pertence. O modelo aprende a prever a máscara de imagens novas.</p>

<h2>Medindo a sobreposição</h2>
<ul>
  <li><strong>IoU (índice de Jaccard):</strong> área de interseção dividida pela área de união da máscara prevista com a verdadeira. Em termos de pixels, VP / (VP + FP + FN). Vai de 0 a 1.</li>
  <li><strong>Coeficiente de Dice:</strong> duas vezes a interseção dividida pela soma das duas áreas, ou 2VP / (2VP + FP + FN). É a métrica mais usada em imagem médica.</li>
</ul>
<p>Exemplo: se a máscara prevista e a verdadeira têm 100 pixels cada e 80 em comum, a união é 120. O IoU é 80/120 ≈ 0,67 e o Dice é 160/200 = 0,80. As duas andam juntas (IoU = Dice / (2 − Dice)), e o Dice tende a dar números um pouco mais generosos.</p>

<h2>mAP para detecção</h2>
<ol>
  <li>Cada caixa prevista vira verdadeiro positivo se tiver IoU acima de um limiar, como 0,5, com uma caixa verdadeira da mesma classe ainda não encontrada; senão, é falso positivo. Caixa verdadeira não encontrada é falso negativo.</li>
  <li>Ordenam-se as previsões pela confiança e calcula-se a curva de precisão e revocação de cada classe.</li>
  <li>A <strong>AP</strong> de uma classe é a área sob essa curva.</li>
  <li>O <strong>mAP</strong> é a média das APs de todas as classes. Fala-se em mAP@0,5, ou no mais exigente mAP@[0,5:0,95], a média em dez limiares de IoU.</li>
</ol>
""",
    saude="""<p>Segmentar tumores, órgãos ou lesões em tomografia e ressonância é uma aplicação clássica da U-Net, e o Dice é a métrica mais citada nesses artigos. Vale lembrar que um Dice alto na média pode esconder erros justamente nas bordas ou em lesões pequenas, onde a decisão clínica costuma depender do detalhe.</p>""",
    frase="A U-Net desenha o contorno pixel a pixel, e IoU e Dice dizem quanto esse contorno coincide com o real.",
    quiz=[
        ("O que as conexões de salto fazem na U-Net?", "Levam os mapas de alta resolução do codificador para o decodificador, recuperando detalhes espaciais finos."),
        ("Duas máscaras de 100 pixels têm 80 em comum. Quanto vale o Dice?", "0,80, isto é, 2 × 80 / (100 + 100)."),
        ("Como se obtém o mAP?", "Calculando a AP (área sob a curva de precisão e revocação) de cada classe e tirando a média entre as classes."),
    ],
    serie=None,
)

AULAS[16] = dict(
    objetivos=[
        "Explicar o jogo entre gerador e discriminador numa GAN.",
        "Descrever os dois processos de um modelo de difusão.",
        "Saber o que IS e FID medem, e o que não medem.",
    ],
    corpo="""
<h2>De classificar a criar</h2>
<p>A IA generativa cria conteúdo novo, como texto, imagens, música e código, parecido com os dados de treino. É uma mudança em relação aos modelos discriminativos, que classificam ou preveem.</p>

<h2>GANs: um falsificador contra um perito</h2>
<p>As redes adversariais generativas (GANs), propostas por Ian Goodfellow em 2014, colocam duas redes para competir:</p>
<ul>
  <li><strong>Gerador:</strong> transforma ruído aleatório em dados sintéticos e tenta enganar o discriminador.</li>
  <li><strong>Discriminador:</strong> um classificador que tenta distinguir dados reais de falsos.</li>
</ul>
<p>O erro do discriminador ensina o gerador a produzir amostras cada vez mais plausíveis. O equilíbrio chega quando o discriminador acerta só cerca de metade das vezes, como num chute.</p>

<h2>Modelos de difusão</h2>
<p>São hoje o estado da arte em imagens de alta qualidade e estão por trás de sistemas como DALL-E 2, Midjourney e Stable Diffusion.</p>
<ol>
  <li><strong>Processo direto:</strong> adiciona-se ruído a uma imagem real, aos poucos, até ela virar ruído puro.</li>
  <li><strong>Processo reverso:</strong> uma rede, muitas vezes uma U-Net, aprende a prever e remover o ruído passo a passo. Para gerar, parte-se de ruído puro e "limpa-se" até surgir uma imagem coerente.</li>
</ol>

<h2>Grandes modelos de linguagem</h2>
<p>Os LLMs são modelos generativos baseados no Transformer e pré-treinados em enormes volumes de texto. Eles movem os assistentes de conversa e escrevem de e-mails a código.</p>

<h2>Como validar</h2>
<p>Medir a qualidade do que é gerado é difícil, porque "bom" tem algo de subjetivo. Para imagens, duas métricas viraram padrão, ambas usando uma rede de classificação pré-treinada, em geral a InceptionV3:</p>
<ul>
  <li><strong>Inception Score (IS):</strong> mede qualidade (cada imagem é claramente algum objeto) e diversidade (o conjunto cobre muitas classes). Quanto maior, melhor.</li>
  <li><strong>FID (distância de Fréchet):</strong> compara a distribuição estatística das características de imagens reais e geradas. Quanto <strong>menor</strong>, mais parecidas. É considerada mais robusta que o IS, porque compara diretamente com dados reais.</li>
</ul>
""",
    saude="""<p>Na saúde, a IA generativa aparece em dados sintéticos para pesquisa e em rascunhos de texto, como sumários de alta. As métricas desta aula medem realismo, não correção: uma imagem sintética de exame pode ter FID ótimo e mostrar uma anatomia impossível, e um texto fluente pode conter um erro de dose. A validação clínica continua sendo de especialistas, com critérios definidos antes.</p>""",
    frase="Modelos generativos aprendem a imitar os dados, e as métricas de realismo não dizem se o conteúdo está certo.",
    quiz=[
        ("Quais são as duas redes de uma GAN?", "O gerador, que cria dados sintéticos, e o discriminador, que tenta distinguir reais de falsos."),
        ("Como um modelo de difusão gera uma imagem?", "Começa de ruído puro e remove o ruído passo a passo com a rede treinada no processo reverso."),
        ("No FID, um valor menor é melhor ou pior?", "Melhor: indica imagens geradas estatisticamente mais parecidas com as reais."),
    ],
    serie=("Episódio 8: IA Generativa", "03/01/2027"),
)

AULAS[17] = dict(
    objetivos=[
        "Explicar como modelos são treinados sem centralizar os dados.",
        "Diferenciar aprendizagem federada horizontal e vertical.",
        "Conhecer os desafios e a estratégia de validação em ambiente federado.",
    ],
    corpo="""
<h2>Levar o modelo até os dados</h2>
<p>A aprendizagem federada permite que vários participantes, como celulares ou hospitais, treinem juntos um modelo sem que os dados brutos saiam de onde estão. É útil quando os dados são sensíveis ou grandes demais para juntar num só lugar.</p>

<h2>Como funciona</h2>
<ol>
  <li><strong>Distribuição:</strong> um servidor central cria um modelo global e o envia a um grupo de participantes.</li>
  <li><strong>Treino local:</strong> cada participante treina o modelo com os próprios dados por algumas épocas.</li>
  <li><strong>Comunicação:</strong> cada um devolve só as atualizações do modelo, como pesos ou gradientes, e não os dados.</li>
  <li><strong>Agregação:</strong> o servidor combina as atualizações. O método mais comum, a média federada (FedAvg), tira a média dos pesos.</li>
  <li><strong>Repetição:</strong> o novo modelo global segue para a próxima rodada.</li>
</ol>
<ul>
  <li><strong>Federada horizontal:</strong> os participantes têm as mesmas variáveis, mas pessoas diferentes, como usuários de um mesmo aplicativo.</li>
  <li><strong>Federada vertical:</strong> os participantes têm as mesmas pessoas, mas variáveis diferentes, como um banco e uma seguradora com os mesmos clientes.</li>
</ul>

<h2>Desafios</h2>
<ul>
  <li><strong>Comunicação:</strong> mandar atualizações de modelos grandes pode virar gargalo.</li>
  <li><strong>Dados heterogêneos:</strong> os dados de cada participante não seguem a mesma distribuição (não IID). O modelo global pode ir mal para alguns e demorar a convergir.</li>
  <li><strong>Privacidade:</strong> as atualizações ainda podem vazar informação dos dados. Técnicas como a privacidade diferencial costumam ser necessárias.</li>
</ul>

<h2>Como validar</h2>
<p>A validação deve ser tão distribuída quanto o treino. Testar o modelo final num único conjunto central pode esconder o desempenho ruim em alguns participantes. O mais robusto é avaliar também em cada participante, ou numa amostra representativa deles, com os dados de validação locais de cada um.</p>
""",
    saude="""<p>Hospitais são o exemplo clássico: cada um tem pacientes, aparelhos e protocolos diferentes, exatamente o caso de dados não IID. Um modelo federado precisa ser avaliado hospital por hospital, para ninguém ficar com um modelo que vai bem na média e mal na sua própria população. E manter os dados no lugar ajuda, mas não substitui as outras salvaguardas de privacidade e proteção de dados.</p>""",
    frase="Na aprendizagem federada, o modelo viaja e os dados ficam, e a validação precisa olhar cada participante.",
    quiz=[
        ("O que os participantes enviam ao servidor na aprendizagem federada?", "Apenas as atualizações do modelo, como pesos ou gradientes, e não os dados brutos."),
        ("O que significa dizer que os dados são não IID?", "Que cada participante tem dados com distribuição diferente, o que pode prejudicar o modelo global."),
        ("Por que validar só num conjunto central é arriscado?", "Porque pode esconder desempenho ruim em participantes cujos dados são diferentes da média."),
    ],
    serie=None,
)

AULAS[18] = dict(
    objetivos=[
        "Entender o problema da caixa-preta e por que ele importa.",
        "Explicar como funcionam o LIME e o SHAP.",
        "Avaliar uma explicação por fidelidade, estabilidade e esparsidade.",
    ],
    corpo="""
<h2>O problema da caixa-preta</h2>
<p>Quanto mais complexos os modelos, mais difícil entender por que tomaram uma decisão, até para especialistas. A IA explicável (XAI) desenvolve métodos para tornar essas decisões compreensíveis. Isso é crítico para confiança, depuração, justiça e conformidade com regras em áreas de alto risco, como saúde e finanças.</p>

<h2>LIME: um modelo simples ao redor de um caso</h2>
<p>O LIME é <strong>agnóstico de modelo</strong>: funciona com qualquer caixa-preta. Ele explica <strong>uma previsão de cada vez</strong>:</p>
<ol>
  <li>Toma o caso a explicar.</li>
  <li>Cria variações dele, alterando um pouco suas características.</li>
  <li>Pede à caixa-preta a previsão de cada variação.</li>
  <li>Treina um modelo simples, como uma regressão linear, nessas variações, dando mais peso às mais parecidas com o caso original.</li>
  <li>Lê a explicação no modelo simples: os maiores coeficientes indicam as características que mais pesaram.</li>
</ol>

<h2>SHAP: a contribuição justa de cada variável</h2>
<p>O SHAP também é agnóstico de modelo, mas parte de uma base teórica mais sólida: os <strong>valores de Shapley</strong>, da teoria dos jogos cooperativos. O valor de uma característica é sua contribuição média para a previsão, considerando todas as combinações possíveis com as outras características. Além de explicar casos individuais, os valores podem ser somados para mostrar a importância geral de cada variável no modelo.</p>

<h2>Como validar uma explicação</h2>
<ul>
  <li><strong>Fidelidade:</strong> a explicação reflete de fato o comportamento do modelo?</li>
  <li><strong>Estabilidade:</strong> casos quase iguais recebem explicações parecidas?</li>
  <li><strong>Esparsidade:</strong> a explicação destaca o essencial, sem afogar o leitor em detalhes?</li>
</ul>
<div class="tabela-wrap">
<table>
  <thead><tr><th></th><th>LIME</th><th>SHAP</th></tr></thead>
  <tbody>
    <tr><td>Custo</td><td>Mais rápido</td><td>Mais caro de calcular</td></tr>
    <tr><td>Alcance</td><td>Explicações locais</td><td>Locais e globais</td></tr>
    <tr><td>Ponto fraco</td><td>Fidelidade cai em modelos muito não lineares</td><td>Tempo de cálculo</td></tr>
  </tbody>
</table>
</div>
""",
    saude="""<p>Uma explicação pode mostrar, por exemplo, que um modelo de risco se apoia no tipo de equipamento do exame e não no achado clínico, e isso é motivo para não usar o modelo. Ao mesmo tempo, uma explicação diz em que o modelo se apoiou, e não o que causa a doença. Ela ajuda a auditar e a conversar com a equipe, mas não substitui a validação do desempenho.</p>""",
    frase="Explicar um modelo é mostrar em que ele se apoia, e uma boa explicação é fiel, estável e enxuta.",
    quiz=[
        ("O que significa dizer que o LIME é agnóstico de modelo?", "Que ele funciona com qualquer modelo, tratando-o como caixa-preta."),
        ("De onde vêm os valores de Shapley usados pelo SHAP?", "Da teoria dos jogos cooperativos: medem a contribuição média de cada característica em todas as combinações."),
        ("O que é a fidelidade de uma explicação?", "O quanto a explicação corresponde ao comportamento real do modelo explicado."),
    ],
    serie=("Episódio 9: IA Explicável (XAI)", "04/01/2027"),
)
