# -*- coding: utf-8 -*-
"""Gera globin/index.html, o estudo de caso do app GLOBIN.

Uso: python3 gerar_globin.py
O cabeçalho, os temas, o rodapé e os scripts vêm da página inicial, pela
mesma moldura de gerar_portfolio.py. As imagens ficam em globin/img/.
Fontes do texto: artigo completo do CBIS 2018 (Pereira, Serufo Filho,
Cecilio, Reis e Torres), avaliação dos avatares (jul/2018, só números
agregados) e o termo de referência das ilustrações (2018). Nenhum dado de
participante entra na página.
"""
import os
import re

from gerar_portfolio import moldura, CSS_COMUM, SITE

RAIZ = os.path.dirname(os.path.abspath(__file__))

TITULO = "GLOBIN: app em forma de jogo para jovens com doença falciforme | Serufo"
DESCRICAO = ("Estudo de caso do GLOBIN, app com avatar para o autocuidado de jovens com doença "
             "falciforme: o problema, o codesign com 21 jovens, as telas reais e uma demonstração "
             "de como o app funcionava.")

# --------------------------------------------------------------- dados
PEDIDOS = [  # artigo, Tabela 2 e texto (21 jovens)
    ("Lembrete de medicamentos", 95.2, "20 de 21"),
    ("Conversar com outros jovens", 95.2, "20 de 21"),
    ("Falar com a equipe de saúde", 95.2, "20 de 21"),
    ("Apoio para controlar a dor", 90.5, "19 de 21"),
    ("Acompanhar o estado de ânimo", 90.5, "19 de 21"),
    ("Registrar a hidratação", 85.7, "18 de 21"),
    ("Achar serviços de saúde", 85.7, "18 de 21"),
    ("Apoio aos sentimentos", 71.4, "15 de 21"),
]

ETAPAS = [
    ("fa-ear-listen", "2017", "Ouvir", "Um questionário de 34 perguntas, feito por equipe de saúde, educação e linguística, foi aplicado a 21 jovens de 13 a 24 anos no Hemocentro de Belo Horizonte."),
    ("fa-layer-group", "2017", "Decidir", "As respostas viraram a lista de conteúdos e funções, agrupada nos domínios físico, emocional e social do autocuidado."),
    ("fa-file-signature", "2018", "Especificar", "A especificação descreveu 13 seções do app, do cadastro com avatar até a gamificação, e um portal web para a equipe."),
    ("fa-pencil", "2018", "Desenhar", "Esboços a lápis viraram personagens, identidade visual e telas."),
    ("fa-thumbs-up", "jul 2018", "Validar", "Seis jovens avaliaram os avatares e pediram acessórios e mais escolhas de aparência."),
    ("fa-mobile-screen", "ago 2018", "Construir", "App híbrido para Android e iOS, com versão de teste para Android."),
]

LICOES = [
    ("fa-comments", "Ouvir antes de desenhar",
     "O questionário com os jovens definiu o que entrava no app. Nada foi escolhido só pela equipe."),
    ("fa-user-astronaut", "Avatar parecido com quem usa",
     "Todos quiseram um avatar personalizado, e 19 de 21 preferiram um personagem jovem e com traços parecidos com os seus."),
    ("fa-wifi", "Funcionar sem internet",
     "O estudo recomendou o modo off-line, com os dados sincronizados quando a conexão voltasse, pensando em quem não tem internet o tempo todo."),
    ("fa-user-shield", "Dados só com consentimento",
     "Os registros seriam compartilhados com a equipe de saúde apenas com a concordância do jovem."),
    ("fa-ranking-star", "Jogo sem expor ninguém",
     "O ranking mostrava a faixa do grupo em que a pessoa estava e contava só os últimos 7 dias, para manter a disputa saudável."),
]

PERSONAGENS = [
    ("cartaz.webp", "center 45%", "Globin", "O glóbulo vermelho surfista é o avatar do jovem. Dá para trocar cabelo, óculos, camiseta e tênis."),
    ("dialogo.webp", "center 72%", "O guia", "Um personagem em forma de fita de DNA, de bengala, conversa com o jovem em balões de fala."),
    ("esboco-robo-h2o.webp", "center", "O robô", "O robô com a letra H, que nos esboços se chama H2O, aparece no cartaz ao lado do Globin."),
]


# --------------------------------------------------------------- partes
def barras():
    linhas = []
    for nome, pct, frac in PEDIDOS:
        p = f"{pct:.1f}".replace(".", ",")
        linhas.append(
            f'<li><span class="b-nome">{nome}</span>'
            f'<span class="b-trilho" aria-hidden="true"><span class="b-barra" style="--p:{pct}%"></span></span>'
            f'<span class="b-val"><b>{p}%</b> <small>{frac}</small></span></li>')
    return '<ol class="barras" aria-label="O que os 21 jovens pediram no app">' + "".join(linhas) + "</ol>"


def etapas():
    itens = "".join(
        f'<li class="etapa"><div class="etapa-ic"><i class="fas {ic}" aria-hidden="true"></i></div>'
        f'<span class="tag">{quando}</span><h3>{t}</h3><p>{tx}</p></li>'
        for ic, quando, t, tx in ETAPAS)
    return f'<ol class="etapas">{itens}</ol>'


def licoes():
    return '<div class="licoes">' + "".join(
        f'<article class="licao"><div class="pilar-ic"><i class="fas {ic}" aria-hidden="true"></i></div>'
        f'<h3>{t}</h3><p>{tx}</p></article>' for ic, t, tx in LICOES) + "</div>"


def personagens():
    return '<div class="personagens">' + "".join(
        f'<figure class="personagem"><img src="img/{img}" style="object-position:{pos}" alt="{nome}: {tx}" loading="lazy" decoding="async">'
        f'<figcaption><b>{nome}</b>{tx}</figcaption></figure>' for img, pos, nome, tx in PERSONAGENS) + "</div>"


