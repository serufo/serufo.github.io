"""Série: Como medir se a IA realmente reduz o tempo de documentação sem aumentar erros ou carga de trabalho?

Texto dos 10 episódios (7 slides + legenda cada). Fonte única para a prévia,
os slides e a página da série. Datas propostas às 17h (America/Sao_Paulo).
Base: texto do Serufo (02/01/2027), com as fontes conferidas; texto próprio com crédito.
"""

SERIE = "Como medir se a IA realmente reduz o tempo de documentação sem aumentar erros ou carga de trabalho?"
SERIE_CURTA = "Medir a IA na documentação"
SLUG = "medir-ia-na-documentacao"
HORARIO = "17h"
ESTREIA = "07/02/2027"
FIM = "16/02/2027"
CONVITE = "Receba o resumo semanal das séries por e-mail: link na bio."
HASHTAGS = "#IAnaSaude #SaudeDigital #InformaticaEmSaude #IAResponsavel #SegurancaDoPaciente"

REF = {
    "stults": "Stults CD, Deng S, Martinez MC, et al. Evaluation of an ambient artificial intelligence documentation platform for clinicians. JAMA Netw Open. 2025;8(5):e258614. doi:10.1001/jamanetworkopen.2025.8614",
    "waken": "Waken RJ, Lou SS, Hofford M, et al. Longitudinal effects of ambient artificial intelligence scribe use on documentation burden and financial productivity in primary care: a quasi-experimental study. J Am Med Inform Assoc. 2026;33(12):2207-2214. doi:10.1093/jamia/ocag151",
    "etagiuri": "Etagiuri A, et al. Evaluating the impact of artificial intelligence scribes on clinical workflow and documentation quality: a randomized controlled trial. J Arthroplasty. 2026. doi:10.1016/j.arth.2026.03.069",
    "gong": "Gong EJ, Bang CS, Lee JJ. Cognitive workload and mental burden in health care professionals interacting with AI: systematic review and meta-analysis. J Med Internet Res. 2026. doi:10.2196/93618",
}

CURTA = {
    "stults": "Stults et al., JAMA Network Open, 2025",
    "waken": "Waken et al., JAMIA, 2026",
    "etagiuri": "Etagiuri et al., Journal of Arthroplasty, 2026 (ensaio randomizado)",
    "gong": "Gong, Bang e Lee, J Med Internet Res, 2026 (revisão sistemática e meta-análise)",
}

