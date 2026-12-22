#!/usr/bin/env python3
"""Gera o guia "IA, dados e confiança: do hype ao valor real".

Página: novidades/ia-dados-e-confianca.html
Imagem de prévia: assets/og/guia-ia-dados-confianca.jpg

Texto próprio, base da série "IA de confiança". Os diagramas são desenhos
próprios em SVG. Reaproveita o cabeçalho, o estilo e o rodapé do guia
"Como construir projetos de IA do zero" (novidades/construir-projetos-de-ia-do-zero.html).

Uso:
    python3 gerar_guia_confianca.py
"""
import html, os, re
from urllib.parse import quote

BASE = os.path.dirname(os.path.abspath(__file__))
MODELO = os.path.join(BASE, "novidades", "construir-projetos-de-ia-do-zero.html")
SLUG = "ia-dados-e-confianca"
PAGINA = os.path.join(BASE, "novidades", SLUG + ".html")
URL = "https://serufo.github.io/novidades/" + SLUG + ".html"
OG_SLUG = "guia-ia-dados-confianca"
OG_IMG = "https://serufo.github.io/assets/og/" + OG_SLUG + ".jpg"
TITULO = "IA, dados e confiança: do hype ao valor real"
DESCRICAO = ("Por que a IA é uma transformação contínua e o que a torna confiável: propósito claro, dados de "
             "qualidade, proveniência, LGPD, o plano brasileiro de IA e responsabilidade humana, com exemplos de saúde.")
OG_ALT = TITULO + ", guia do Serufo"
PUBLICADO = os.environ.get("PUBLICADO", "22/12/2026")

AZUL, ROXO, ROSA, VERDE, AMBAR, VERMELHO, CINZA = ("#3b82f6", "#8b5cf6", "#ec4899", "#10b981",
                                                   "#f59e0b", "#f43f5e", "#64748b")
ESC = html.escape


# ---------- peças de desenho ----------