FLUXO_SVG = """
<svg class="fluxo-svg" viewBox="0 0 920 300" role="img" aria-labelledby="fx-t fx-d">
  <title id="fx-t">O ciclo diário do GLOBIN</title>
  <desc id="fx-d">O jovem abre o app, o avatar cumprimenta, ele registra ânimo, água e sintomas, o avatar responde, ele ganha pontos e Gloedas, e no dia seguinte um lembrete o traz de volta.</desc>
  <defs>
    <marker id="fx-seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" class="fx-ponta"/>
    </marker>
  </defs>
  <g class="fx-no"><rect x="10" y="30" width="190" height="70" rx="16"/><text x="105" y="60">1. Abrir o app</text><text x="105" y="82" class="fx-sub">tela inicial e nível</text></g>
  <g class="fx-no"><rect x="250" y="30" width="190" height="70" rx="16"/><text x="345" y="60">2. O guia fala</text><text x="345" y="82" class="fx-sub">balão com o seu nome</text></g>
  <g class="fx-no fx-forte"><rect x="490" y="30" width="190" height="70" rx="16"/><text x="585" y="60">3. Registrar</text><text x="585" y="82" class="fx-sub">ânimo, água, dor</text></g>
  <g class="fx-no"><rect x="720" y="30" width="190" height="70" rx="16"/><text x="815" y="60">4. O avatar responde</text><text x="815" y="82" class="fx-sub">apoio ou orientação</text></g>
  <g class="fx-no"><rect x="720" y="200" width="190" height="70" rx="16"/><text x="815" y="230">5. Pontos e Gloedas</text><text x="815" y="252" class="fx-sub">nível sobe</text></g>
  <g class="fx-no"><rect x="370" y="200" width="250" height="70" rx="16"/><text x="495" y="230">6. Lembrete em 24 h</text><text x="495" y="252" class="fx-sub">"Melhorou?" e metas do dia</text></g>
  <g class="fx-no"><rect x="10" y="200" width="250" height="70" rx="16"/><text x="135" y="230">7. Equipe acompanha</text><text x="135" y="252" class="fx-sub">se o jovem consentir</text></g>
  <path class="fx-linha" d="M200,65 H246" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M440,65 H486" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M680,65 H716" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M815,100 V196" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M720,235 H624" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M495,200 C495,150 105,150 105,104" marker-end="url(#fx-seta)"/>
  <path class="fx-linha fx-trac" d="M370,235 H264" marker-end="url(#fx-seta)"/>
</svg>
"""


PASSOS = [
    ("Abrir o app", "real",
     "A tela inicial mostra o nome do jogador, a barra de progresso, o nível e as Gloedas, as moedas do jogo. "
     "Pelo desenho, os botões de prancheta e de alvo levam ao diário e às metas. Toque em Jogar."),
    ("Escolher o avatar", "real",
     "No cadastro, o jovem escolhe e veste o Globin: cabelo, óculos, camiseta e tênis. As setas trocam o visual. Toque em Escolher."),
    ("Conversar com o guia", "real",
     "O guia cumprimenta pelo apelido e explica cada parte do app em balões. Toque no botão de avançar."),
    ("Como você está hoje?", "recriada",
     "O jovem registra o ânimo com emojis próprios do app. Sentimentos difíceis recebem uma mensagem de apoio."),
    ("Registrar a água", "recriada",
     "A hidratação era uma das metas. Cada copo tocado entra no diário e no gráfico da semana."),
    ("Registrar a dor", "recriada",
     "O jovem marca onde dói e dá uma nota de 0 a 10. O avatar responde conforme a intensidade, e o app pergunta no dia seguinte se melhorou."),
    ("Ganhar recompensas", "recriada",
     "Cada registro vale pontos e Gloedas. O ranking mostra só a faixa do grupo e conta os últimos 7 dias."),
]