EPISODIOS = [
    {
        "n": 1, "data": "07/02/2027", "titulo": "A IA economizou tempo? Depende do que você mede",
        "slides": [
            ("A IA economizou tempo? Depende do que você mede",
             "Dez episódios para avaliar a IA na documentação clínica sem se enganar com o número mais fácil."),
            ("A pergunta de sempre",
             "\"A nota ficou pronta mais rápido?\" É uma boa pergunta, mas sozinha ela engana."),
            ("Pergunta 1: tempo líquido",
             "Quanto tempo sobra depois de somar a revisão e a correção do texto que a IA gerou?"),
            ("Pergunta 2: qualidade e segurança",
             "A nota assinada ficou correta e completa, sem fatos inventados e sem omissões?"),
            ("Pergunta 3: carga de trabalho",
             "O profissional termina o dia menos cansado, ou só trocou escrever por conferir?"),
            ("Os resultados variam",
             "Há estudos com economia pequena e outros com economia que só aparece meses depois. Por isso a medida importa."),
            ("Como a sua equipe mede hoje?",
             "Só pelo relógio, ou também pela qualidade da nota e pelo cansaço? Conta nos comentários."),
        ],
        "legenda": ("Para saber se a IA realmente ajuda na documentação clínica, não basta ver se a nota ficou pronta "
                    "mais rápido. A avaliação precisa medir três coisas juntas: o tempo líquido economizado, já "
                    "contando revisão e correção; a qualidade e a segurança da nota assinada; e a carga total de "
                    "trabalho do profissional. E precisa comparar a IA com o fluxo habitual, num estudo planejado "
                    "antes de começar. É o que vamos ver nesta série."),
        "fontes": [],
    },
    {
        "n": 2, "data": "08/02/2027", "titulo": "Comparar do jeito certo: o desenho do estudo",
        "slides": [
            ("Comparar do jeito certo",
             "Antes de medir, decida com o que a IA será comparada. Sem isso, qualquer número parece bom."),
            ("A mesma base de comparação",
             "Mesmo profissional, mesma especialidade e mesmo tipo de consulta, antes e depois da implantação."),
            ("O melhor desenho: randomizar",
             "Sortear profissionais ou equipes para usar ou não a IA. É o que mais protege contra conclusões falsas."),
            ("Stepped-wedge: todos entram, em ondas",
             "As equipes começam a usar a IA em datas sorteadas. Todo mundo recebe, e ainda assim há comparação."),
            ("Quando não dá para sortear",
             "Série temporal interrompida, com muitas medidas antes e depois, ou coorte pareada com um grupo parecido."),
            ("Anote o contexto",
             "Versão do modelo, quanto cada pessoa usou a IA, duração da consulta e complexidade dos pacientes."),
            ("Qual desenho cabe no seu serviço?",
             "Sorteio, implantação em ondas ou antes e depois bem feito? Conta nos comentários."),
        ],
        "legenda": ("Um estudo sobre IA na documentação começa pela comparação: mesmo profissional, especialidade e "
                    "tipo de consulta, antes e depois. O ideal é randomizar por profissional ou equipe, ou usar o "
                    "desenho stepped-wedge, em que as equipes entram em ondas sorteadas. Quando isso não for "
                    "possível, uma série temporal interrompida ou uma coorte pareada ajudam. E vale registrar a "
                    "versão do modelo, a intensidade de uso, a duração da consulta e a complexidade dos pacientes."),
        "fontes": [],
    },
    {
        "n": 3, "data": "09/02/2027", "titulo": "Tempo líquido, não tempo no prontuário",
        "slides": [
            ("Tempo líquido, não tempo no prontuário",
             "O número que importa inclui o tempo de conferir e de corrigir o que a IA escreveu."),
            ("A conta",
             "Tempo líquido = tempo com IA (documentar, revisar e corrigir) menos tempo no fluxo habitual."),
            ("Como ler o resultado",
             "Negativo é economia. Zero é empate. Positivo quer dizer que a IA deu mais trabalho do que tirou."),
            ("O tempo escondido",
             "Ler o rascunho, achar o erro, reescrever o trecho. Quem mede só a digitação perde essa parte."),
            ("Por nota e por consulta",
             "Medir por nota mostra a tarefa. Medir por consulta mostra o efeito no atendimento inteiro."),
            ("Defina antes o que é relevante",
             "Quantos minutos por consulta justificam a mudança? Decida antes de ver os dados."),
            ("Você já fez essa conta?",
             "Quanto tempo você gasta conferindo o texto da IA? Conta nos comentários."),
        ],
        "legenda": ("O desfecho principal não é o tempo no prontuário, e sim o tempo líquido: o tempo para "
                    "documentar, revisar e corrigir com IA, menos o tempo no fluxo habitual. Resultado negativo "
                    "indica economia; positivo, que a IA acrescentou trabalho. Medir por nota mostra a tarefa e "
                    "medir por consulta mostra o efeito no atendimento. E o tamanho da economia que vale a pena deve "
                    "ser definido antes de olhar os dados."),
        "fontes": [],
    },
    {
        "n": 4, "data": "10/02/2027", "titulo": "Seis medidas objetivas de tempo",
        "slides": [
            ("Seis medidas objetivas de tempo",
             "O prontuário eletrônico registra quase tudo. Estas são as medidas que contam."),
            ("1 e 2: nota e prontuário",
             "Minutos por nota e por consulta, e o tempo total no prontuário eletrônico."),
            ("3: edição e correção",
             "Quanto tempo se gasta editando a nota gerada. É o custo da conferência."),
            ("4: fora do horário",
             "O trabalho que vai para a noite e o fim de semana. Costuma ser o que mais cansa."),
            ("5: fechamento da nota",
             "Quantas notas ficam prontas em 24 ou 48 horas. Nota atrasada também é risco."),
            ("6: consulta e volume",
             "A duração da consulta e o número de atendimentos. A economia pode virar mais pacientes, e isso precisa aparecer."),
            ("Qual dessas você já acompanha?",
             "E qual falta no seu serviço? Conta nos comentários."),
        ],
        "legenda": ("Seis medidas objetivas ajudam a enxergar o tempo de verdade: minutos por nota e por consulta, "
                    "tempo total no prontuário eletrônico, tempo de edição e correção da nota gerada, tempo fora do "
                    "horário de trabalho, fechamento da nota em 24 ou 48 horas, e duração e volume de consultas. "
                    "Juntas, elas mostram se a IA tirou trabalho ou só o mudou de lugar."),
        "fontes": [],
    },
    {
        "n": 5, "data": "11/02/2027", "titulo": "O que os estudos mostram sobre o tempo",
        "slides": [
            ("O que os estudos mostram sobre o tempo",
             "Dois estudos com escriba de IA no ambulatório, e o que cada um ensina sobre medir."),
            ("Estudo 1: menos de um minuto",
             "Num piloto com 100 clínicos, o tempo nas notas caiu 0,91 minuto por consulta."),
            ("Mas o trabalho fora do horário não caiu",
             "E a nota ficou mais longa. O estudo comparou antes e depois, sem grupo controle, por 3 meses."),
            ("Estudo 2: o ganho cresce com o tempo",
             "Em 220 clínicos de atenção primária, o tempo de escrita caiu 7% no início e 16% depois de 150 dias."),
            ("E a noite melhorou depois",
             "O trabalho noturno só caiu mais tarde, 19% no dia 150. O tamanho da nota não mudou."),
            ("A lição para quem mede",
             "Resultados variam e levam meses para aparecer. Um piloto de poucas semanas pode enganar."),
            ("Quanto tempo dura o seu piloto?",
             "Semanas ou meses? Conta nos comentários."),
        ],
        "legenda": ("Os resultados sobre tempo variam. Num piloto antes e depois com 100 clínicos, sem grupo controle, "
                    "o tempo nas notas caiu 0,91 minuto por consulta, mas o trabalho fora do horário não diminuiu e "
                    "as notas ficaram mais longas. Numa série temporal com 220 clínicos de atenção primária, o tempo "
                    "de escrita caiu 16% depois de 150 dias e o trabalho noturno caiu 19%, sem mudança no tamanho "
                    "das notas. Medir por pouco tempo pode levar à conclusão errada."),
        "fontes": ["stults", "waken"],
    },
    {
        "n": 6, "data": "12/02/2027", "titulo": "Auditar a qualidade e a segurança da nota",
        "slides": [
            ("Auditar a qualidade e a segurança da nota",
             "Tempo economizado não vale nada se o erro chega à nota assinada."),
            ("Quem audita",
             "Avaliadores independentes, sem saber se a nota veio do grupo com IA, sempre que possível."),
            ("O que auditar",
             "Uma amostra aleatória de notas e, sobretudo, os casos complexos, onde o erro aparece mais."),
            ("Omissões e invenções",
             "Informação clínica relevante que sumiu, e fatos que a IA inventou ou registrou errado."),
            ("Os erros que mais pesam",
             "Medicamento, dose, alergia e plano. E falas atribuídas à pessoa errada."),
            ("A incerteza que some",
             "\"Provável\" que vira \"confirmado\". Registre também quantas edições foram precisas e o que passou até a assinatura."),
            ("Quem confere as notas no seu serviço?",
             "Existe auditoria ou cada um confia no próprio olho? Conta nos comentários."),
        ],
        "legenda": ("A auditoria de qualidade e segurança deve revisar uma amostra aleatória de notas e, sobretudo, "
                    "os casos complexos, com avaliadores independentes e cegados para o grupo sempre que possível. "
                    "Registre omissões clínicas relevantes, fatos inventados ou incorretos, erros de medicação, dose, "
                    "alergia ou plano, falas atribuídas à pessoa errada, mudanças indevidas na incerteza clínica, o "
                    "número de edições necessárias e os erros que chegam à nota assinada."),
        "fontes": [],
    },
    {
        "n": 7, "data": "13/02/2027", "titulo": "Eficiência sem segurança não basta",
        "slides": [
            ("Eficiência sem segurança não basta",
             "Um ensaio randomizado mostra por que a auditoria precisa andar junto com o relógio."),
            ("Mais rápido",
             "Num ensaio com 304 pacientes em ortopedia, o escriba de IA reduziu o tempo de processamento das notas."),
            ("E com mais erros",
             "Segundo o resumo do estudo, foram 19 erros médicos no grupo com IA e 9 no grupo convencional."),
            ("Satisfação não é segurança",
             "As cartas da IA foram julgadas mais completas e claras. Isso não mede o erro que passou."),
            ("Conte por 100 notas",
             "Use um instrumento padronizado e a taxa de erros graves por 100 notas, não só a opinião de quem usa."),
            ("Compare com o fluxo habitual",
             "O fluxo sem IA também erra. A pergunta é se a IA erra mais, menos ou de outro jeito."),
            ("Você trocaria tempo por erro?",
             "Onde fica o limite na sua equipe? Conta nos comentários."),
        ],
        "legenda": ("A qualidade deve ser medida com instrumento padronizado e pela taxa de erros graves por 100 "
                    "notas, não só pela satisfação. Num ensaio randomizado com 304 pacientes em ortopedia, o escriba "
                    "de IA reduziu o tempo, mas, segundo o resumo do estudo, houve 19 erros médicos no grupo com IA e "
                    "9 no grupo convencional. Eficiência sem auditoria de segurança não basta."),
        "fontes": ["etagiuri"],
    },
    {
        "n": 8, "data": "14/02/2027", "titulo": "A carga de trabalho que sobra",
        "slides": [
            ("A carga de trabalho que sobra",
             "Escrever menos e conferir mais pode cansar do mesmo jeito. Por isso a carga também se mede."),
            ("O que perguntar",
             "Esforço mental, pressão de tempo, frustração, necessidade de revisão, fadiga, interrupções e trabalho duplicado."),
            ("NASA-TLX e usabilidade",
             "Um questionário validado de carga, uma escala de usabilidade e entrevistas curtas com quem usa."),
            ("O que a meta-análise achou",
             "Em 21 estudos, a IA de documentação se associou a menos carga e menos esgotamento."),
            ("Mas com ressalvas",
             "Poucos estudos, só com voluntários que adotaram cedo, e seguimento de até cerca de 6 meses."),
            ("O que ninguém mediu ainda",
             "O peso de conferir e o viés de automação. Os autores dizem que o benefício líquido segue em aberto."),
            ("Conferir cansa você?",
             "Revisar o texto da IA pesa mais ou menos que escrever? Conta nos comentários."),
        ],
        "legenda": ("A carga de trabalho residual entra no questionário: esforço mental, demanda temporal, "
                    "frustração, necessidade de revisão, fadiga, interrupções e trabalho duplicado. O NASA-TLX pode "
                    "ser combinado com uma escala de usabilidade e entrevistas breves. Uma revisão sistemática com "
                    "meta-análise de 21 estudos associou a IA de documentação a menos carga cognitiva e esgotamento, "
                    "mas com poucos estudos, adotantes voluntários e seguimento curto. O peso da verificação e o viés "
                    "de automação não foram medidos, e o benefício líquido segue em aberto."),
        "fontes": ["gong"],
    },
    {
        "n": 9, "data": "15/02/2027", "titulo": "Critérios de sucesso e de suspensão, antes de começar",
        "slides": [
            ("Sucesso e suspensão, antes de começar",
             "Escreva as regras do jogo antes de ver o primeiro resultado."),
            ("Para avançar, tudo ao mesmo tempo",
             "Menos tempo líquido, num tamanho clinicamente relevante, e nenhuma piora em omissões ou erros graves."),
            ("E também",
             "Carga de trabalho igual ou menor, e a satisfação e a conversa com o paciente preservadas."),
            ("Em todos os grupos",
             "Desempenho aceitável nos principais subgrupos: idioma, especialidade, idade e complexidade."),
            ("O que aciona a pausa",
             "Aumento de erros graves, omissões críticas ou tempo de revisão."),
            ("Pausar, entender, voltar",
             "Parar o uso, analisar a causa e retornar ao fluxo manual até resolver."),
            ("Sua equipe já tem esse critério?",
             "O que faria vocês pararem de usar a IA? Conta nos comentários."),
        ],
        "legenda": ("A implantação só deve avançar se houver, ao mesmo tempo: redução clinicamente relevante do tempo "
                    "líquido, nenhuma piora pré-especificada em omissões ou erros graves, carga de trabalho igual ou "
                    "menor, satisfação e comunicação com o paciente preservadas, e desempenho aceitável nos "
                    "principais subgrupos. Um aumento de erros graves, omissões críticas ou tempo de revisão deve "
                    "acionar pausa, análise de causa e retorno ao fluxo manual."),
        "fontes": [],
    },
    {
        "n": 10, "data": "16/02/2027", "titulo": "O painel mínimo e o próximo passo",
        "slides": [
            ("O painel mínimo e o próximo passo",
             "Seis domínios numa tela só, e um piloto controlado para começar."),
            ("Eficiência e segurança",
             "Minutos por nota e tempo líquido por consulta. Erros graves e omissões por 100 notas."),
            ("Qualidade e carga",
             "Completude, factualidade e adequação ao caso. NASA-TLX, tempo de revisão e trabalho fora do horário."),
            ("Operação e equidade",
             "Fechamento em 24 horas, falhas técnicas e taxa de uso. Desempenho por idioma, especialidade, idade e complexidade."),
            ("A conclusão",
             "A IA só mostra benefício real quando reduz o tempo total, já com revisão e correção, sem aumentar erros ou carga."),
            ("O próximo passo",
             "Um piloto controlado, com auditoria independente, métricas do prontuário e critérios de suspensão definidos antes."),
            ("Salve este painel",
             "Qual domínio o seu serviço ainda não mede? Conta nos comentários."),
        ],
        "legenda": ("Um painel mínimo reúne seis domínios: eficiência (minutos por nota e tempo líquido por consulta), "
                    "segurança (erros graves e omissões por 100 notas), qualidade (completude, factualidade e "
                    "adequação), carga (NASA-TLX, revisão e trabalho fora do horário), operação (fechamento em 24 "
                    "horas, falhas e uso) e equidade (idioma, especialidade, idade e complexidade). A IA só mostra "
                    "benefício real quando reduz o tempo total sem aumentar erros ou carga. O próximo passo é um "
                    "piloto controlado com auditoria independente."),
        "fontes": [],
    },
]

NOTAS_PREVIA = {
    5: "No texto original, o estudo de Stults aparece sem a ressalva de que era um piloto antes e depois, sem grupo controle, e de que a nota ficou mais longa. Acrescentei.",
    7: "Etagiuri et al.: o site da Elsevier não abriu. Os números (304 pacientes, 19 contra 9 erros) vêm de um resumo do artigo, que não informa se a diferença foi testada.",
    8: "Gong et al. é sobre carga cognitiva e esgotamento, não sobre segurança da nota. O texto original dizia que a revisão mostra falta de segurança documental; a revisão não avaliou isso. Ajustei.",
}