def defs(id_, cor=AMBAR):
    return (f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{cor}"/></marker></defs>')


def caixa(x, y, w, h, cor, nome, descs=(), num=None):
    s = (f'<rect class="caixa-h" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
         f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{cor}"/>'
         f'<text class="nome" x="{x + 14}" y="{y + 22}">{ESC(nome)}</text>')
    for i, d in enumerate(descs):
        s += f'<text class="desc" x="{x + 14}" y="{y + 40 + 15 * i}">{ESC(d)}</text>'
    if num is not None:
        s += (f'<circle cx="{x + w - 16}" cy="{y + 18}" r="11" fill="{cor}"/>'
              f'<text class="num" x="{x + w - 16}" y="{y + 22.5}" text-anchor="middle">{num}</text>')
    return s


def seta(d, mk, extra=""):
    return f'<path class="seta" d="{d}" marker-end="url(#{mk})"{extra}/>'


def svg(id_, h, titulo_acessivel, corpo, cor=AMBAR):
    return (f'<svg class="harness" viewBox="0 0 760 {h}" role="img" aria-labelledby="{id_}Tit">\n'
            f'      <title id="{id_}Tit">{ESC(titulo_acessivel)}</title>\n      {defs(id_, cor)}{corpo}\n    </svg>')


def legenda(t):
    return f'    <p class="legenda-fig">{t}</p>'


# ---------- os diagramas ----------

def fig_cadeia():
    mk = "cad"
    etapas = [("Propósito", ["problema real e", "medida de valor"], AZUL),
              ("Dados", ["de qualidade, com", "origem conhecida"], ROXO),
              ("Modelo", ["escolhido para", "o problema"], ROSA),
              ("Governança", ["regras, LGPD,", "segurança"], AMBAR),
              ("Valor real", ["medido e", "monitorado"], VERDE)]
    c = '<text class="titulo-h" x="24" y="30">A cadeia que transforma IA em valor</text>'
    x = 22
    for i, (n, d, cor) in enumerate(etapas):
        c += caixa(x, 58, 132, 82, cor, n, d)
        if i < 4:
            c += seta(f"M{x + 132} 99H{x + 145}", mk)
        x += 146
    c += ('<rect class="faixa" x="22" y="170" width="716" height="58" rx="12"/>'
          '<text class="nome" x="40" y="194">Pessoa responsável em todas as etapas</text>'
          '<text class="desc" x="40" y="213">define o propósito, confere os dados e o resultado, e responde por ele</text>')
    for i in range(5):
        cx = 88 + 146 * i
        c += f'<path class="seta" d="M{cx} 168V144" style="stroke-dasharray:4 4"/>'
    c += ('<text class="rotulo-h" x="24" y="258">Se um elo falha, o valor some: modelo avançado não compensa '
          'propósito vago nem dado ruim.</text>')
    return svg("cad", 276, "Cadeia do valor: propósito, dados, modelo, governança e valor real, com uma pessoa "
               "responsável em todas as etapas", c)


def fig_cascata():
    mk = "cas"
    passos = [("Origem", ["alergia anotada", "só em texto livre"], AMBAR),
              ("Extração", ["o campo de alergia", "fica vazio"], "#f97316"),
              ("Base", ["o paciente aparece", "sem alergia"], "#ef4444"),
              ("Modelo", ["aprende sem", "esse dado"], "#e11d48"),
              ("Resultado", ["prescrição sem", "alerta, bem escrita"], "#be123c")]
    c = '<text class="titulo-h" x="24" y="30">Uma cascata de dados, passo a passo</text>'
    for i, (n, d, cor) in enumerate(passos):
        x, y = 22 + 144 * i, 52 + 44 * i
        c += caixa(x, y, 136, 72, cor, n, d, i + 1)
        if i < 4:
            c += seta(f"M{x + 136} {y + 36}H{x + 174}V{y + 42}", mk)
    c += ('<text class="rotulo-h" x="24" y="330">Um problema pequeno na origem cresce a cada etapa. '
          'No fim, o erro chega bem escrito e convincente.</text>')
    return svg("cas", 346, "Cascata de dados: uma alergia anotada só em texto livre some na extração, na base e "
               "no modelo, e termina numa prescrição sem alerta", c, VERMELHO)


def fig_garimpo():
    mk = "gar"
    etapas = [("Trilhões de documentos", "o cascalho: tudo o que existe", 700),
              ("Seleção", "o que tem relação com a pergunta", 590),
              ("Limpeza", "tirar duplicados, erros e ruído", 480),
              ("Transformação", "padronizar formatos e termos", 380),
              ("Mineração", "achar padrões com algoritmos", 290),
              ("Interpretação", "o especialista confere o achado", 210)]
    c = '<text class="titulo-h" x="24" y="30">O garimpo dos dados</text>'
    y = 50
    cores = ["#78716c", "#a8a29e", AZUL, ROXO, ROSA, VERDE]
    for i, (n, d, w) in enumerate(etapas):
        x = 380 - w / 2
        c += (f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="10" fill="{cores[i]}" opacity=".92"/>'
              f'<text class="branco" x="380" y="{y + 18}" text-anchor="middle">{ESC(n)}</text>'
              f'<text class="branco-d" x="380" y="{y + 33}" text-anchor="middle">{ESC(d)}</text>')
        y += 48
    c += seta("M380 338V352", mk)
    c += ('<circle cx="380" cy="374" r="20" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>'
          '<path d="M370 370l6-6 8 2 4 7-5 7-9 1z" fill="#fde68a"/>'
          '<text class="nome" x="412" y="370">A pepita</text>'
          '<text class="desc" x="412" y="387">um conhecimento útil, novo e conferido</text>')
    return svg("gar", 410, "Funil do garimpo de dados: de trilhões de documentos, passando por seleção, limpeza, "
               "transformação, mineração e interpretação, até a pepita de conhecimento conferido", c)


def fig_comparacao():
    cols = [("Chatbot engessado", ROSA, ["segue um roteiro fixo", "de perguntas e respostas"],
             ["responde fora do assunto", "ou repete o menu"], "nao"),
            ("Automação rígida (RPA)", AMBAR, ["repete cliques e passos", "sempre na mesma ordem"],
             ["para no meio e abre", "um chamado"], "nao"),
            ("IA agêntica com regras", VERDE, ["entende o contexto, planeja", "e usa ferramentas"],
             ["resolve dentro das regras", "ou passa para uma pessoa"], "sim")]
    c = '<text class="titulo-h" x="24" y="30">O que acontece diante de uma exceção</text>'
    for i, (n, cor, faz, exc, cls) in enumerate(cols):
        x = 22 + 244 * i
        c += (f'<rect class="caixa-h" x="{x}" y="50" width="228" height="200" rx="12"/>'
              f'<rect x="{x}" y="50" width="228" height="34" rx="12" fill="{cor}"/>'
              f'<rect x="{x}" y="72" width="228" height="12" fill="{cor}"/>'
              f'<text class="branco" x="{x + 14}" y="72">{ESC(n)}</text>'
              f'<text class="rotulo-h" x="{x + 14}" y="108">O que faz</text>'
              f'<text class="desc" x="{x + 14}" y="128">{ESC(faz[0])}</text>'
              f'<text class="desc" x="{x + 14}" y="144">{ESC(faz[1])}</text>'
              f'<path d="M{x + 14} 162H{x + 214}" stroke="var(--border)" stroke-width="1"/>'
              f'<text class="rotulo-h" x="{x + 14}" y="184">Diante do inesperado</text>'
              f'<text class="{cls}" x="{x + 14}" y="206">{ESC(exc[0])}</text>'
              f'<text class="{cls}" x="{x + 14}" y="224">{ESC(exc[1])}</text>')
    c += ('<text class="rotulo-h" x="24" y="276">Exemplo de exceção: um procedimento cobrado com código '
          'diferente do que está no prontuário.</text>')
    return svg("cmp", 292, "Comparação entre chatbot engessado, automação rígida e IA agêntica com regras "
               "diante de uma exceção", c)


def fig_glosas():
    mk = "glo"
    c = '<text class="titulo-h" x="24" y="30">Agente de conciliação contra glosas</text>'
    c += caixa(22, 52, 150, 62, AZUL, "Prontuário", ["o que foi feito"])
    c += caixa(22, 132, 150, 62, AZUL, "Conta", ["o que será cobrado"])
    c += seta("M172 83H196V112H210", mk) + seta("M172 163H196V134H210", mk)
    c += caixa(212, 88, 176, 70, ROXO, "Agente concilia", ["compara com as regras", "do contrato"], 1)
    c += seta("M388 123H398", mk)
    c += ('<path d="M452 91L504 123L452 155L400 123Z" fill="var(--card)" stroke="#f59e0b" stroke-width="1.6"/>'
          '<text class="nome" x="452" y="127" text-anchor="middle">Diverge?</text>')
    c += seta("M452 91V66H540", mk) + '<text class="sim" x="462" y="60">Não</text>'
    c += caixa(542, 40, 196, 52, VERDE, "Segue para envio", ["sem intervenção"])
    c += seta("M452 155V186H540", mk) + '<text class="nao" x="462" y="180">Sim</text>'
    c += caixa(542, 156, 196, 62, AMBAR, "Sugere um ajuste", ["e mostra a evidência"], 2)
    c += seta("M640 218V238", mk)
    c += caixa(542, 240, 196, 62, ROSA, "Faturista decide", ["aprova, corrige ou recusa"], 3)
    c += ('<rect class="faixa" x="22" y="240" width="500" height="62" rx="12"/>'
          '<text class="nome" x="40" y="264">Registro de auditoria</text>'
          '<text class="desc" x="40" y="283">cada leitura, sugestão e decisão fica guardada, com data e autor</text>')
    c += '<path class="seta" d="M540 271H524" style="stroke-dasharray:4 4"/>'
    c += ('<text class="rotulo-h" x="24" y="330">Regra de ouro: o agente lê e sugere; quem altera a conta é '
          'uma pessoa.</text>')
    return svg("glo", 346, "Fluxo do agente de conciliação contra glosas: prontuário e conta entram, o agente "
               "compara com o contrato; se não diverge, segue; se diverge, sugere ajuste com evidência e o "
               "faturista decide; tudo vai para o registro de auditoria", c)


def fig_conciliacao():
    mk = "con"
    c = '<text class="titulo-h" x="24" y="30">Apoio à conciliação medicamentosa</text>'
    c += caixa(22, 52, 160, 62, AZUL, "Lista de casa", ["paciente e família"])
    c += caixa(22, 132, 160, 62, AZUL, "Prescrição", ["da internação"])
    c += seta("M182 83H200V112H214", mk) + seta("M182 163H200V134H214", mk)
    c += caixa(216, 82, 176, 82, ROXO, "Agente compara", ["dose, via, frequência,", "omissões, duplicidades"], 1)
    c += seta("M392 123H404", mk)
    c += caixa(406, 82, 154, 82, AMBAR, "Discrepâncias", ["cada uma com a", "fonte da informação"], 2)
    c += seta("M560 123H568V83H576", mk)
    c += caixa(578, 52, 160, 62, ROSA, "Farmacêutico", ["avalia cada item"], 3)
    c += seta("M658 114V130", mk)
    c += caixa(578, 132, 160, 62, VERDE, "Equipe médica", ["decide a conduta"], 4)
    c += ('<text class="rotulo-h" x="24" y="224">O agente não prescreve nem suspende nada: ele organiza a '
          'comparação para quem decide.</text>')
    return svg("con", 240, "Fluxo de apoio à conciliação medicamentosa: lista de casa e prescrição da internação "
               "entram, o agente compara e lista discrepâncias com a fonte, o farmacêutico avalia e a equipe "
               "médica decide", c)


def fig_promessa():
    c = '<text class="titulo-h" x="24" y="30">Promessa e medida: redução do tempo de documentação</text>'
    linhas = [("Promessa comum no mercado", 30, "#a8a29e", "até 30%", "sem estudo publicado que eu tenha achado"),
              ("Ferramenta A no ensaio da UCLA", 9.5, VERDE, "9,5%", "diferença estatística confirmada"),
              ("Ferramenta B no ensaio da UCLA", 1.7, AMBAR, "1,7%", "sem diferença estatística")]
    escala = 20  # px por ponto percentual
    y = 62
    for nome, v, cor, rot, obs in linhas:
        w = v * escala
        tracejado = ' stroke="#78716c" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".35"' if v == 30 else ""
        c += (f'<text class="nome" x="24" y="{y}">{ESC(nome)}</text>'
              f'<text class="desc" x="290" y="{y}">{ESC(obs)}</text>'
              f'<rect x="24" y="{y + 10}" width="{w}" height="24" rx="6" fill="{cor}"{tracejado}/>'
              f'<text class="nome" x="{34 + w}" y="{y + 27}">{rot}</text>')
        y += 72
    c += ('<text class="rotulo-h" x="24" y="290">Ensaio randomizado com 238 médicos, NEJM AI, novembro de 2025. '
          'A medida não incluiu o tempo de corrigir o rascunho.</text>')
    return svg("pro", 306, "Gráfico de barras: a promessa de até 30% de redução, sem estudo publicado encontrado, "
               "contra 9,5% e 1,7% medidos num ensaio randomizado", c)


def fig_pbia():
    c = '<text class="titulo-h" x="24" y="30">Plano Brasileiro de IA 2024-2028: previsto por eixo</text>'
    eixos = [("Eixo 4 · Inovação empresarial", 13.79, "R$ 13,79 bi", CINZA),
             ("Eixo 1 · Infraestrutura e desenvolvimento", 5.79, "R$ 5,79 bi", CINZA),
             ("Eixo 3 · Serviços públicos", 1.76, "R$ 1,76 bi", CINZA),
             ("Eixo 2 · Formação e capacitação", 1.15, "R$ 1,15 bi", CINZA),
             ("Ações de impacto imediato", 0.435, "R$ 435 mi", CINZA),
             ("Eixo 5 · Regulação e governança", 0.10325, "R$ 103 mi", AMBAR)]
    escala = 24  # px por bilhão
    y = 60
    for nome, v, rot, cor in eixos:
        w = max(v * escala, 3)
        cls = "nome" if cor == AMBAR else "desc"
        c += (f'<text class="{cls}" x="24" y="{y + 5}">{ESC(nome)}</text>'
              f'<rect x="300" y="{y - 10}" width="{w}" height="22" rx="5" fill="{cor}" opacity="{1 if cor == AMBAR else .55}"/>'
              f'<text class="nome" x="{308 + w}" y="{y + 6}">{rot}</text>')
        y += 38
    c += ('<path d="M300 44V278" stroke="var(--border)" stroke-width="1"/>'
          '<text class="rotulo-h" x="24" y="300">O eixo onde está o Centro Nacional de Transparência Algorítmica '
          'e IA Confiável tem menos de 0,5% do total previsto.</text>')
    return svg("pbi", 316, "Gráfico de barras com o valor previsto por eixo do Plano Brasileiro de IA, com destaque "
               "para o eixo 5, regulação e governança, com R$ 103 milhões", c)


def fig_checklist():
    itens = [("Propósito", ["qual problema e qual", "medida de valor?"], AZUL),
             ("Qualidade dos dados", ["completos, atuais e da", "população certa?"], ROXO),
             ("Proveniência", ["de onde vieram, com", "que licença?"], ROSA),
             ("Segurança e LGPD", ["base legal, acesso", "mínimo, registro?"], AMBAR),
             ("Responsável", ["quem revisa, quem", "decide, quem responde?"], VERDE),
             ("Monitoramento", ["como os erros são", "achados e corrigidos?"], CINZA)]
    c = '<text class="titulo-h" x="24" y="30">Checklist de confiança: seis perguntas antes de usar</text>'
    for i, (n, d, cor) in enumerate(itens):
        x = 22 + 244 * (i % 3)
        y = 52 + 96 * (i // 3)
        c += caixa(x, y, 228, 80, cor, n, d, i + 1)
    c += ('<text class="rotulo-h" x="24" y="268">Uma resposta "não sei" em qualquer item é motivo para parar '
          'e perguntar antes de assinar.</text>')
    return svg("chk", 284, "Checklist de confiança com seis perguntas: propósito, qualidade dos dados, proveniência, "
               "segurança e LGPD, responsável e monitoramento", c)


# ---------- o texto ----------

def a(url, t):
    return f'<a href="{url}" target="_blank" rel="noopener">{t}</a>'


U_INDEX = "https://hai.stanford.edu/news/ai-index-2025-state-of-ai-in-10-charts"
U_CASC = "https://research.google/pubs/everyone-wants-to-do-the-model-work-not-the-data-work-data-cascades-in-high-stakes-ai/"
U_KDD = "https://www.doi.org/10.1609/AIMAG.V17I3.1230"
U_PROV = "https://www.media.mit.edu/publications/a-large-scale-audit-of-dataset-licensing-and-attribution-in-ai/"
U_RCT = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12768499/"
U_PBIA = "https://conteudo.sidi.org.br/hubfs/202409%20PBIA%202024-2028%20IA%20Para%20o%20Bem%20de%20Todos.pdf?hsLang=pt-br"
U_AGOV = ("https://agenciagov.ebc.com.br/noticias/202608/brasil-avanca-em-infraestrutura-propria-para-"
          "inteligencia-artificial-com-supercomputacao-e-nuvem-nacional")
U_EXAME = "https://exame.com/brasil/governo-anuncia-r-23-bilhoes-para-infraestrutura-de-ia-e-supercomputador-no-brasil/"
U_CGI = "https://www.cgi.br/reunioes/pdf/2026/01/23/ordinaria/CGI.br_Ata_Reuniao_23_01_2026.pdf"
U_LGPD = "https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm"
U_L13853 = "https://planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13853.htm"
U_METRO = "https://www.metropoles.com/brasil/apos-impasse-camara-decide-adiar-votacao-do-marco-legal-da-ia"
U_TEC = "https://www.tecstudio.com.br/brasil/camara-vota-hoje-o-marco-legal-da-ia-o-que-muda-para-voce-e-para-as-big-techs/"

PARTES = [
    ("fa-arrow-trend-up", "Não é hype: é uma transformação contínua", f"""
<p>Toda tecnologia nova passa por uma fase de exagero. A diferença da inteligência artificial é que a adoção não parou quando o barulho diminuiu: ela continua crescendo, ficando mais barata e entrando em áreas sensíveis como a saúde. Por isso vale tratá-la como uma transformação contínua, e não como uma moda.</p>
<p>Os números do {a(U_INDEX, "AI Index 2025")}, da Universidade Stanford, mostram as duas faces dessa transformação:</p>
<ul>
<li><strong>Adoção:</strong> 78% das organizações disseram usar IA em 2024. Em 2023 eram 55%.</li>
<li><strong>Custo:</strong> rodar um modelo do nível do GPT-3.5 custava US$ 20 por milhão de tokens em novembro de 2022 e US$ 0,07 em outubro de 2024, uma queda de mais de 280 vezes.</li>
<li><strong>Saúde:</strong> a agência americana FDA aprovou 223 dispositivos médicos com IA em 2023. Em 2015 foram 6.</li>
<li><strong>Riscos:</strong> a base de incidentes de IA registrou 233 casos em 2024, um recorde e 56,4% a mais que em 2023.</li>
</ul>
<p>Ou seja: a IA está ficando mais presente e mais acessível, e os problemas crescem junto. O que separa uma da outra, o valor real do incidente, não é o modelo mais novo. É uma cadeia de cuidados que começa antes do modelo e continua depois dele.</p>
{fig_cadeia()}
{legenda("Desenho próprio. Cada parte deste guia trata de um elo da cadeia.")}
"""),
    ("fa-bullseye", "Propósito antes do modelo", """
<p>A pergunta que mais economiza dinheiro num projeto de IA é a primeira: qual problema isso resolve? Se a resposta for "usar IA" ou "não ficar para trás", o projeto já começou sem rumo. Propósito claro quer dizer três coisas: uma tarefa definida, quem vai usar e uma medida de valor que dá para acompanhar.</p>
<p>Dois exemplos da saúde mostram a diferença:</p>
<div class="tabela"><table>
<thead><tr><th>Pergunta</th><th>Redução de glosas</th><th>Conciliação medicamentosa</th></tr></thead>
<tbody>
<tr><td>Qual tarefa?</td><td>Conferir, antes do envio, se a conta bate com o prontuário e com o contrato</td><td>Comparar o que o paciente usa em casa com o que foi prescrito na internação</td></tr>
<tr><td>Quem usa?</td><td>Equipe de faturamento e auditoria</td><td>Farmacêutico clínico</td></tr>
<tr><td>Como medir o valor?</td><td>Glosas evitadas e tempo gasto com recursos</td><td>Discrepâncias encontradas e resolvidas antes da alta</td></tr>
<tr><td>Medida que engana</td><td>Quantas contas a IA leu</td><td>Quantos alertas a IA gerou</td></tr>
</tbody></table></div>
<p>Glosa é o valor que a operadora de saúde se recusa a pagar ao hospital, muitas vezes por divergência entre o que foi registrado e o que foi cobrado. Conciliação medicamentosa é a checagem que evita que um remédio de uso contínuo seja esquecido, duplicado ou dado na dose errada durante a internação.</p>
<p>Às vezes, a resposta honesta é que o problema não precisa de IA. Se uma regra simples ou uma planilha resolvem, a IA só acrescenta custo e risco.</p>
"""),
    ("fa-trash-can", "Lixo trabalhado: dado ruim, resposta bonita", f"""
<p>Um modelo avançado alimentado com dados ruins não entrega uma resposta ruim com cara de ruim. Ele entrega lixo trabalhado: um texto fluente, bem formatado e convincente, construído em cima de um erro. Quanto melhor o modelo, mais bonito o erro.</p>
<p>Dado ruim, na prática, é dado incompleto, desatualizado, mal rotulado ou coletado numa população diferente daquela em que a IA vai ser usada. O problema raramente aparece de uma vez. Ele se acumula.</p>
<p>Uma pesquisa do Google, {a(U_CASC, "Data Cascades in High-Stakes AI")} (CHI 2021), entrevistou 53 profissionais de IA que trabalhavam em áreas de alto risco, como saúde, na Índia, na África e nos Estados Unidos. Desses, 92% relataram pelo menos uma "cascata de dados": um problema pequeno nos dados que se propaga pelas etapas do projeto e vira um erro grande no resultado. O título do estudo resume a causa: todo mundo quer trabalhar no modelo, ninguém quer trabalhar nos dados.</p>
{fig_cascata()}
{legenda("Desenho próprio, com um exemplo inventado. A cascata é invisível porque cada etapa parece correta isoladamente.")}
<p>Três perguntas ajudam a avaliar qualquer base de dados antes de confiar no que sai dela: de onde veio, quem conferiu e quando foi atualizada pela última vez.</p>
<div class="nota"><strong>Para aprofundar.</strong> A série <a href="../series/o-que-a-ia-aprende-com-os-dados.html">O que a IA aprende com os dados</a> mostra, episódio a episódio, como viés e atalhos estatísticos nos dados chegam à clínica.</div>
"""),
    ("fa-gem", "Garimpo: a pepita em trilhões de documentos", f"""
<p>Minerar dados é parecido com garimpar ouro. Existe uma quantidade enorme de cascalho, trilhões de documentos, registros e mensagens, e no meio dele algumas pepitas: um padrão útil, uma relação que ninguém tinha visto, um grupo de pacientes que precisa de atenção.</p>
<p>A comparação ajuda a lembrar duas coisas. A primeira: a maior parte do trabalho é tirar cascalho, não achar ouro. A segunda: o que parece ouro precisa ser conferido por quem entende, porque há muito ouro de tolo nos dados.</p>
<p>O artigo clássico de Fayyad, Piatetsky-Shapiro e Smyth, {a(U_KDD, "From Data Mining to Knowledge Discovery in Databases")} (AI Magazine, 1996), já mostrava a mineração como uma etapa de um processo maior, a descoberta de conhecimento em bases de dados. Antes dela vêm selecionar, limpar e transformar os dados. Depois dela vem interpretar o que foi achado.</p>
{fig_garimpo()}
{legenda("Desenho próprio, inspirado nas etapas do processo de descoberta de conhecimento descrito por Fayyad e colegas.")}
<p>Exemplo de saúde, inventado: num hospital, milhares de evoluções clínicas em texto livre podem esconder reações adversas a medicamentos que nunca foram notificadas. A mineração encontra os candidatos. Mas só a farmacovigilância, olhando caso a caso, transforma esses candidatos em notificações de verdade.</p>
"""),
    ("fa-fingerprint", "De onde veio esse dado? Proveniência", f"""
<p>Ninguém confiaria num resultado de exame sem saber de que laboratório ele veio. Com dados de IA deveria ser igual. Proveniência é a história do dado: quem o criou, de onde foi tirado, com que licença, quando, e que transformações sofreu até chegar ao modelo.</p>
<p>O problema é que essa história costuma se perder. Uma auditoria publicada na Nature Machine Intelligence em 2024, {a(U_PROV, "A large-scale audit of dataset licensing and attribution in AI")}, examinou mais de 1.800 bases de texto usadas para treinar modelos de linguagem. Nas plataformas que hospedam essas bases, a licença estava ausente em mais de 70% dos casos, e a categoria da licença estava errada em mais de 50%.</p>
<p>Sem proveniência, é impossível responder a perguntas básicas: esse dado podia ser usado para isso? Ele representa os pacientes que eu atendo? Ele foi anonimizado direito?</p>
<p>Uma ficha mínima resolve boa parte do problema. Para cada base usada num projeto de IA, registre:</p>
<ul>
<li><strong>Origem:</strong> quem gerou os dados e em que sistema.</li>
<li><strong>Data:</strong> período coberto e data da última atualização.</li>
<li><strong>Licença ou base legal:</strong> o que autoriza o uso para esta finalidade.</li>
<li><strong>População:</strong> de quem são os dados, e quem ficou de fora.</li>
<li><strong>Tratamento:</strong> o que foi limpo, transformado ou anonimizado, e por quem.</li>
</ul>
"""),
    ("fa-robot", "Além do chatbot e do RPA: IA agêntica com governança", f"""
<p>Muita gente já se frustrou com dois tipos de automação. O chatbot engessado, que só entende as perguntas do roteiro. E a automação rígida, conhecida como RPA, que repete cliques e passos fixos e trava na primeira exceção. Os dois funcionam bem enquanto o mundo se comporta como o previsto. Na saúde, o mundo raramente se comporta assim.</p>
<p>A IA agêntica é diferente: ela compreende o contexto, planeja os passos, usa ferramentas e executa a tarefa do início ao fim. Mas essa capacidade só é segura quando o agente opera sob parâmetros rígidos de governança: o que pode ler, o que pode apenas sugerir, o que nunca pode alterar sozinho e quem aprova cada decisão.</p>
{fig_comparacao()}
{legenda("Desenho próprio. Na exceção, o agente bem configurado não improvisa fora das regras: resolve dentro delas ou passa o caso para uma pessoa.")}
<h3>Exemplo 1: redução de glosas</h3>
<p>Um agente pode fazer auditoria e conciliação contínua entre o prontuário e o faturamento, antes de a conta ser enviada à operadora. Ele compara o que foi registrado com o que será cobrado e com as regras do contrato. Quando encontra uma divergência, não corrige sozinho: prepara a sugestão de ajuste, mostra a evidência e deixa a decisão com o faturista.</p>
{fig_glosas()}
{legenda("Desenho próprio, com um fluxo ilustrativo. As regras de cada contrato e os perfis de acesso são definidos pela instituição.")}
<h3>Exemplo 2: eficiência assistencial</h3>
<p>Na farmácia clínica, um agente pode apoiar a avaliação farmacêutica e a checagem da conciliação medicamentosa: comparar a lista de remédios de casa com a prescrição da internação e organizar as discrepâncias, cada uma com a fonte da informação. O farmacêutico avalia, e a equipe médica decide a conduta.</p>
{fig_conciliacao()}
{legenda("Desenho próprio, com um fluxo ilustrativo. O agente organiza a comparação; ele não prescreve nem suspende medicamentos.")}
<h3>Exemplo 3: descompressão da equipe</h3>
<p>O terceiro benefício prometido é devolver tempo à equipe, diminuindo o trabalho administrativo e burocrático. É uma promessa importante, porque o excesso de burocracia pesa no cansaço de quem cuida. E é justamente por ser importante que ela merece ser medida com cuidado, como mostra a próxima parte.</p>
<div class="nota"><strong>Para aprofundar.</strong> A série <a href="../series/ia-agentica-na-empresa.html">IA Agêntica na Empresa</a> trata de arquiteturas, fornecedores e governança de agentes para gestores.</div>
"""),
    ("fa-scale-balanced", "\"Até 30%\": como conferir uma promessa", f"""
<p>Frases como "redução de até 30% do tempo gasto com tarefas administrativas" aparecem com frequência em apresentações de ferramentas de IA para a saúde. A palavra "até" merece atenção: ela pode significar a média, o melhor caso ou o resultado de um único cliente. Eu não encontrei um estudo publicado que sustente esse número específico. Isso não quer dizer que ele seja falso, e sim que ele precisa ser conferido no seu contexto.</p>
<p>Um bom contraponto é um dos poucos ensaios clínicos randomizados sobre o tema, {a(U_RCT, "Ambient AI Scribes in Clinical Practice")}, publicado na NEJM AI em novembro de 2025. Pesquisadores da UCLA sortearam 238 médicos de ambulatório, de 14 especialidades, em três grupos: duas ferramentas de transcrição por IA e um grupo sem ferramenta.</p>
{fig_promessa()}
{legenda("Gráfico próprio com os números do ensaio. A promessa de 30% aparece tracejada porque não tem estudo publicado que eu tenha encontrado.")}
<p>Uma das ferramentas reduziu o tempo de documentação em 9,5% em relação ao grupo controle. A outra, em 1,7%, sem diferença estatística. As duas melhoraram indicadores de esgotamento, mas os autores pedem confirmação em estudos maiores. Imprecisões clinicamente relevantes apareceram "ocasionalmente". E a medida de tempo não incluía o tempo de corrigir o rascunho escrito pela IA, o que pode superestimar o ganho.</p>
<p>Diante de qualquer promessa de ganho, quatro perguntas ajudam:</p>
<ol>
<li><strong>Quem mediu?</strong> O fornecedor, um cliente ou um estudo independente?</li>
<li><strong>Comparado com o quê?</strong> Havia um grupo sem a ferramenta?</li>
<li><strong>Em quantas pessoas e por quanto tempo?</strong> Um piloto de duas semanas não é a rotina de um ano.</li>
<li><strong>O que ficou de fora da conta?</strong> Tempo de revisão, erros corrigidos, treinamento da equipe.</li>
</ol>
"""),
    ("fa-landmark", "O plano brasileiro de IA e o Centro de Transparência Algorítmica", f"""
<p>Confiança não depende só de cada hospital ou empresa. Também depende de o país ter capacidade técnica para avaliar os sistemas de IA que chegam ao mercado. É aqui que entra o {a(U_PBIA, "Plano Brasileiro de Inteligência Artificial 2024-2028")}, chamado IA para o Bem de Todos.</p>
<p>O plano prevê R$ 23,03 bilhões em cinco eixos, valor que depende da programação orçamentária de cada ano. O eixo 5, de apoio ao processo regulatório e à governança da IA, tem R$ 103,25 milhões. Entre as ações desse eixo estão o Observatório Brasileiro de Inteligência Artificial, os Guias para IA Ética e Responsável e o <strong>Centro Nacional de Transparência Algorítmica e IA Confiável</strong>.</p>
{fig_pbia()}
{legenda("Gráfico próprio com os valores previstos no Plano Brasileiro de IA 2024-2028.")}
<p>O que se sabe sobre o centro até agora:</p>
<ul>
<li><strong>Origem:</strong> em janeiro de 2026, segundo a {a(U_CGI, "ata da reunião do CGI.br")}, o Ministério da Ciência, Tecnologia e Inovação ainda estruturava a proposta.</li>
<li><strong>Anúncio:</strong> em agosto de 2026, o governo anunciou R$ 50 milhões do FNDCT para o centro, que será conduzido por pesquisadores da UFMG, segundo a {a(U_EXAME, "Exame")} e a {a(U_AGOV, "Agência Gov")}.</li>
<li><strong>Função:</strong> produzir análises técnicas sobre riscos e falhas de modelos de IA disponíveis no mercado.</li>
<li><strong>Limite:</strong> a função é técnico-científica. Fiscalizar e aplicar sanções continua com as autoridades legalmente responsáveis.</li>
</ul>
<p>Para quem usa IA na saúde, um centro assim pode virar uma referência independente: em vez de depender só da palavra do fornecedor, gestores e profissionais terão análises técnicas sobre como os modelos falham. Esse trabalho conversa diretamente com os temas deste guia: proveniência dos dados, segurança, LGPD e responsabilidade humana.</p>
"""),
    ("fa-shield-halved", "LGPD, segurança e o marco legal", f"""
<p>Dado de saúde é dado pessoal sensível na {a(U_LGPD, "Lei Geral de Proteção de Dados")} (Lei nº 13.709/2018). Isso exige uma base legal específica para o tratamento e cuidados maiores de segurança. Na prática, três atitudes resolvem a maior parte dos riscos do dia a dia:</p>
<ul>
<li><strong>Usar só ambientes aprovados pela instituição.</strong> O que se cola num chat público sai do controle de quem colou.</li>
<li><strong>Acesso mínimo.</strong> Cada pessoa, e cada agente, acessa só os dados de que precisa para a tarefa.</li>
<li><strong>Registro.</strong> Guardar quem acessou o quê, quando e para quê.</li>
</ul>
<p>A LGPD também protege quem é afetado por decisões automatizadas. Pelo art. 20, na redação dada pela {a(U_L13853, "Lei nº 13.853/2019")}, o titular dos dados pode pedir a revisão de decisões tomadas unicamente com base em tratamento automatizado de dados pessoais que afetem seus interesses.</p>
<p>O Brasil ainda discute uma lei específica para IA. O PL 2338/2023, o marco legal da IA, foi aprovado no Senado e está na Câmara. Lá, a urgência foi aprovada em 16/12/2026 por 298 votos a 154, segundo a {a(U_TEC, "TecStudio")}. A votação, marcada para 21/12, foi adiada para fevereiro de 2027 por falta de acordo, principalmente sobre direitos autorais, segundo o {a(U_METRO, "Metrópoles")}.</p>
<div class="nota"><strong>Para aprofundar.</strong> A série <a href="../series/ia-responsavel-pesquisa-clinica.html">IA Responsável na Pesquisa Clínica</a> trata de LGPD, consentimento e comitê de ética em projetos de pesquisa.</div>
"""),
    ("fa-user-check", "Quem responde? Responsabilidade humana", """
<p>A IA sugere. Alguém assina. Essa frase resume o último elo da cadeia. A responsabilidade por uma conduta clínica, uma conta enviada ou um laudo liberado não passa para o software, por mais sofisticado que ele seja.</p>
<p>Supervisão humana só funciona quando é de verdade. Isso quer dizer três coisas: a pessoa que revisa sabe o que procurar, tem tempo para revisar e tem autoridade para recusar a sugestão da IA. Um revisor sobrecarregado, que aprova tudo para dar conta da fila, não é supervisão: é carimbo.</p>
<p>Por isso, todo uso de IA deveria ter um responsável com nome, e não apenas "a equipe" ou "o sistema". Nos exemplos deste guia, o faturista responde pelo ajuste da conta e o farmacêutico, pela avaliação das discrepâncias.</p>
""" + fig_checklist() + "\n" + legenda("Desenho próprio. As seis perguntas resumem a cadeia do valor apresentada na Parte 1.") + """
<div class="nota"><strong>Para usar na prática.</strong> A série <a href="../series/antes-de-assinar.html">Antes de assinar</a> traz checklists para validar uma IA antes de adotá-la na clínica.</div>
"""),
]

RESUMO = f"""
<p>O guia inteiro cabe em sete frases:</p>
<ol>
<li>A IA é uma transformação contínua, e os riscos crescem junto com a adoção.</li>
<li>Comece pelo problema e pela medida de valor, não pela ferramenta.</li>
<li>Modelo avançado com dado ruim entrega lixo trabalhado.</li>
<li>Minerar dados é garimpar: muito cascalho, pouca pepita, e a pepita precisa ser conferida.</li>
<li>Sem proveniência, não há como saber se o dado podia ser usado nem se ele representa seus pacientes.</li>
<li>Agentes só são seguros com regras claras, registro e uma pessoa que aprova.</li>
<li>Promessas de ganho precisam de medida independente, e alguém precisa responder pelo resultado.</li>
</ol>
<h3>Fontes</h3>
<ul>
<li>Stanford HAI, {a(U_INDEX, "AI Index 2025: State of AI in 10 Charts")}.</li>
<li>Sambasivan e colegas, {a(U_CASC, "Everyone wants to do the model work, not the data work: Data Cascades in High-Stakes AI")}, CHI 2021.</li>
<li>Fayyad, Piatetsky-Shapiro e Smyth, {a(U_KDD, "From Data Mining to Knowledge Discovery in Databases")}, AI Magazine 17(3), 1996.</li>
<li>Longpre e colegas, {a(U_PROV, "A large-scale audit of dataset licensing and attribution in AI")}, Nature Machine Intelligence 6, 2024.</li>
<li>Lukac e colegas, {a(U_RCT, "Ambient AI Scribes in Clinical Practice: A Randomized Trial")}, NEJM AI 2(12), 2025.</li>
<li>MCTI, {a(U_PBIA, "Plano Brasileiro de Inteligência Artificial 2024-2028: IA para o Bem de Todos")}.</li>
<li>Agência Gov, {a(U_AGOV, "Brasil avança em infraestrutura própria para inteligência artificial")}, 21/08/2026.</li>
<li>Exame, {a(U_EXAME, "Governo anuncia R$ 2,3 bilhões para infraestrutura de IA e supercomputador no Brasil")}, 20/08/2026.</li>
<li>CGI.br, {a(U_CGI, "ata da reunião de 23/01/2026")}.</li>
<li>{a(U_LGPD, "Lei nº 13.709/2018 (LGPD)")} e {a(U_L13853, "Lei nº 13.853/2019")}, art. 20.</li>
<li>Metrópoles, {a(U_METRO, "Após impasse, Câmara decide adiar votação do marco legal da IA")}, 21/12/2026.</li>
<li>TecStudio, {a(U_TEC, "Câmara vota hoje o Marco Legal da IA")}, 21/12/2026.</li>
</ul>
<p>Os exemplos de glosas, conciliação medicamentosa e alergia em texto livre são ilustrativos e não usam dados de pacientes. Os diagramas e gráficos são desenhos próprios.</p>
"""


def montar_main():
    partes = PARTES + [("fa-list-check", "Resumo e fontes", RESUMO)]
    sumario = "\n".join(
        f'    <a href="#parte-{i}"><i class="fas {ic}" aria-hidden="true"></i>\n'
        f'      <span><span>Parte {i}</span><strong>{ESC(t)}</strong></span></a>'
        for i, (ic, t, _) in enumerate(partes, 1))
    secoes = "\n".join(f"""  <section class="parte" id="parte-{i}">
    <span class="marca" aria-hidden="true">{i:02d}</span>
    <div class="rot">Parte {i}</div>
    <h2>{ESC(t)}</h2>
{corpo.strip()}
    <a class="topo-link" href="#sumario">↑ Voltar ao sumário</a>
  </section>""" for i, (_, t, corpo) in enumerate(partes, 1))
    return f"""<main class="guia" style="--cor:#f59e0b">
  <div class="guia-hero">
    <span class="kicker"><i class="fas fa-gem" aria-hidden="true"></i> Guia · Novidades</span>
    <h1>IA, dados e confiança: <span class="grad">do hype ao valor real</span></h1>
    <p class="sub">A inteligência artificial é uma transformação contínua, mas só gera valor com propósito claro,
    dados confiáveis e responsabilidade humana. Um guia com fluxos, números conferidos e exemplos de saúde.</p>
    <div class="chips">
      <span class="chip"><i class="fas fa-layer-group" aria-hidden="true"></i> 10 partes</span>
      <span class="chip"><i class="fas fa-diagram-project" aria-hidden="true"></i> 9 diagramas e gráficos</span>
      <span class="chip"><i class="fas fa-notes-medical" aria-hidden="true"></i> Exemplos de saúde</span>
      <span class="chip"><i class="fas fa-clock" aria-hidden="true"></i> Leitura de 18 minutos</span>
      <span class="chip"><i class="fas fa-calendar" aria-hidden="true"></i> Publicado em {PUBLICADO}</span>
    </div>
  </div>

  <div class="aviso-fontes">
    <i class="fas fa-circle-info" aria-hidden="true"></i>
    <p><strong>Sobre as fontes.</strong> Texto próprio, base da série IA de confiança. Cada número tem a fonte
    ao lado, e as páginas foram conferidas em 22/12/2026. Os exemplos de saúde são ilustrativos e não usam dados
    de pacientes.</p>
  </div>

  <section id="sumario">
    <div class="sec-titulo"><span class="tag">Sumário</span></div>
    <h2>O caminho do guia</h2>
    <div class="sumario">
{sumario}
    </div>
  </section>

{secoes}

"""


def gerar_og():
    """Imagem de prévia 1200x630 no estilo dos outros guias, com o funil do garimpo à direita."""
    from PIL import Image, ImageDraw, ImageFont
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (11, 17, 32))
    px = img.load()
    for yy in range(H):
        for xx in range(W):
            t = xx / W
            r = int(11 + 50 * (1 - t) * (1 - yy / H) + 40 * t * (yy / H))
            g = int(17 + 28 * (1 - t) * (1 - yy / H))
            b = int(32 + 40 * (1 - t) * (1 - yy / H) + 50 * t * (yy / H))
            px[xx, yy] = (min(r, 255), min(g, 255), min(b, 255))
    d = ImageDraw.Draw(img)
    for i in range(W):
        t = i / W
        cor = (int(245 + (236 - 245) * t), int(158 + (72 - 158) * t), int(11 + (153 - 11) * t))
        d.line([(i, 0), (i, 12)], fill=cor)
        d.line([(i, H - 12), (i, H)], fill=cor)
    x = 64
    d.text((x, 64), "GUIA  •  NOVIDADES", font=ImageFont.truetype(fb, 28), fill=(253, 230, 138))
    d.text((x, 118), "IA, dados", font=ImageFont.truetype(fb, 74), fill=(255, 255, 255))
    d.text((x, 204), "e confiança", font=ImageFont.truetype(fb, 74), fill=(251, 191, 36))
    d.text((x, 298), "do hype ao valor real", font=ImageFont.truetype(fb, 42), fill=(255, 255, 255))
    y = 380
    for linha in ["Propósito, dados confiáveis, LGPD", "e responsabilidade. Exemplos de saúde."]:
        d.text((x, y), linha, font=ImageFont.truetype(fr, 30), fill=(203, 213, 225))
        y += 42
    d.text((x, H - 84), "Serufo  •  serufo.github.io", font=ImageFont.truetype(fb, 30), fill=(253, 230, 138))
    cores = [(120, 113, 108), (168, 162, 158), (59, 130, 246), (139, 92, 246), (236, 72, 153), (16, 185, 129)]
    cx, by = 975, 110
    for i, w in enumerate([340, 290, 240, 195, 150, 110]):
        d.rounded_rectangle([cx - w / 2, by, cx + w / 2, by + 40], radius=12, fill=cores[i])
        by += 52
    d.ellipse([cx - 34, by + 6, cx + 34, by + 74], fill=(251, 191, 36), outline=(180, 83, 9), width=4)
    d.polygon([(cx - 14, by + 32), (cx - 2, by + 20), (cx + 14, by + 24), (cx + 20, by + 40), (cx + 8, by + 54),
               (cx - 10, by + 52)], fill=(253, 230, 138))
    p = os.path.join(BASE, "assets", "og", OG_SLUG + ".jpg")
    img.save(p, quality=84, optimize=True)
    return p


def main():
    modelo = open(MODELO, encoding="utf-8").read()
    ini = modelo.index('<main class="guia"')
    fim = modelo.index('  <a class="voltar" href="./">')
    pag = modelo[:ini] + montar_main() + modelo[fim:]

    velho_tit = "Como construir projetos de IA do zero: um fluxo em 10 passos"
    velho_desc = re.search(r'<meta name="description" content="([^"]*)"', modelo).group(1)
    velho_alt = re.search(r'<meta property="og:image:alt" content="([^"]*)"', modelo).group(1)
    pag = pag.replace(velho_desc, ESC(DESCRICAO, quote=True))
    pag = pag.replace(velho_alt, ESC(OG_ALT, quote=True))
    pag = pag.replace("https://serufo.github.io/assets/og/guia-projetos-ia.jpg", OG_IMG)
    # links de compartilhar (título e endereço codificados)
    pag = pag.replace(quote(velho_tit + " | Serufo"), quote(TITULO + " | Serufo"))
    pag = pag.replace(quote(velho_tit + " | Serufo", safe=""), quote(TITULO + " | Serufo", safe=""))
    pag = pag.replace(velho_tit, TITULO)
    pag = pag.replace("construir-projetos-de-ia-do-zero", SLUG)
    open(PAGINA, "w", encoding="utf-8").write(pag)

    gerar_og()
    print("ok", PAGINA)


if __name__ == "__main__":
    main()