def demo():
    lista = "".join(
        f'<li><button type="button" class="pa-item" data-passo="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<span class="pa-n">{i + 1}</span><span class="pa-t">{t}</span>'
        f'<span class="pa-k {k}">{"tela real" if k == "real" else "recriada"}</span></button></li>'
        for i, (t, k, _) in enumerate(PASSOS))
    textos = "".join(
        f'<p class="pa-texto" data-passo="{i}"{"" if i == 0 else " hidden"}>{tx}</p>'
        for i, (_, _, tx) in enumerate(PASSOS))

    emojis = [("alegria", "😄", "Alegria"), ("neutro", "😐", "Neutro"), ("tristeza", "😢", "Tristeza"),
              ("raiva", "😠", "Raiva"), ("medo", "😨", "Medo"), ("dor", "🤕", "Dor")]
    bts_emoji = "".join(
        f'<button type="button" class="ap-emoji" data-humor="{k}" aria-pressed="false"><span aria-hidden="true">{em}</span>{nm}</button>'
        for k, em, nm in emojis)
    copos = "".join(
        f'<button type="button" class="ap-copo" data-copo="{i}" aria-pressed="false" aria-label="Copo {i + 1}">'
        f'<svg viewBox="0 0 40 52" aria-hidden="true"><path class="cp-vidro" d="M5 4 H35 L31 48 H9 Z"/><path class="cp-agua" d="M8 18 H32 L29.6 46 H10.4 Z"/></svg></button>'
        for i in range(8))
    regioes = [("cabeca", "Cabeça", '<circle cx="60" cy="24" r="16"/>'),
               ("peito", "Peito", '<rect x="40" y="44" width="40" height="34" rx="10"/>'),
               ("barriga", "Barriga", '<rect x="42" y="80" width="36" height="30" rx="10"/>'),
               ("braco-e", "Braço direito", '<rect x="18" y="46" width="18" height="62" rx="9"/>'),
               ("braco-d", "Braço esquerdo", '<rect x="84" y="46" width="18" height="62" rx="9"/>'),
               ("perna-e", "Perna direita", '<rect x="42" y="114" width="16" height="78" rx="8"/>'),
               ("perna-d", "Perna esquerda", '<rect x="62" y="114" width="16" height="78" rx="8"/>')]
    corpo = "".join(
        f'<g class="ap-reg" data-reg="{k}" role="button" tabindex="0" aria-pressed="false" aria-label="{nm}">{forma}</g>'
        for k, nm, forma in regioes)

    return f"""
<div class="demo">
  <div class="demo-lado">
    <ol class="passos" aria-label="Passos da jornada">{lista}</ol>
    <div class="pa-caixa" aria-live="polite">{textos}</div>
    <p class="demo-nota"><i class="fas fa-circle-info" aria-hidden="true"></i>Os passos 1 a 3 usam as telas originais. Os passos 4 a 7 são recriações feitas a partir da especificação de 2018, porque a arte final dessas telas não está no acervo. O nome do jogador é um exemplo.</p>
  </div>
  <div class="demo-celular">
    <div class="celular" id="celular">
      <div class="tela" data-passo="0">
        <img src="img/tela-inicial.webp" alt="Tela inicial do GLOBIN: jogador João16, barra 20 de 100, nível 20, 36 Gloedas, o avatar surfando numa hemácia e o botão Jogar" width="540" height="960">
        <button type="button" class="hot" style="left:21%;top:74%;width:34%;height:9%" data-ir="1" aria-label="Jogar"></button>
      </div>
      <div class="tela" data-passo="1" hidden>
        <img src="img/escolha-avatar.webp" alt="Tela Avatar: o Globin de bermuda azul, com botões para cabelo, óculos, camiseta e tênis e o botão Escolher" width="540" height="960" loading="lazy">
        <button type="button" class="hot" style="left:6%;top:47%;width:14%;height:8%" data-visual="-1" aria-label="Visual anterior"></button>
        <button type="button" class="hot" style="left:84%;top:47%;width:14%;height:8%" data-visual="1" aria-label="Próximo visual"></button>
        <button type="button" class="hot" style="left:33%;top:87%;width:38%;height:9%" data-ir="2" aria-label="Escolher este avatar"></button>
        <span class="ap-aviso" id="av-visual" aria-live="polite"></span>
      </div>
      <div class="tela" data-passo="2" hidden>
        <img src="img/dialogo.webp" alt="Diálogo: o guia em forma de DNA diz Oie! Que legal que você está por aqui! João16!" width="540" height="960" loading="lazy">
        <button type="button" class="hot" style="left:63%;top:65%;width:14%;height:8%" data-ir="3" aria-label="Avançar a conversa"></button>
      </div>
      <div class="tela app" data-passo="3" hidden>
        <div class="ap-topo"><b>Diário</b><span class="ap-gloedas"><i class="fas fa-coins" aria-hidden="true"></i><b class="g-val">36</b></span></div>
        <h4 class="ap-tit">Como você está hoje?</h4>
        <div class="ap-emojis">{bts_emoji}</div>
        <div class="ap-fala" id="fala-humor"><span class="ap-bolha">Toque no emoji que mais combina com o seu dia.</span></div>
        <span class="selo">recriada</span>
      </div>
      <div class="tela app" data-passo="4" hidden>
        <div class="ap-topo"><b>Meta: água</b><span class="ap-gloedas"><i class="fas fa-coins" aria-hidden="true"></i><b class="g-val">36</b></span></div>
        <h4 class="ap-tit">Quantos copos de água hoje?</h4>
        <div class="ap-copos">{copos}</div>
        <div class="ap-meta"><span class="ap-meta-trilho"><span class="ap-meta-barra" id="barra-agua"></span></span><b id="txt-agua">0 de 8 copos</b><small>meta de exemplo</small></div>
        <div class="ap-fala"><span class="ap-bolha" id="fala-agua">Cada copo que você tocar entra no seu diário.</span></div>
        <span class="selo">recriada</span>
      </div>
      <div class="tela app" data-passo="5" hidden>
        <div class="ap-topo"><b>Diário: dor</b><span class="ap-gloedas"><i class="fas fa-coins" aria-hidden="true"></i><b class="g-val">36</b></span></div>
        <h4 class="ap-tit">Onde dói?</h4>
        <svg class="ap-corpo" viewBox="0 0 120 196" aria-label="Corpo, toque nas partes que doem">{corpo}</svg>
        <label class="ap-escala"><span>Nota da dor: <b id="nota-dor">0</b> de 10</span><input type="range" min="0" max="10" value="0" id="dor"></label>
        <div class="ap-fala"><span class="ap-bolha" id="fala-dor">Marque onde dói e arraste para dar uma nota.</span></div>
        <span class="selo">recriada</span>
      </div>
      <div class="tela app" data-passo="6" hidden>
        <div class="ap-topo"><b>Recompensas</b><span class="ap-gloedas"><i class="fas fa-coins" aria-hidden="true"></i><b class="g-val">36</b></span></div>
        <h4 class="ap-tit">Sua semana</h4>
        <div class="ap-premio">
          <div><b id="pts-semana">0</b><span>pontos nos últimos 7 dias</span></div>
          <div><b id="nivel">20</b><span>nível</span></div>
        </div>
        <ol class="ap-faixas" aria-label="Faixas do grupo">
          <li data-faixa="4">Faixa 4</li><li data-faixa="3">Faixa 3</li><li data-faixa="2">Faixa 2</li><li data-faixa="1">Faixa 1</li>
        </ol>
        <div class="ap-fala"><span class="ap-bolha" id="fala-premio">Você vê só a sua faixa, nunca os nomes dos outros.</span></div>
        <button type="button" class="ap-recomecar" id="recomecar"><i class="fas fa-rotate-left" aria-hidden="true"></i>Recomeçar</button>
        <span class="selo">recriada</span>
      </div>
      <div class="ap-ganho" id="ganho" aria-hidden="true"></div>
    </div>
    <div class="demo-nav">
      <button type="button" class="btn btn-outline" id="ant" aria-label="Passo anterior"><i class="fas fa-arrow-left" aria-hidden="true"></i></button>
      <span id="contador" aria-live="polite">1 de 7</span>
      <button type="button" class="btn btn-primary" id="prox"><span>Próximo</span><i class="fas fa-arrow-right" aria-hidden="true"></i></button>
    </div>
    <p class="demo-comp"><button type="button" class="btn-compartilhar" data-compartilhar data-url="https://serufo.github.io/globin/#demo" data-titulo="GLOBIN: demonstração do app"><i class="fas fa-share-nodes" aria-hidden="true"></i>Compartilhar a demonstração</button></p>
  </div>
</div>
"""


