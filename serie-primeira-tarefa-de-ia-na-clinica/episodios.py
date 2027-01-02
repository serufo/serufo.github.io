"""Série: Como escolher uma tarefa clínica de baixo risco para iniciar a implantação de IA?

Texto dos 12 episódios (7 slides + legenda cada). Fonte única para a prévia,
os slides e a página da série. Datas propostas às 17h (America/Sao_Paulo).
Base: textos do Serufo (02/01/2027), com as fontes conferidas; texto próprio com crédito.
"""

SERIE = "Como escolher uma tarefa clínica de baixo risco para iniciar a implantação de IA?"
SERIE_CURTA = "Primeira tarefa da IA na clínica"
SLUG = "primeira-tarefa-de-ia-na-clinica"
HORARIO = "17h"
ESTREIA = "26/01/2027"
CONVITE = "Receba o resumo semanal das séries por e-mail: link na bio."
HASHTAGS = "#IAnaSaude #SaudeDigital #InformaticaEmSaude #IAResponsavel #SeguracaDoPaciente"

# Referências (chave -> citação). Só entram as que foram abertas e conferidas.
REF = {
    "pan": "Pan H, Liu J, Liu S. Enhancing physician resilience to generative AI: multilevel framework for shared authority, verification, and skill preservation. J Med Internet Res. 2026;28:e88058. doi:10.2196/88058",
    "liu": "Liu J, Liu S. From decision support to delegated clinical action: governing the autonomy gradient of AI-driven clinical decision support systems. J Med Internet Res. 2026;28:e108260. doi:10.2196/108260",
    "wu": "Wu Z, et al. Large language models for electronic health records in emergency department and ED-adjacent emergency care: systematic review. J Med Internet Res. 2026;28:e95400. doi:10.2196/95400",
    "strong": "Strong J, et al. Human-AI collaboration in healthcare: a scoping review. npj Digit Med. 2026. doi:10.1038/s41746-026-02918-6",
    "gehin": "Gehin W, et al. Operationalizing the EU AI Act in a comprehensive cancer center through an institutional governance framework. npj Digit Med. 2026. doi:10.1038/s41746-026-03073-8",
    "sages": "Guzman NM, et al. Regulating digital surgery to balance safety and innovation: a SAGES white paper. Surg Endosc. 2026;40(7):5480-5490. doi:10.1007/s00464-026-12875-6",
    "sande": "van de Sande D, Economou-Zavlanos N, van Genderen ME. Meaningful oversight of medical AI beyond human in the loop. npj Digit Med. 2026. doi:10.1038/s41746-026-02971-1",
    "future": "Lekadir K, et al. FUTURE-AI: international consensus guideline for trustworthy and deployable artificial intelligence in healthcare. BMJ. 2025;388:e081554. doi:10.1136/bmj-2024-081554",
    "prime": "Kagiyama N, et al. PRIME 2.0: proposed requirements for cardiovascular imaging-related multimodal-AI evaluation. JACC Cardiovasc Imaging. 2026;19(2):225-251. doi:10.1016/j.jcmg.2025.08.004",
    "toro": "Toro-Tobon D, Ponce Ponte O, Montori VM, Brito JP. Clinician in the loop: a flawed solution for AI oversight. BMJ. 2026. doi:10.1136/bmj-2025-089213",
}