CORPO = f"""
<section class="pg-hero">
  <div class="container hero-gl">
    <div>
      <span class="badge"><i class="fas fa-gamepad" aria-hidden="true"></i>Estudo de caso · saúde digital · 2017–2018</span>
      <h1>GLOBIN: um app em forma de <span>jogo</span> para jovens com doença falciforme</h1>
      <p class="lead">Um aplicativo com avatar para apoiar o autocuidado de jovens de 13 a 24 anos, desenhado a partir do que eles mesmos pediram: lembretes de remédio, registro da dor e dos sentimentos, controle da água e um personagem parecido com eles.</p>
      <div class="pg-acoes">
        <a class="btn btn-primary" href="#demo"><i class="fas fa-play" aria-hidden="true"></i><span>Ver como funcionava</span></a>
        <a class="btn btn-outline" href="#referencia"><span>Ler a referência</span></a>
      </div>
    </div>
    <figure class="hero-arte"><img src="img/cartaz.webp" alt="Cartaz do GLOBIN: o avatar surfista sobre uma hemácia, o robô H2O e o guia em forma de DNA dentro de uma grande letra G" width="720" height="958"></figure>
  </div>
  <div class="container">
    <div class="numeros">
      <div class="numero"><b>21</b><span>jovens ouvidos no Hemocentro de BH</span></div>
      <div class="numero"><b>100%</b><span>tinham smartphone</span></div>
      <div class="numero"><b>95%</b><span>queriam lembrete de remédios</span></div>
      <div class="numero"><b>100%</b><span>queriam um avatar personalizado</span></div>
    </div>
  </div>
</section>

<section class="pg-secao" id="problema">
  <div class="container duas">
    <div>
      <h2>O problema e o público</h2>
      <p class="sub">A doença falciforme é a condição crônica hereditária mais frequente no Brasil. Em Minas Gerais, nasce uma criança com a doença a cada 1.400 nascidos vivos, segundo o Ministério da Saúde.</p>
      <ul class="lista">
        <li><i class="fas fa-droplet" aria-hidden="true"></i>A doença pede cuidado a vida toda: água, remédios, atenção à dor, à febre e ao cansaço.</li>
        <li><i class="fas fa-person-running" aria-hidden="true"></i>Na juventude, as crises se somam às mudanças da idade, e o jovem passa a cuidar de si sozinho.</li>
        <li><i class="fas fa-mobile-screen-button" aria-hidden="true"></i>Nenhum dos 21 jovens ouvidos tinha usado um app sobre a doença, e quase não havia apps brasileiros para esse público.</li>
      </ul>
    </div>
    <figure class="fig-logo"><img src="img/logo.webp" alt="Logotipo do GLOBIN em letras amarelas sobre fundo vermelho" width="960" height="540" loading="lazy">
      <figcaption>O nome foi aprovado pelos jovens. Lembra "global", glóbulo e hemoglobina.</figcaption></figure>
  </div>
</section>

<section class="pg-secao alt" id="codesign">
  <div class="container">
    <h2>Codesign: os jovens desenharam o app</h2>
    <p class="sub">Antes de qualquer tela, a equipe perguntou aos jovens o que um app deveria fazer por eles. Seis etapas levaram da conversa ao protótipo.</p>
    {etapas()}
    <div class="duas pedidos">
      <div>
        <h3>O que eles pediram</h3>
        <p class="sub">Porcentagem dos 21 jovens que quiseram cada conteúdo no app.</p>
        {barras()}
      </div>
      <div class="cx-avatar">
        <h3>E o avatar?</h3>
        <p>Para conversar com o avatar, 52% preferiram texto, 38% texto e voz e 10% só voz.</p>
        <p>Na avaliação dos personagens, em julho de 2018, quatro dos seis jovens disseram "gostei muito" e dois, "gostei". Eles pediram bolsa, sapato, pulseira, bola, mochila, brinco, escolha da cor da pele, cabelo arrepiado e roupas mais coloridas.</p>
        <p>Itens como cabelo, roupa colorida e bola aparecem no avatar da tela inicial.</p>
      </div>
    </div>
  </div>
</section>

<section class="pg-secao" id="lapis">
  <div class="container">
    <h2>Do lápis à tela</h2>
    <p class="sub">Os personagens nasceram em esboços a lápis e ganharam cor, forma e roupa na arte final.</p>
    <div class="lapis">
      <figure><img src="img/esboco-surfista.webp" alt="Esboço em lápis de cor do personagem surfando numa hemácia, cercado de glóbulos" width="560" height="998" loading="lazy"><figcaption><b>Esboço</b> O surfista sobre a hemácia, em lápis de cor.</figcaption></figure>
      <div class="lapis-seta" aria-hidden="true"><i class="fas fa-arrow-right"></i></div>
      <figure><img src="img/escolha-avatar.webp" alt="Arte final do avatar Globin na tela de escolha" width="540" height="960" loading="lazy"><figcaption><b>Arte final</b> O mesmo personagem na tela de escolha do avatar.</figcaption></figure>
    </div>
    <div class="lapis lapis-3">
      <figure><img src="img/esboco-globin.webp" alt="Esboço a lápis do rosto do Globin, de frente e de perfil" width="420" height="748" loading="lazy"><figcaption><b>Rosto</b> Estudo de frente e de perfil.</figcaption></figure>
      <figure><img src="img/esboco-robo-h2o-frente.webp" alt="Esboço a lápis do robô redondo, de frente" width="640" height="360" loading="lazy"><figcaption><b>Robô H2O</b> De frente, com o visor e as letras H.</figcaption></figure>
      <figure><img src="img/esboco-robo-h2o.webp" alt="Esboço a lápis do robô redondo, de lado, com a letra H" width="640" height="360" loading="lazy"><figcaption><b>Robô H2O</b> De lado. No cartaz, ganha vermelho e azul.</figcaption></figure>
    </div>
    <h3 class="tit-pers">Os personagens</h3>
    {personagens()}
  </div>
</section>

<section class="pg-secao alt" id="demo">
  <div class="container">
    <h2>Como o app funcionava</h2>
    <p class="sub">Siga a jornada de um dia no GLOBIN. Toque nos botões dentro do celular ou use Próximo. As Gloedas sobem a cada registro, como no app.</p>
    {demo()}
    <h3 class="tit-fluxo">O ciclo de cada dia</h3>
    <div class="fluxo">{FLUXO_SVG}</div>
    <p class="fluxo-leg">Sem acessar o app por dois dias, o avatar mandava uma mensagem. Lembretes também avisavam de remédios, consultas e transfusões.</p>
  </div>
</section>

<section class="pg-secao" id="licoes">
  <div class="container">
    <h2>O que este caso ensina</h2>
    <p class="sub">Escolhas de 2017 e 2018 que continuam valendo para qualquer produto digital em saúde, com ou sem IA.</p>
    {licoes()}
  </div>
</section>

<section class="pg-secao alt" id="referencia">
  <div class="container duas">
    <div>
      <h2>Equipe e referência</h2>
      <p>O projeto reuniu a Fundação Hemominas, o NUPAD da Faculdade de Medicina da UFMG e o CEHMOB-MG, a Escola de Enfermagem, o Laboratório Experimental de Tradução da Faculdade de Letras e o Laboratório de Bioestatística da UFMG. O desenvolvimento do app ficou com a SS NET, empresa de Serufo.</p>
      <p>O estudo com os jovens foi aprovado pelos Comitês de Ética em Pesquisa da UFMG e da Fundação Hemominas. Nenhum dado de participante aparece nesta página.</p>
    </div>
    <div class="ref">
      <h3><i class="fas fa-book-open" aria-hidden="true"></i>Artigo</h3>
      <p>Pereira SAS, Serufo Filho JC, Cecilio SG, Reis IA, Torres HC. <b>GLOBIN: conteúdo e funcionalidades para um aplicativo em doença falciforme.</b> Artigo completo. XVI Congresso Brasileiro de Informática em Saúde (CBIS 2018), Fortaleza. Anais, p. 513.</p>
      <p><a class="link" href="https://www.sbis.org.br/biblioteca_virtual/cbis/Anais_CBIS_2018_Artigos_Completos.pdf" target="_blank" rel="noopener">Anais do CBIS 2018 (PDF) <i class="fas fa-arrow-up-right-from-square" aria-hidden="true"></i></a></p>
      <p class="ref-sub">Estudo descritivo e exploratório com 21 jovens de 13 a 24 anos, no Hemocentro de Belo Horizonte, em 2017.</p>
    </div>
  </div>
</section>

<section class="cta-final">
  <div class="container">
    <h2>Quer desenhar uma solução em saúde com quem vai usar?</h2>
    <p>Do questionário ao protótipo, o GLOBIN mostra como ouvir o paciente muda o produto. Posso ajudar no seu projeto.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="../consultoria/"><span>Conversar sobre um projeto</span></a>
      <a class="btn btn-outline" href="../portfolio/"><span>Voltar ao portfólio</span></a>
    </div>
  </div>
</section>
"""


CSS = CSS_COMUM + r"""
.hero-gl{display:grid;grid-template-columns:1.25fr .75fr;gap:40px;align-items:center}
.hero-arte{margin:0;justify-self:center;max-width:340px}
.hero-arte img{width:100%;height:auto;border-radius:24px;box-shadow:var(--shadow-lg);display:block}
.duas{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.lista{list-style:none;padding:0;margin:0;display:grid;gap:14px}
.lista li{display:flex;gap:12px;align-items:flex-start;color:var(--text)}
.lista i{color:var(--secondary);margin-top:4px;width:18px;text-align:center}
.fig-logo{margin:0}
.fig-logo img{width:100%;height:auto;border-radius:var(--radius);box-shadow:var(--shadow);display:block}
.fig-logo figcaption,.lapis figcaption,.personagem figcaption{font-size:.9rem;color:var(--text-muted);margin-top:10px}
.lapis figcaption b,.personagem figcaption b{display:block;color:var(--text);font-size:.95rem}
.etapas{list-style:none;padding:0;margin:0 0 48px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;counter-reset:et}
.etapa{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:20px;position:relative}
.etapa-ic,.pilar-ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:rgba(var(--tint),.12);color:var(--secondary);font-size:1.1rem;margin-bottom:12px}
.etapa h3{font-size:1.1rem;margin:10px 0 6px;color:var(--text)}
.etapa p{font-size:.93rem;color:var(--text-muted);margin:0}
.pedidos h3,.cx-avatar h3{font-size:1.25rem;color:var(--text);margin-bottom:6px}
.barras{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.barras li{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) auto;gap:10px;align-items:center}
.b-nome{font-size:.92rem;color:var(--text)}
.b-trilho{height:12px;border-radius:999px;background:rgba(var(--tint),.12);overflow:hidden}
.b-barra{display:block;height:100%;width:var(--p);border-radius:999px;background:linear-gradient(90deg,#b3121c,#e8452c)}
.b-val{font-size:.9rem;color:var(--text);white-space:nowrap}
.b-val small{color:var(--text-muted)}
.cx-avatar{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:22px}
.cx-avatar p{color:var(--text-muted);font-size:.95rem}
.cx-avatar p+p{margin-top:10px}
.lapis{display:grid;grid-template-columns:1fr auto 1fr;gap:20px;align-items:center;max-width:720px;margin:0 auto 28px}
.lapis figure{margin:0}
.lapis img{width:100%;height:auto;border-radius:var(--radius);box-shadow:var(--shadow);display:block;background:#fff}
.lapis-seta{font-size:1.6rem;color:var(--secondary)}
.lapis-3{grid-template-columns:.7fr 1fr 1fr;max-width:none}
.tit-pers,.tit-fluxo{font-size:1.35rem;color:var(--text);margin:40px 0 16px}
.personagens{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.personagem{margin:0;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:14px;box-shadow:var(--shadow)}
.personagem img{width:100%;height:220px;object-fit:cover;object-position:center 30%;border-radius:12px;display:block;background:#f5e6c8}
.licoes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:16px}
.licao{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:20px;box-shadow:var(--shadow)}
.licao h3{font-size:1.05rem;color:var(--text);margin-bottom:6px}
.licao p{font-size:.93rem;color:var(--text-muted);margin:0}
.ref{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:22px}
.ref h3{font-size:1.1rem;color:var(--text);margin-bottom:10px;display:flex;gap:10px;align-items:center}
.ref h3 i{color:var(--secondary)}
.ref p{color:var(--text)}
.ref-sub{margin-top:10px;color:var(--text-muted)!important;font-size:.92rem}
#referencia .duas>div>p{color:var(--text-muted)}
#referencia .duas>div>p+p{margin-top:12px}
/* demonstração */
.demo{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:40px;align-items:start}
.passos{list-style:none;padding:0;margin:0 0 16px;display:grid;gap:8px}
.pa-item{width:100%;display:flex;align-items:center;gap:12px;padding:10px 14px;min-height:48px;border-radius:12px;border:1px solid var(--border);background:var(--bg);color:var(--text);font:inherit;text-align:left;cursor:pointer;transition:var(--transition)}
.pa-item:hover{border-color:var(--secondary)}
.pa-item[aria-pressed="true"]{border-color:var(--secondary);box-shadow:0 0 0 2px rgba(var(--tint),.25)}
.pa-n{width:28px;height:28px;flex:none;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:.85rem;background:rgba(var(--tint),.12);color:var(--secondary)}
.pa-item[aria-pressed="true"] .pa-n{background:var(--secondary);color:#fff}
.pa-t{flex:1;font-weight:600}
.pa-k{font-size:.72rem;font-weight:600;padding:2px 8px;border-radius:999px;white-space:nowrap}
.pa-k.real{background:rgba(22,163,74,.12);color:#15803d}
.pa-k.recriada{background:rgba(217,119,6,.14);color:#b45309}
[data-theme="dark"] .pa-k.real,[data-theme="terminal"] .pa-k.real{color:#4ade80}
[data-theme="dark"] .pa-k.recriada,[data-theme="terminal"] .pa-k.recriada{color:#fbbf24}
.pa-caixa{background:var(--bg);border:1px solid var(--border);border-left:4px solid var(--secondary);border-radius:12px;padding:16px 18px;min-height:96px}
.pa-texto{margin:0;color:var(--text)}
.demo-nota{margin-top:14px;font-size:.85rem;color:var(--text-muted);display:flex;gap:8px}
.demo-nota i{margin-top:3px;color:var(--secondary)}
.demo-celular{position:sticky;top:calc(var(--header-height) + 16px)}
.celular{position:relative;width:100%;max-width:320px;margin:0 auto;aspect-ratio:9/16;border-radius:36px;border:10px solid #1b1b22;background:#2a0b0b;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.tela{position:absolute;inset:0}
.tela[hidden]{display:none!important}
.tela>img{width:100%;height:100%;object-fit:cover;display:block}
.hot{position:absolute;border:0;background:transparent;border-radius:14px;cursor:pointer;outline-offset:2px}
.hot:hover,.hot:focus-visible{box-shadow:0 0 0 3px rgba(255,236,170,.9),0 0 18px rgba(255,236,170,.6)}
.celular.dica .hot{animation:pisca 1.4s ease-in-out 2}
@keyframes pisca{50%{box-shadow:0 0 0 3px rgba(255,236,170,.95),0 0 22px rgba(255,236,170,.7)}}
.ap-aviso{position:absolute;left:50%;top:40%;transform:translateX(-50%);background:rgba(20,8,30,.85);color:#f8e7a8;font:700 .8rem 'Space Grotesk',sans-serif;padding:6px 12px;border-radius:999px;opacity:0;transition:opacity .3s;pointer-events:none;white-space:nowrap}
.ap-aviso.ver{opacity:1}
.tela.app{background:radial-gradient(ellipse at 30% 0%,#c2261b 0%,#7a0d10 45%,#3a0608 100%);color:#f8e7a8;padding:16px 16px 14px;display:flex;flex-direction:column;gap:10px;font-family:'Space Grotesk',sans-serif}
.ap-topo{display:flex;justify-content:space-between;align-items:center;text-transform:uppercase;letter-spacing:.04em;font-size:.95rem}
.ap-gloedas{display:inline-flex;align-items:center;gap:6px;background:rgba(0,0,0,.25);padding:4px 10px;border-radius:999px;color:#ffd166}
.ap-tit{font-size:1.2rem;line-height:1.2;text-transform:uppercase;margin:4px 0 0;color:#f8e7a8}
.ap-emojis{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.ap-emoji{display:flex;flex-direction:column;align-items:center;gap:2px;padding:8px 4px;border-radius:14px;border:2px solid transparent;background:rgba(255,255,255,.1);color:#f8e7a8;font:600 .75rem 'Space Grotesk',sans-serif;cursor:pointer;min-height:64px}
.ap-emoji span{font-size:1.7rem;line-height:1.1}
.ap-emoji[aria-pressed="true"]{border-color:#ffd166;background:rgba(255,209,102,.18)}
.ap-fala{margin-top:auto;display:flex}
.ap-bolha{background:#f8e7a8;color:#3a0608;border-radius:16px 16px 16px 4px;padding:10px 12px;font-size:.86rem;line-height:1.35;font-weight:600}
.ap-copos{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:4px}
.ap-copo{border:0;background:rgba(255,255,255,.08);border-radius:12px;padding:6px;cursor:pointer;min-height:64px}
.ap-copo svg{width:100%;height:52px}
.cp-vidro{fill:rgba(255,255,255,.12);stroke:#f8e7a8;stroke-width:2.5;stroke-linejoin:round}
.cp-agua{fill:#4f8fe0;opacity:0;transition:opacity .25s}
.ap-copo[aria-pressed="true"] .cp-agua{opacity:1}
.ap-meta{display:grid;gap:4px}
.ap-meta-trilho{height:12px;border-radius:999px;background:rgba(0,0,0,.3);overflow:hidden}
.ap-meta-barra{display:block;height:100%;width:0;background:linear-gradient(90deg,#4f8fe0,#8fc1ff);transition:width .3s}
.ap-meta small{opacity:.75;font-size:.72rem}
.ap-corpo{height:180px;align-self:center}
.ap-reg{cursor:pointer;outline:none}
.ap-reg *{fill:rgba(248,231,168,.25);stroke:#f8e7a8;stroke-width:2;transition:fill .2s}
.ap-reg:hover *,.ap-reg:focus-visible *{fill:rgba(248,231,168,.45)}
.ap-reg[aria-pressed="true"] *{fill:#ff5a3c}
.ap-escala{display:grid;gap:4px;font-size:.85rem}
.ap-escala input{width:100%;accent-color:#ffd166;min-height:28px}
.ap-premio{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ap-premio div{background:rgba(0,0,0,.25);border-radius:14px;padding:10px;text-align:center}
.ap-premio b{display:block;font-size:1.6rem;color:#ffd166}
.ap-premio span{font-size:.72rem;opacity:.85}
.ap-faixas{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.ap-faixas li{padding:6px 10px;border-radius:10px;background:rgba(255,255,255,.08);font-size:.8rem;text-align:center}
.ap-faixas li.sua{background:#ffd166;color:#3a0608;font-weight:700}
.ap-recomecar{align-self:center;border:1px solid #f8e7a8;background:transparent;color:#f8e7a8;border-radius:999px;padding:6px 14px;font:600 .8rem 'Space Grotesk',sans-serif;cursor:pointer;display:inline-flex;gap:6px;align-items:center;min-height:36px}
.selo{position:absolute;top:12px;right:-30px;transform:rotate(35deg);background:#d97706;color:#fff;font:700 .62rem 'Space Grotesk',sans-serif;text-transform:uppercase;letter-spacing:.08em;padding:3px 34px;pointer-events:none}
.tela.app .ap-topo{padding-right:34px}
.tela.app .ap-tit,[data-theme] .tela.app .ap-tit{color:#f8e7a8;text-shadow:none}
.tela.app b{color:inherit}
.ap-ganho{position:absolute;left:50%;top:46%;transform:translate(-50%,0);font:700 1.1rem 'Space Grotesk',sans-serif;color:#ffd166;text-shadow:0 2px 6px rgba(0,0,0,.6);opacity:0;pointer-events:none}
.ap-ganho.voa{animation:voa 1.1s ease-out}
@keyframes voa{0%{opacity:0;transform:translate(-50%,10px)}20%{opacity:1}100%{opacity:0;transform:translate(-50%,-40px)}}
.demo-nav{display:flex;justify-content:center;align-items:center;gap:14px;margin-top:16px}
.demo-nav .btn{min-height:44px}

.demo-comp{text-align:center;margin-top:14px}
#contador{font-weight:600;color:var(--text-muted);min-width:56px;text-align:center}
.fluxo{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:16px;overflow-x:auto}
.fluxo-svg{width:100%;min-width:640px;height:auto;display:block}
.fx-no rect{fill:var(--bg-card);stroke:var(--border);stroke-width:2}
.fx-forte rect{stroke:var(--secondary);stroke-width:3}
.fx-no text{text-anchor:middle;font:700 16px 'Space Grotesk',sans-serif;fill:var(--text)}
.fx-no text.fx-sub{font:500 13px 'Inter',sans-serif;fill:var(--text-muted)}
.fx-linha{fill:none;stroke:var(--secondary);stroke-width:2.5}
.fx-trac{stroke-dasharray:6 5}
.fx-ponta{fill:var(--secondary)}
.fluxo-leg{margin-top:12px;color:var(--text-muted);font-size:.92rem}
@media (prefers-reduced-motion:reduce){.ap-ganho.voa,.celular.dica .hot{animation:none}.b-barra,.ap-meta-barra{transition:none}}
@media (max-width:960px){.hero-gl,.duas,.demo{grid-template-columns:minmax(0,1fr)}.hero-arte{max-width:300px}.etapas{grid-template-columns:repeat(2,1fr)}.demo-celular{position:static;order:-1}.demo-lado{order:1}}
@media (max-width:640px){.etapas,.personagens{grid-template-columns:1fr}.lapis{grid-template-columns:1fr;max-width:360px}.lapis-seta{transform:rotate(90deg);justify-self:center}.lapis-3{grid-template-columns:1fr 1fr}.lapis-3 figure:first-child{grid-column:1/-1;max-width:220px;justify-self:center}.barras li{grid-template-columns:1fr auto}.b-trilho{grid-column:1/-1;grid-row:2}.celular{max-width:290px}}
"""