EPISODIOS = [
    {
        "n": 1, "data": "26/01/2027", "titulo": "IA na clínica é apoio, não substituta",
        "slides": [
            ("IA na clínica é apoio, não substituta",
             "Antes de escolher a primeira tarefa, vale combinar qual é o papel da ferramenta."),
            ("Finalidade delimitada",
             "Cada uso de IA precisa de uma pergunta clara: que tarefa, para quem e com que limite."),
            ("Validação no seu contexto",
             "O desempenho no artigo não garante o desempenho no seu hospital, com os seus pacientes e o seu fluxo."),
            ("A decisão continua sua",
             "A IA sugere, resume ou organiza. Quem decide e responde pelo cuidado é o profissional."),
            ("Colaboração funciona quando encaixa",
             "Uma revisão de 140 estudos viu mais benefício quando tarefa, fluxo, treinamento e confiança estavam bem ajustados."),
            ("O que vem nesta série",
             "Como escolher a primeira tarefa de baixo risco em 12 episódios: critérios, exemplos, o que evitar e como avançar."),
            ("E na sua equipe?",
             "A IA entrou como apoio ou alguém espera que ela decida sozinha? Conta nos comentários."),
        ],
        "legenda": ("Inteligência artificial na prática clínica funciona como ferramenta de apoio: finalidade "
                    "delimitada, validação no contexto local e decisão nas mãos do profissional. Uma revisão de "
                    "escopo com 140 estudos mostrou que a colaboração entre equipe e IA rende mais quando a tarefa, "
                    "o fluxo, o treinamento e a confiança estão ajustados. Nesta série, vamos ver como escolher a "
                    "primeira tarefa de baixo risco para começar."),
        "fontes": ["strong", "liu"],
    },
    {
        "n": 2, "data": "27/01/2027", "titulo": "Onde a IA já ajuda, e o que a evidência ainda não mostra",
        "slides": [
            ("Onde a IA já ajuda hoje",
             "Quatro frentes com utilidade prática, e um alerta sobre o que a pesquisa ainda não provou."),
            ("Documentação e síntese",
             "Rascunho de evoluções, cartas e sumários de alta, e extração de dados. Sempre com revisão do conteúdo."),
            ("Apoio à decisão",
             "Busca de diretrizes, estratificação de risco e identificação de candidatos a rastreamento ou a ensaios clínicos."),
            ("Imagem e educação",
             "Achados em radiologia e patologia, se validados para a população e o equipamento. E linguagem simples para o paciente, revisada."),
            ("O que a evidência mostra",
             "Numa revisão de 31 estudos com modelos de linguagem em prontuários de emergência, 22 avaliaram só o desempenho técnico."),
            ("E o que ainda falta",
             "Só 3 mediram utilidade clínica e nenhum mediu desfecho de paciente ou de segurança. Erros factuais e omissões foram relatados."),
            ("Útil não é o mesmo que benéfico",
             "Qual dessas quatro frentes está mais perto da sua rotina? Conta nos comentários."),
        ],
        "legenda": ("Documentação, apoio à decisão, imagem e educação do paciente são as frentes em que a IA já tem "
                    "utilidade na clínica. Mas utilidade técnica ainda não é benefício comprovado: numa revisão "
                    "sistemática de 31 estudos com modelos de linguagem em prontuários de emergência, 22 avaliaram "
                    "só desempenho técnico, 3 mediram utilidade clínica e nenhum mediu desfechos de pacientes ou de "
                    "segurança. Erros factuais, omissões e viés de automação foram relatados."),
        "fontes": ["wu"],
    },
    {
        "n": 3, "data": "28/01/2027", "titulo": "A primeira tarefa: delimitada, verificável e reversível",
        "slides": [
            ("Qual deve ser a primeira tarefa?",
             "Delimitada, fácil de conferir, reversível e longe do diagnóstico, do tratamento e da prioridade urgente."),
            ("Delimitada",
             "Um começo, um fim e um produto claro. Um rascunho de carta, não \"ajudar no plantão\"."),
            ("Fácil de conferir",
             "O profissional confere o resultado na fonte em poucos minutos."),
            ("Reversível",
             "Se a IA errar, o erro é corrigido antes de chegar ao paciente."),
            ("Longe da decisão clínica",
             "Não diagnostica, não trata e não define quem é atendido primeiro."),
            ("O degrau mais baixo de risco",
             "Um modelo de escopo de automação põe rascunho, sumarização e busca estruturada no nível 1: baixo risco, fácil de conferir e sem ação direta."),
            ("Comece pequeno",
             "Qual tarefa da sua rotina cumpre os quatro critérios? Escreve nos comentários."),
        ],
        "legenda": ("A primeira tarefa de IA na clínica deve ser delimitada, fácil de verificar, reversível e sem ação "
                    "direta sobre diagnóstico, tratamento ou prioridade urgente. Rascunho de documentação, "
                    "sumarização e recuperação estruturada de informação são os exemplos clássicos. Um artigo de "
                    "ponto de vista no JMIR propõe um escopo de automação em que essas tarefas ficam no nível de "
                    "menor risco, e recomenda começar com pilotos delimitados."),
        "fontes": ["pan"],
    },
    {
        "n": 4, "data": "29/01/2027", "titulo": "Critério 1: baixo potencial de dano direto",
        "slides": [
            ("Se a IA errar, o que acontece?",
             "Na primeira tarefa, o erro não atrasa o cuidado, não troca remédio e não esconde diagnóstico."),
            ("Os danos que não cabem no começo",
             "Atraso relevante, prescrição inadequada, diagnóstico perdido, mudança de prioridade e comunicação perigosa ao paciente."),
            ("Tarefas administrativas",
             "Agenda, lembretes e organização de documentos. O erro custa tempo, não saúde."),
            ("Documentação assistida",
             "A IA faz o rascunho e o profissional revisa antes de assinar."),
            ("Análise para melhoria da qualidade",
             "Dados agregados para achar padrões de processo, sem decidir o caso de um paciente."),
            ("Faça o teste do pior erro",
             "Imagine o pior erro possível da ferramenta. Se ele chega ao paciente antes de alguém ver, não é a primeira tarefa."),
            ("E o pior erro da sua ideia?",
             "Qual seria o pior erro da ferramenta que você quer testar? Conta nos comentários."),
        ],
        "legenda": ("O primeiro critério é o dano: o erro da IA não pode causar atraso relevante, prescrição "
                    "inadequada, perda de diagnóstico, mudança de prioridade ou comunicação perigosa ao paciente. "
                    "Tarefas administrativas, documentação assistida e análise para melhoria da qualidade são "
                    "começos mais apropriados. Um teste simples: imagine o pior erro da ferramenta e veja se ele "
                    "chega ao paciente antes de alguém conferir."),
        "fontes": ["gehin", "sages"],
    },
    {
        "n": 5, "data": "30/01/2027", "titulo": "Critério 2: conferir rápido, direto na fonte",
        "slides": [
            ("Dá para conferir em minutos?",
             "O resultado da IA precisa ser checado direto no prontuário, no laudo, no exame ou no protocolo."),
            ("Conferir não é refazer",
             "Se para checar é preciso reconstruir todo o raciocínio do modelo, a tarefa ainda não serve para começar."),
            ("Cada informação com a sua fonte",
             "Sumário com o dado do prontuário, resposta com a diretriz citada. O que não tem fonte, não entra."),
            ("Rascunho até a aprovação",
             "O texto gerado fica marcado como rascunho até a revisão e a aprovação clínica."),
            ("Cuidado com o piloto automático",
             "Quando a IA acerta quase sempre, a revisão vira rotina e o erro passa. Isso é viés de automação."),
            ("Uma regra simples",
             "Se você não sabe onde conferir cada informação, a tarefa ainda não está pronta."),
            ("Onde você confere?",
             "Que fonte você usaria para conferir o resultado da IA na sua rotina? Comenta."),
        ],
        "legenda": ("O segundo critério é a verificação: o profissional precisa conferir o resultado direto na "
                    "fonte, seja o prontuário, o laudo, o exame ou o protocolo, sem reconstruir o raciocínio do "
                    "modelo. O texto da IA fica como rascunho até a revisão e a aprovação clínica. E atenção ao "
                    "viés de automação: quando a ferramenta quase sempre acerta, a conferência fica automática e o "
                    "erro passa."),
        "fontes": ["pan", "toro"],
    },
    {
        "n": 6, "data": "31/01/2027", "titulo": "Critério 3: sem autonomia operacional",
        "slides": [
            ("A IA pode agir sozinha?",
             "Na primeira tarefa, não. Ela sugere e prepara. A ação depende de uma pessoa."),
            ("O que ela não faz",
             "Prescrever, mudar medicação, dar alta, classificar urgência, enviar mensagem clínica ou fazer algo irreversível."),
            ("Autonomia é uma escada",
             "Um modelo descreve 5 degraus, da informação (A0) ao manejo autônomo (A4). Ficar nos degraus baixos pode ser o certo."),
            ("Autorização antes de agir",
             "Toda ação executável precisa de autorização explícita, caso a caso, antes de sair."),
            ("Um jeito fácil de parar",
             "Deve ser simples corrigir, rejeitar, interromper e voltar ao fluxo manual."),
            ("Saber trabalhar sem ela",
             "A equipe precisa conseguir assumir o trabalho à mão quando a ferramenta sair do ar."),
            ("Quem pode desligar?",
             "Na sua equipe, quem poderia suspender uma ferramenta de IA? Comenta."),
        ],
        "legenda": ("O terceiro critério é a autonomia: na primeira tarefa, a IA não prescreve, não altera "
                    "medicação, não dá alta, não classifica urgência, não envia comunicação clínica e não executa "
                    "nada irreversível sem revisão explícita. Um artigo no JMIR descreve a autonomia como uma escada "
                    "de 5 degraus e lembra que subir é opcional. Sempre deve haver um jeito simples de corrigir, "
                    "rejeitar, interromper e voltar ao fluxo manual."),
        "fontes": ["liu", "sande"],
    },
    {
        "n": 7, "data": "01/02/2027", "titulo": "Critério 4: escopo e população por escrito",
        "slides": [
            ("Está escrito o que a IA pode fazer?",
             "Antes do piloto, escopo e população documentados. O que não está escrito vira uso improvisado."),
            ("A ficha da ferramenta",
             "Objetivo, usuários, dados permitidos, exclusões, limitações, versão do modelo e uso proibido."),
            ("Dados permitidos",
             "Quais dados entram e quais ficam de fora. Pela LGPD, dado de saúde é dado pessoal sensível."),
            ("Uso proibido",
             "Dizer o que a ferramenta não deve fazer protege tanto quanto dizer o que ela faz."),
            ("Quem fica fora do primeiro teste",
             "Crianças, gestantes, decisões de fim de vida, populações vulneráveis e casos de alto risco clínico."),
            ("A versão importa",
             "Registre a versão do modelo. Se ela mudar, o que foi validado pode não valer mais."),
            ("Sua ficha cabe numa página?",
             "O que não pode faltar na ficha de uma ferramenta de IA? Comenta."),
        ],
        "legenda": ("O quarto critério é o escopo: objetivo, usuários, dados permitidos, exclusões, limitações, "
                    "versão do modelo e uso proibido precisam estar por escrito antes do piloto. Crianças, "
                    "gestantes, decisões de fim de vida, populações vulneráveis e casos de alto risco clínico não "
                    "são bons primeiros cenários. E pela LGPD, dado de saúde é dado pessoal sensível."),
        "fontes": ["future"],
    },
    {
        "n": 8, "data": "02/02/2027", "titulo": "Critério 5: benefício mensurável e fluxo que encaixa",
        "slides": [
            ("Como saber se valeu a pena?",
             "Defina a linha de base e as medidas antes do piloto. Depois, não há com o que comparar."),
            ("Meça antes de começar",
             "Tempo de documentação, omissões, erros factuais e taxa de revisão no fluxo de hoje."),
            ("Meça as pessoas também",
             "Carga de trabalho, aceitação da equipe e eventos adversos entram na conta."),
            ("Compare com o cuidado habitual",
             "O benefício aparece na comparação com o que já se faz, não em números isolados."),
            ("Menos passos, não mais",
             "A ferramenta precisa encaixar no fluxo. Se cria um processo paralelo, a equipe abandona."),
            ("Gostar não é provar",
             "Satisfação é bom sinal, mas não mostra que a IA economiza tempo sem aumentar erros."),
            ("Qual é a sua linha de base?",
             "Quanto tempo a sua equipe gasta hoje com documentação? Alguém já mediu?"),
        ],
        "legenda": ("O quinto critério é o benefício: antes do piloto, defina a linha de base e as medidas, como "
                    "tempo de documentação, omissões, erros factuais, taxa de revisão, carga de trabalho, "
                    "aceitação e eventos adversos. O guia de consenso FUTURE-AI pede que a ferramenta se encaixe "
                    "no fluxo local e mostre benefício em comparação com o cuidado habitual. Integração boa reduz "
                    "etapas, não cria um processo paralelo."),
        "fontes": ["future"],
    },
    {
        "n": 9, "data": "03/02/2027", "titulo": "Bons primeiros exemplos, e o que fica para depois",
        "slides": [
            ("Por onde começar, e por onde não",
             "Seis boas primeiras tarefas e as que ficam para uma fase mais madura."),
            ("Rascunhos e sumários",
             "Rascunho de evolução ou carta de alta, e sumário do prontuário para revisão médica."),
            ("Dados e fontes",
             "Extração de dados estruturados para auditoria, e busca de diretrizes e artigos com a fonte visível."),
            ("Transcrição e agenda",
             "Transcrição clínica sem inserção automática no prontuário, e lembretes ou agendamento sem decisão clínica."),
            ("Fica para depois",
             "Triagem de emergência, diagnóstico, ajuste de medicamentos e estratificação para tratamento."),
            ("Também fica para depois",
             "Previsão de deterioração, orientação direta ao paciente e tudo o que possa atrasar o cuidado."),
            ("Qual você testaria primeiro?",
             "Das seis boas primeiras tarefas, qual cabe melhor na sua rotina? Comenta."),
        ],
        "legenda": ("Bons primeiros exemplos: rascunho de evolução ou carta de alta, sumário de prontuário para "
                    "revisão médica, extração de dados estruturados para auditoria, busca de diretrizes com fonte "
                    "visível, transcrição clínica sem inserção automática no prontuário e lembretes ou agendamento "
                    "sem decisão clínica. Ficam para depois: triagem de emergência, diagnóstico, ajuste de "
                    "medicamentos, estratificação para tratamento, previsão de deterioração e orientação direta ao "
                    "paciente."),
        "fontes": ["pan", "liu"],
    },
    {
        "n": 10, "data": "04/02/2027", "titulo": "Antes de implantar: uso pretendido e validação local",
        "slides": [
            ("Funcionou no artigo. E aqui?",
             "Antes de implantar, defina o uso pretendido e valide a ferramenta no seu contexto."),
            ("Uso pretendido",
             "Qual problema, em qual população, que decisão a IA influencia, quais os limites e o que se faz com o resultado."),
            ("Validação externa e local",
             "Desempenho em dados de outros lugares e nos seus próprios pacientes, com o seu equipamento."),
            ("Olhe por subgrupo",
             "Um bom resultado geral pode esconder um resultado ruim em idosos, crianças ou num setor."),
            ("Falso positivo e falso negativo",
             "Um gera exames e ansiedade sem necessidade. O outro pode atrasar o tratamento."),
            ("Acurácia não é utilidade",
             "Acurácia ou área sob a curva, sozinhas, não mostram se o paciente fica melhor. Compare com o cuidado habitual."),
            ("Validação silenciosa",
             "A IA roda em paralelo, sem afetar o cuidado, antes do uso real. Sua instituição já fez isso?"),
        ],
        "legenda": ("Antes de implantar, defina o uso pretendido: problema clínico, população, decisão influenciada, "
                    "limites e ação associada ao resultado. Depois valide fora e dentro de casa: desempenho por "
                    "subgrupos, falsos positivos e negativos, impacto no fluxo e comparação com o cuidado habitual. "
                    "O checklist PRIME 2.0, da imagem cardiovascular, lembra que métricas estatísticas não se "
                    "traduzem direto em utilidade clínica."),
        "fontes": ["prime", "future"],
    },
    {
        "n": 11, "data": "05/02/2027", "titulo": "Integrar, monitorar e governar",
        "slides": [
            ("Depois do sim, começa o trabalho",
             "Integração ao fluxo, monitoramento contínuo e governança mantêm a ferramenta segura."),
            ("Integração",
             "Conexão com o prontuário, treinamento, registro da versão e um jeito simples de corrigir, suspender e escalar."),
            ("Monitoramento contínuo",
             "Desempenho, mudança de comportamento do modelo, diferenças entre grupos, discordâncias, eventos adversos e quase-erros."),
            ("Governança",
             "Proteção de dados, transparência, consentimento quando couber e quem responde pelo quê na instituição."),
            ("Supervisão humana não basta",
             "Pôr um profissional no circuito não compensa uma ferramenta mal validada. Ninguém pega todo erro de um sistema opaco."),
            ("Supervisão que funciona",
             "Quem supervisiona precisa conhecer o sistema, ter tempo, ter autoridade para contestar e conseguir intervir."),
            ("Quem cuida da IA depois?",
             "Na sua instituição, quem acompanha uma ferramenta de IA depois que ela entra? Comenta."),
        ],
        "legenda": ("Depois da aprovação, a segurança depende de integração ao fluxo, monitoramento contínuo e "
                    "governança: desempenho, deriva do modelo, desigualdades entre grupos, taxa de discordância, "
                    "eventos adversos e quase-erros. Um artigo no BMJ alerta que pôr o clínico no circuito não "
                    "compensa um sistema mal validado. E um comentário na npj Digital Medicine lista o que torna a "
                    "supervisão real: conhecer o sistema, ter tempo, ter autoridade e conseguir intervir."),
        "fontes": ["toro", "sande", "gehin", "future"],
    },
    {
        "n": 12, "data": "06/02/2027", "titulo": "Um fluxo, validação silenciosa e critério para parar",
        "slides": [
            ("A melhor primeira tarefa",
             "Economiza tempo, mostra o erro antes de chegar ao paciente e deixa o controle real com o profissional."),
            ("Passo 1: um único fluxo",
             "Uma tarefa, uma equipe, um tipo de caso. Não tente tudo ao mesmo tempo."),
            ("Passo 2: validação silenciosa",
             "A IA roda em paralelo, sem afetar o cuidado, e a equipe compara com o que foi feito."),
            ("Passo 3: critérios antes de começar",
             "Quando continuar, quando suspender e quando voltar ao processo manual. Tudo por escrito, antes do início."),
            ("Passo 4: piloto supervisionado",
             "Com revisão obrigatória e as mesmas medidas da linha de base."),
            ("Diagnóstico e tratamento vêm depois",
             "Exigem validação prospectiva local, revisão clínica obrigatória e monitoramento formal antes do uso de rotina."),
            ("Salve este roteiro",
             "Qual será a primeira tarefa da sua equipe? Conta nos comentários."),
        ],
        "legenda": ("A melhor primeira tarefa é aquela em que a IA economiza tempo, o erro é detectável antes de "
                    "afetar o paciente e o profissional mantém controle real sobre a decisão. O caminho: escolher "
                    "um único fluxo, fazer validação silenciosa local, definir antes os critérios de continuidade, "
                    "suspensão e retorno ao processo manual, e só então o piloto supervisionado. Decisões de "
                    "diagnóstico, tratamento ou triagem pedem validação prospectiva e monitoramento formal."),
        "fontes": ["liu", "pan", "future"],
    },
]