JS = r"""
(function(){
  const cel=document.getElementById('celular'); if(!cel) return;
  const telas=[...cel.querySelectorAll('.tela')];
  const itens=[...document.querySelectorAll('.pa-item')];
  const textos=[...document.querySelectorAll('.pa-texto')];
  const ant=document.getElementById('ant'), prox=document.getElementById('prox'), cont=document.getElementById('contador');
  const ganho=document.getElementById('ganho');
  const total=telas.length;
  let atual=0, gloedas=36, pontos=0, feitos=new Set();

  function mostrarGloedas(){ cel.querySelectorAll('.g-val').forEach(function(el){el.textContent=gloedas;}); }
  function ganhar(chave,qt){
    if(feitos.has(chave)) return; feitos.add(chave);
    gloedas+=qt; pontos+=qt*5; mostrarGloedas();
    ganho.textContent='+'+qt+' Gloedas'; ganho.classList.remove('voa'); void ganho.offsetWidth; ganho.classList.add('voa');
  }
  function ir(n){
    atual=Math.max(0,Math.min(total-1,n));
    telas.forEach(function(t,i){t.hidden=i!==atual;});
    itens.forEach(function(b,i){b.setAttribute('aria-pressed',i===atual?'true':'false');});
    textos.forEach(function(p,i){p.hidden=i!==atual;});
    cont.textContent=(atual+1)+' de '+total;
    ant.disabled=atual===0;
    prox.querySelector('span').textContent=atual===total-1?'Recomeçar':'Próximo';
    if(atual===total-1) premio();
  }
  ant.addEventListener('click',function(){ir(atual-1);});
  prox.addEventListener('click',function(){ if(atual===total-1){recomecar();} else ir(atual+1); });
  itens.forEach(function(b){b.addEventListener('click',function(){ir(+b.dataset.passo);});});
  cel.querySelectorAll('[data-ir]').forEach(function(b){b.addEventListener('click',function(){ if(b.dataset.ir==='2') ganhar('avatar',2); ir(+b.dataset.ir);});});

  // telas reais: dica dos botões ao abrir
  setTimeout(function(){cel.classList.add('dica');},600);

  // avatar: setas
  let visual=1; const av=document.getElementById('av-visual');
  cel.querySelectorAll('[data-visual]').forEach(function(b){b.addEventListener('click',function(){
    visual=((visual-1+(+b.dataset.visual)+4)%4)+1; av.textContent='Visual '+visual+' de 4';
    av.classList.add('ver'); clearTimeout(av._t); av._t=setTimeout(function(){av.classList.remove('ver');},1200);
  });});

  // humor
  const falasHumor={alegria:'Que bom! Guardei no seu diário. Bora manter o ritmo hoje?',neutro:'Anotado. Dias normais também contam no diário.',
    tristeza:'Sinto muito que hoje esteja pesado. Seu registro fica no diário, e você pode mandar uma mensagem para a equipe.',
    raiva:'Tudo bem sentir raiva. Respira fundo comigo. Se quiser, conte para a equipe o que aconteceu.',
    medo:'Medo é difícil. Você tem com quem contar: a equipe de saúde pode ajudar.',
    dor:'Vamos registrar essa dor no diário. No passo de dor você conta onde e quanto dói.'};
  const fh=document.getElementById('fala-humor').firstElementChild;
  cel.querySelectorAll('.ap-emoji').forEach(function(b){b.addEventListener('click',function(){
    cel.querySelectorAll('.ap-emoji').forEach(function(x){x.setAttribute('aria-pressed','false');});
    b.setAttribute('aria-pressed','true'); fh.textContent=falasHumor[b.dataset.humor]; ganhar('humor',3);
  });});

  // água
  const copos=[...cel.querySelectorAll('.ap-copo')], barra=document.getElementById('barra-agua'), txt=document.getElementById('txt-agua'), fa=document.getElementById('fala-agua');
  function agua(){
    const n=copos.filter(function(c){return c.getAttribute('aria-pressed')==='true';}).length;
    barra.style.width=(n/8*100)+'%'; txt.textContent=n+' de 8 copos';
    fa.textContent=n===0?'Cada copo que você tocar entra no seu diário.':n<4?'Boa! Continua que a meta está chegando.':n<8?'Mais da metade! Seu corpo agradece.':'Meta do dia cumprida! Você ganhou um bônus.';
    if(n>=1) ganhar('agua',2); if(n>=8) ganhar('agua-meta',5);
  }
  copos.forEach(function(c){c.addEventListener('click',function(){
    const i=+c.dataset.copo, cheio=c.getAttribute('aria-pressed')==='true';
    const alvo=cheio?i:i+1; copos.forEach(function(x,j){x.setAttribute('aria-pressed',j<alvo?'true':'false');}); agua();
  });});

  // dor
  const regs=[...cel.querySelectorAll('.ap-reg')], dor=document.getElementById('dor'), nota=document.getElementById('nota-dor'), fd=document.getElementById('fala-dor');
  function falaDor(){
    const v=+dor.value, partes=regs.filter(function(r){return r.getAttribute('aria-pressed')==='true';}).length;
    nota.textContent=v;
    if(v===0&&!partes){fd.textContent='Marque onde dói e arraste para dar uma nota.';return;}
    if(v===0){fd.textContent='Agora arraste para dar uma nota de 0 a 10.';return;}
    fd.textContent=v<=3?'Anotei. Amanhã eu pergunto como você está.':v<=6?'Anotei. Lembre do plano que a sua equipe combinou com você, e amanhã eu pergunto se melhorou.':'Dor forte merece atenção. Procure o serviço de saúde que acompanha você. Amanhã eu pergunto se melhorou.';
    ganhar('dor',3);
  }
  regs.forEach(function(r){
    function alterna(){r.setAttribute('aria-pressed',r.getAttribute('aria-pressed')==='true'?'false':'true');falaDor();}
    r.addEventListener('click',alterna);
    r.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();alterna();}});
  });
  dor.addEventListener('input',falaDor);

  // recompensas
  function premio(){
    document.getElementById('pts-semana').textContent=pontos;
    document.getElementById('nivel').textContent=20+Math.floor(pontos/40);
    const faixa=pontos>=60?1:pontos>=35?2:pontos>=10?3:4;
    cel.querySelectorAll('.ap-faixas li').forEach(function(li){li.classList.toggle('sua',+li.dataset.faixa===faixa); li.textContent='Faixa '+li.dataset.faixa+(+li.dataset.faixa===faixa?': você está aqui':'');});
    document.getElementById('fala-premio').textContent=pontos?'Você fez '+feitos.size+' registros nesta jornada. Você vê só a sua faixa, nunca os nomes dos outros.':'Volte aos passos e faça registros para ganhar pontos. Você vê só a sua faixa, nunca os nomes dos outros.';
  }
  function recomecar(){
    gloedas=36; pontos=0; feitos=new Set(); mostrarGloedas();
    cel.querySelectorAll('[aria-pressed="true"]').forEach(function(x){x.setAttribute('aria-pressed','false');});
    dor.value=0; falaDor(); agua(); fh.textContent='Toque no emoji que mais combina com o seu dia.'; ir(0);
  }
  document.getElementById('recomecar').addEventListener('click',recomecar);
  ir(0);
})();
"""


def main():
    pagina = moldura(TITULO, DESCRICAO, "globin/", "portfolio", CORPO, CSS, JS)
    og = f"{SITE}/assets/og/globin.jpg"
    pagina = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og, pagina, count=1)
    pagina = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + og, pagina, count=1)
    alt = "GLOBIN, app em forma de jogo para jovens com doença falciforme: duas telas do app e o convite para a demonstração"
    pagina = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + alt, pagina, count=1)
    pagina = re.sub(r'(<meta name="twitter:image:alt" content=")[^"]*', lambda m: m.group(1) + alt, pagina, count=1)
    pagina = pagina.replace("</body>", '<script src="/assets/compartilhar.js" defer></script>\n</body>', 1) if "</body>" in pagina else pagina + '<script src="/assets/compartilhar.js" defer></script>\n'
    os.makedirs(os.path.join(RAIZ, "globin"), exist_ok=True)
    with open(os.path.join(RAIZ, "globin", "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina)
    print("globin/index.html ok")


if __name__ == "__main__":
    main()