# Notas só para a prévia (não vão para o site): onde a fonte foi lida por resumo.
NOTAS_PREVIA = {
    4: "Gehin et al. foi lido só por um resumo secundário; o white paper da SAGES sustenta apenas a análise para melhoria da qualidade.",
    11: "Para monitoramento, a fonte citada no texto original (van de Sande et al.) não detalha deriva, discordância e quase-erros no resumo; usei também FUTURE-AI e Gehin et al.",
}

# Citação curta para legendas e "Sobre este episódio"
CURTA = {
    "pan": "Pan, Liu e Liu, J Med Internet Res, 2026",
    "liu": "Liu e Liu, J Med Internet Res, 2026",
    "wu": "Wu et al., J Med Internet Res, 2026 (revisão sistemática)",
    "strong": "Strong et al., npj Digital Medicine, 2026 (revisão de escopo)",
    "gehin": "Gehin et al., npj Digital Medicine, 2026",
    "sages": "Guzman et al., white paper da SAGES, Surgical Endoscopy, 2026",
    "sande": "van de Sande et al., npj Digital Medicine, 2026",
    "future": "FUTURE-AI, Lekadir et al., BMJ, 2025",
    "prime": "PRIME 2.0, Kagiyama et al., JACC: Cardiovascular Imaging, 2026",
    "toro": "Toro-Tobon et al., BMJ, 2026",
}
