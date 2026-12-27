# -*- coding: utf-8 -*-
"""Gera avatares-inteligentes/index.html: o trabalho "Avatares inteligentes para
comunicação e engajamento de pacientes ao tratamento em saúde", apresentado na
2ª Jornada de Saúde Digital da SBIS (outubro de 2025).

Uso: python3 gerar_avatares.py
Moldura (cabeçalho, temas, rodapé e scripts) de gerar_portfolio.py, como no GLOBIN.
Fontes do texto: os slides "Avatar de Atendimento em Saúde Digital: Segurança
Clínica, Engajamento e Humanização" (Serufo Filho e Romero Soares de Lima, out/2025)
e o resumo "Agentes de IA com Avatares Realistas para Comunicação e Treinamento
Responsável em Saúde" (III Simpósio do CI-IA Saúde da UFMG, 25/09/2025).
Ficam de fora as projeções de mercado e de economia dos slides, que não trazem fonte,
e as imagens de banco de imagens. Nenhum dado de paciente entra na página.
O vídeo fica em avatares-inteligentes/img/ (comprimido para cerca de 2,3 MB).
"""
import os
import re

from gerar_portfolio import moldura, CSS_COMUM, SITE

RAIZ = os.path.dirname(os.path.abspath(__file__))
PASTA = "avatares-inteligentes"

TITULO = "Avatares inteligentes para comunicação e engajamento de pacientes | Serufo"
DESCRICAO = ("Trabalho apresentado na 2ª Jornada de Saúde Digital da SBIS (out/2025): um avatar de "
             "atendimento que conversa por texto, voz e imagem e só responde com informação clínica "
             "válida, unindo LLM, RAG e checagem da validade de cada documento.")

PROBLEMAS = [
    ("fa-triangle-exclamation", "Risco clínico",
     "Chatbots só com modelo de linguagem podem “alucinar”, ou seja, gerar informação incorreta. Na saúde, isso pode custar vidas."),
    ("fa-people-line", "Sobrecarga",
     "Serviços presenciais com filas longas e profissionais esgotados."),
    ("fa-snowflake", "Desumanização",
     "Tecnologia fria e impessoal afasta o paciente e reduz a adesão ao tratamento."),
]

PILARES = [
    ("fa-layer-group", "Multimodal", "Combina texto, áudio e imagem, como as pessoas de fato se comunicam."),
    ("fa-face-smile", "Humanizado", "Design empático, com fala e movimento do avatar sincronizados."),
    ("fa-shield-halved", "Seguro", "Respostas ancoradas nos documentos do paciente, com acesso controlado a dados sensíveis."),
]

COMPARACAO = [  # matriz dos slides
    ("Risco de alucinação", "Alto: o texto é gerado livremente", "Bem menor: a resposta se apoia em documentos"),
    ("Acesso a dados do paciente", "Risco de vazamento", "Acesso seguro e controlado, com busca criptografada"),
    ("De onde vem a resposta", "Conhecimento genérico do treinamento", "Dados específicos do paciente, com contexto"),
]

APLICACOES = [
    ("fa-comment-medical", "Comunicação com o paciente",
     "Informações sobre a condição de saúde, instruções após cirurgia e lembretes de remédio, de forma mais acolhedora "
     "e vencendo barreiras de idioma e de letramento."),
    ("fa-video", "Telessaúde",
     "Uma interface mais acolhedora para triagem inicial e acompanhamento a distância."),
    ("fa-user-graduate", "Treinamento de profissionais",
     "Simulações clínicas com pacientes virtuais de perfis diversos, para praticar comunicação e diagnóstico sem risco para pacientes reais."),
    ("fa-photo-film", "Vídeos educativos",
     "Roteiros em texto viram vídeo com o avatar, o que agiliza materiais sobre protocolos, terapias e saúde pública."),
]

CUIDADOS = [
    ("fa-user-lock", "Privacidade", "Dados usados para gerar ou personalizar avatares e vídeos seguem a LGPD."),
    ("fa-scale-balanced", "Viés", "Avatares diversos, para não repetir estereótipos na criação ou na escolha do personagem."),
    ("fa-eye", "Transparência", "O paciente precisa saber que conversa com uma IA, e não com uma pessoa."),
    ("fa-file-signature", "Consentimento", "Consentimento informado quando se aplica, inclusive para clonar a imagem de alguém."),
    ("fa-plug", "Integração", "Encaixar o avatar nos sistemas que já existem e conquistar a aceitação de pacientes e equipes."),
]

INDICADORES = [
    "Adesão ao tratamento, pela clareza e pela conversa mais humana",
    "Uso de documentos válidos nas respostas, perto de 100%",
    "Menos erros e litígios por informação desatualizada",
    "Resolução no primeiro contato e menos idas ao serviço presencial",
]


def cartoes(itens, classe):
    return f'<div class="{classe}">' + "".join(
        f'<article class="cartao"><div class="pilar-ic"><i class="fas {ic}" aria-hidden="true"></i></div>'
        f'<h3>{t}</h3><p>{tx}</p></article>' for ic, t, tx in itens) + "</div>"


def tabela():
    linhas = "".join(
        f'<tr><th scope="row">{c}</th><td>{a}</td><td class="bom">{b}</td></tr>' for c, a, b in COMPARACAO)
    return ('<div class="tab-rolagem"><table class="comparacao"><caption>Chatbot só com LLM e avatar com LLM e RAG</caption>'
            '<thead><tr><th scope="col">Característica</th><th scope="col">Chatbot só com LLM</th>'
            f'<th scope="col">Avatar com LLM e RAG</th></tr></thead><tbody>{linhas}</tbody></table></div>')


FLUXO_SVG = """
<svg class="fluxo-svg" viewBox="0 0 960 340" role="img" aria-labelledby="fx-t fx-d">
  <title id="fx-t">Como o avatar decide o que responder</title>
  <desc id="fx-d">O paciente pergunta por texto ou voz. O sistema busca os documentos do paciente e prioriza os mais recentes e relevantes. Em seguida confere a validade de cada documento. Se o documento está válido, o modelo de linguagem responde com base nele. Se está vencido, o avatar avisa e orienta a procurar o médico. Nos dois casos, o avatar responde com voz, rosto e texto.</desc>
  <defs>
    <marker id="fx-seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" class="fx-ponta"/>
    </marker>
  </defs>
  <g class="fx-no"><rect x="10" y="125" width="170" height="90" rx="16"/><text x="95" y="160">1. Pergunta</text><text x="95" y="182" class="fx-sub">texto ou voz</text></g>
  <g class="fx-no"><rect x="215" y="125" width="180" height="90" rx="16"/><text x="305" y="160">2. Busca (RAG)</text><text x="305" y="182" class="fx-sub">documentos do paciente</text><text x="305" y="200" class="fx-sub">recentes primeiro</text></g>
  <g class="fx-no fx-forte"><rect x="430" y="125" width="170" height="90" rx="16"/><text x="515" y="160">3. Validade</text><text x="515" y="182" class="fx-sub">início e expiração</text><text x="515" y="200" class="fx-sub">do documento</text></g>
  <g class="fx-no fx-ok"><rect x="640" y="20" width="170" height="90" rx="16"/><text x="725" y="55">4a. Válido</text><text x="725" y="77" class="fx-sub">o LLM responde</text><text x="725" y="95" class="fx-sub">com base nele</text></g>
  <g class="fx-no fx-alerta"><rect x="640" y="230" width="170" height="90" rx="16"/><text x="725" y="265">4b. Vencido</text><text x="725" y="287" class="fx-sub">alerta e orienta</text><text x="725" y="305" class="fx-sub">procurar o médico</text></g>
  <g class="fx-no"><rect x="840" y="125" width="110" height="90" rx="16"/><text x="895" y="160">5. Avatar</text><text x="895" y="182" class="fx-sub">voz, rosto</text><text x="895" y="200" class="fx-sub">e texto</text></g>
  <path class="fx-linha" d="M180,170 H211" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M395,170 H426" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M600,155 C620,155 615,65 636,65" marker-end="url(#fx-seta)"/>
  <path class="fx-linha fx-trac" d="M600,185 C620,185 615,275 636,275" marker-end="url(#fx-seta)"/>
  <path class="fx-linha" d="M810,65 C830,65 830,150 836,155" marker-end="url(#fx-seta)"/>
  <path class="fx-linha fx-trac" d="M810,275 C830,275 830,190 836,185" marker-end="url(#fx-seta)"/>
</svg>
"""

FLUXO_VERTICAL = """
<svg class="fluxo-svg fluxo-v" viewBox="0 0 360 560" role="img" aria-labelledby="fv-t">
  <title id="fv-t">Como o avatar decide o que responder: pergunta, busca nos documentos, checagem da validade, resposta com base no documento válido ou alerta se vencido, e o avatar responde.</title>
  <defs>
    <marker id="fv-seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" class="fx-ponta"/>
    </marker>
  </defs>
  <g class="fx-no"><rect x="70" y="10" width="220" height="70" rx="16"/><text x="180" y="40">1. Pergunta</text><text x="180" y="62" class="fx-sub">texto ou voz</text></g>
  <g class="fx-no"><rect x="70" y="115" width="220" height="70" rx="16"/><text x="180" y="145">2. Busca (RAG)</text><text x="180" y="167" class="fx-sub">documentos, recentes primeiro</text></g>
  <g class="fx-no fx-forte"><rect x="70" y="220" width="220" height="70" rx="16"/><text x="180" y="250">3. Validade</text><text x="180" y="272" class="fx-sub">início e expiração</text></g>
  <g class="fx-no fx-ok"><rect x="10" y="335" width="160" height="80" rx="16"/><text x="90" y="365">4a. Válido</text><text x="90" y="387" class="fx-sub">o LLM responde</text><text x="90" y="404" class="fx-sub">com base nele</text></g>
  <g class="fx-no fx-alerta"><rect x="190" y="335" width="160" height="80" rx="16"/><text x="270" y="365">4b. Vencido</text><text x="270" y="387" class="fx-sub">alerta e orienta</text><text x="270" y="404" class="fx-sub">procurar o médico</text></g>
  <g class="fx-no"><rect x="70" y="470" width="220" height="70" rx="16"/><text x="180" y="500">5. Avatar</text><text x="180" y="522" class="fx-sub">voz, rosto e texto</text></g>
  <path class="fx-linha" d="M180,80 V111" marker-end="url(#fv-seta)"/>
  <path class="fx-linha" d="M180,185 V216" marker-end="url(#fv-seta)"/>
  <path class="fx-linha" d="M150,290 C150,310 90,310 90,331" marker-end="url(#fv-seta)"/>
  <path class="fx-linha fx-trac" d="M210,290 C210,310 270,310 270,331" marker-end="url(#fv-seta)"/>
  <path class="fx-linha" d="M90,415 C90,440 150,445 150,466" marker-end="url(#fv-seta)"/>
  <path class="fx-linha fx-trac" d="M270,415 C270,440 210,445 210,466" marker-end="url(#fv-seta)"/>
</svg>
"""

SIMULADOR = """
<div class="sim">
  <div class="sim-controle" role="group" aria-label="Situação da receita no prontuário">
    <span class="sim-rot">A receita no prontuário está:</span>
    <button type="button" class="sim-bt" data-caso="valida" aria-pressed="false"><i class="fas fa-circle-check" aria-hidden="true"></i>Em vigor</button>
    <button type="button" class="sim-bt" data-caso="vencida" aria-pressed="true"><i class="fas fa-clock" aria-hidden="true"></i>Vencida há 15 dias</button>
  </div>
  <div class="sim-grade">
    <div class="sim-chat" aria-live="polite">
      <p class="sim-msg pac"><b>Paciente</b>Quais medicamentos devo tomar hoje?</p>
      <p class="sim-msg ava" id="sim-resp"><b>Avatar</b><span></span></p>
    </div>
    <ol class="sim-passos">
      <li><b>Recupera</b> a receita mais recente do paciente.</li>
      <li id="sim-p2"><b>Confere a validade:</b> <span></span></li>
      <li id="sim-p3"><b>Responde:</b> <span></span></li>
    </ol>
  </div>
  <p class="sim-nota"><i class="fas fa-circle-info" aria-hidden="true"></i>Cenário dos slides do trabalho, em versão simplificada. A resposta para a receita em vigor é um exemplo meu.</p>
</div>
"""

CORPO = f"""
<section class="pg-hero">
  <div class="container hero-av">
    <div>
      <span class="badge"><i class="fas fa-user-doctor" aria-hidden="true"></i>2ª Jornada de Saúde Digital da SBIS · outubro de 2025</span>
      <h1>Avatares inteligentes para comunicação e <span>engajamento de pacientes</span> ao tratamento em saúde</h1>
      <p class="lead">Um avatar de atendimento que conversa com o paciente por texto, voz e imagem e só responde com informação clínica válida. A proposta junta um modelo de linguagem (LLM), a busca nos documentos do paciente (RAG) e a checagem da data de validade de cada documento.</p>
      <div class="pg-acoes">
        <a class="btn btn-primary" href="#video"><i class="fas fa-play" aria-hidden="true"></i><span>Ver o vídeo</span></a>
        <a class="btn btn-outline" href="#resumo"><span>Ler o resumo</span></a>
      </div>
    </div>
    <figure class="hero-arte"><img src="img/avatar-poster.webp" alt="Quadro do vídeo: avatar de uma médica de jaleco e estetoscópio num consultório" width="848" height="480"></figure>
  </div>
</section>

<section class="pg-secao" id="resumo">
  <div class="container">
    <h2>Resumo</h2>
    <div class="resumo">
      <p><b>Objetivo.</b> Propor um avatar de atendimento em saúde digital que una segurança clínica, engajamento e humanização, para melhorar a comunicação com o paciente e a adesão ao tratamento.</p>
      <p><b>Problema.</b> Imagine receber um tratamento baseado numa receita vencida. Os autores apontam três problemas ao mesmo tempo: chatbots que inventam informação, serviços sobrecarregados e tecnologia fria que afasta o paciente. Os slides citam notícia do Conselho Federal de Farmácia, de abril de 2025, segundo a qual os processos por erro médico cresceram 506% em um ano no Brasil.</p>
      <p><b>Proposta.</b> Um avatar multimodal que conversa de forma natural graças a um LLM, mas que ancora cada resposta nos documentos do paciente por RAG, com reranking para priorizar o que é mais recente e relevante. O acesso aos dados é criptografado e controlado, em linha com a LGPD.</p>
      <p><b>Diferencial.</b> A gestão da temporalidade documental: cada documento clínico tem data de início e de expiração, e o sistema confere a validade antes de responder. Se a informação venceu, o avatar avisa e orienta o paciente a buscar atualização com o médico. Assim, o avatar funciona como uma barreira de segurança automática, que evita o erro antes que ele aconteça.</p>
      <p><b>Conclusão.</b> Avatares com IA podem tornar o atendimento mais acessível e acolhedor e apoiar a formação de profissionais. O uso seguro depende de privacidade, cuidado com vieses, transparência sobre a natureza da interação, consentimento, regulamentação e diálogo entre áreas.</p>
    </div>
  </div>
</section>

<section class="pg-secao alt" id="problema">
  <div class="container">
    <h2>O problema triplo</h2>
    <p class="sub">A tecnologia precisa ser, ao mesmo tempo, responsável, segura, eficiente e humana.</p>
    {cartoes(PROBLEMAS, "cartoes tres")}
    <h3 class="tit-sec">A resposta: três pilares</h3>
    {cartoes(PILARES, "cartoes tres")}
  </div>
</section>

<section class="pg-secao" id="como">
  <div class="container">
    <h2>Como o avatar decide o que responder</h2>
    <p class="sub">O modelo de linguagem cuida da conversa. Quem decide o conteúdo são os documentos do paciente, e só os que ainda estão válidos.</p>
    <div class="fluxo">{FLUXO_SVG}{FLUXO_VERTICAL}</div>
    <h3 class="tit-sec">Experimente o cenário da receita</h3>
    {SIMULADOR}
    <h3 class="tit-sec">Por que não um chatbot comum</h3>
    {tabela()}
  </div>
</section>

<section class="pg-secao alt" id="video">
  <div class="container">
    <h2>O avatar em vídeo</h2>
    <p class="sub">Demonstração em vídeo de um avatar gerado por IA, com 1 minuto e 50 segundos.</p>
    <figure class="video">
      <video controls preload="metadata" playsinline poster="img/avatar-poster.webp" width="848" height="480">
        <source src="img/avatar-video.mp4" type="video/mp4">
        Seu navegador não toca vídeos. <a href="img/avatar-video.mp4">Baixe o vídeo</a>.
      </video>
    </figure>
  </div>
</section>

<section class="pg-secao" id="aplicacoes">
  <div class="container">
    <h2>Onde o avatar pode ajudar</h2>
    <p class="sub">Aplicações descritas no resumo que deu origem ao trabalho, apresentado no III Simpósio do CI-IA Saúde da UFMG.</p>
    {cartoes(APLICACOES, "cartoes quatro")}
    <div class="duas">
      <div>
        <h3 class="tit-sec">Cuidados para usar com responsabilidade</h3>
        <ul class="lista">{"".join(f'<li><i class="fas {ic}" aria-hidden="true"></i><span><b>{t}.</b> {tx}</span></li>' for ic, t, tx in CUIDADOS)}</ul>
      </div>
      <div class="cx">
        <h3>O que a proposta quer medir</h3>
        <ul class="lista lista-simples">{"".join(f'<li><i class="fas fa-chart-line" aria-hidden="true"></i><span>{tx}</span></li>' for tx in INDICADORES)}</ul>
        <p class="cx-nota">Metas propostas nos slides, ainda não medidas em estudo publicado.</p>
      </div>
    </div>
  </div>
</section>

<section class="pg-secao alt" id="referencia">
  <div class="container duas">
    <div>
      <h2>Autores e referência</h2>
      <p>José Carlos Serufo Filho e Luciano Romero Soares de Lima, em residência pós-doutoral no Departamento de Ciência da Computação da UFMG e pesquisadores do CI-IA Saúde, o Centro de Inovação em IA para a Saúde da UFMG.</p>
      <p>A submissão se inscreveu nos temas justiça algorítmica, transparência e explicabilidade de sistemas de IA, responsabilidade de modelos e plataformas digitais, desigualdade em decisões automatizadas, direitos digitais e governança ética de dados.</p>
    </div>
    <div class="ref">
      <h3><i class="fas fa-person-chalkboard" aria-hidden="true"></i>Apresentação</h3>
      <p>Serufo Filho JC, Romero Soares de Lima L. <b>Avatares inteligentes para comunicação e engajamento de pacientes ao tratamento em saúde.</b> 2ª Jornada de Saúde Digital da Sociedade Brasileira de Informática em Saúde (SBIS), outubro de 2025.</p>
      <p class="ref-sub">Slides: “Avatar de Atendimento em Saúde Digital: Segurança Clínica, Engajamento e Humanização”.</p>
      <h3 class="ref-2"><i class="fas fa-seedling" aria-hidden="true"></i>Origem</h3>
      <p>Serufo Filho JC. <b>Agentes de IA com avatares realistas para comunicação e treinamento responsável em saúde.</b> Resumo. III Simpósio do CI-IA Saúde da UFMG, Belo Horizonte, 25 de setembro de 2025.</p>
    </div>
  </div>
</section>

<section class="cta-final">
  <div class="container">
    <h2>Quer um avatar de atendimento seguro no seu serviço de saúde?</h2>
    <p>Da arquitetura com RAG às regras de validade dos documentos, posso ajudar a desenhar e avaliar a solução.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="../consultoria/"><span>Conversar sobre um projeto</span></a>
      <a class="btn btn-outline" href="../portfolio/#publicacoes"><span>Voltar ao portfólio</span></a>
    </div>
  </div>
</section>
"""

CSS = CSS_COMUM + r"""
.hero-av{display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
.hero-arte{margin:0}
.hero-arte img{width:100%;height:auto;border-radius:24px;box-shadow:var(--shadow-lg);display:block}
.resumo{display:grid;gap:14px;max-width:860px}
.resumo p{color:var(--text);margin:0}
.resumo b{color:var(--secondary)}
.cartoes{display:grid;gap:16px}
.cartoes.tres{grid-template-columns:repeat(3,1fr)}
.cartoes.quatro{grid-template-columns:repeat(4,1fr);margin-bottom:40px}
.cartao{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:20px;box-shadow:var(--shadow)}
.cartao h3{font-size:1.08rem;color:var(--text);margin-bottom:6px}
.cartao p{font-size:.93rem;color:var(--text-muted);margin:0}
.pilar-ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:rgba(var(--tint),.12);color:var(--secondary);font-size:1.1rem;margin-bottom:12px}
.tit-sec{font-size:1.3rem;color:var(--text);margin:40px 0 16px}
.duas{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.lista{list-style:none;padding:0;margin:0;display:grid;gap:14px}
.lista li{display:flex;gap:12px;align-items:flex-start;color:var(--text)}
.lista i{color:var(--secondary);margin-top:4px;width:18px;text-align:center;flex:none}
.cx{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:22px;margin-top:40px}
.cx h3{font-size:1.15rem;color:var(--text);margin-bottom:14px}
.cx-nota{margin-top:14px;font-size:.85rem;color:var(--text-muted)}
.fluxo{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:16px;overflow-x:auto}
.fluxo-svg{width:100%;min-width:680px;height:auto;display:block}
.fluxo-v{display:none;min-width:0;max-width:380px;margin:0 auto}
.fx-no rect{fill:var(--bg-card);stroke:var(--border);stroke-width:2}
.fx-forte rect{stroke:var(--secondary);stroke-width:3}
.fx-ok rect{stroke:#16a34a;stroke-width:3}
.fx-alerta rect{stroke:#d97706;stroke-width:3}
.fx-no text{text-anchor:middle;font:700 16px 'Space Grotesk',sans-serif;fill:var(--text)}
.fx-no text.fx-sub{font:500 13px 'Inter',sans-serif;fill:var(--text-muted)}
.fx-linha{fill:none;stroke:var(--secondary);stroke-width:2.5}
.fx-trac{stroke-dasharray:6 5}
.fx-ponta{fill:var(--secondary)}
.sim{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:20px}
.sim-controle{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:16px}
.sim-rot{font-weight:600;color:var(--text)}
.sim-bt{display:inline-flex;gap:8px;align-items:center;min-height:44px;padding:8px 16px;border-radius:999px;border:1px solid var(--border);background:var(--bg-card);color:var(--text);font:inherit;font-weight:600;cursor:pointer;transition:var(--transition)}
.sim-bt:hover{border-color:var(--secondary)}
.sim-bt[aria-pressed="true"]{border-color:var(--secondary);background:rgba(var(--tint),.14);box-shadow:0 0 0 2px rgba(var(--tint),.25)}
.sim-grade{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
.sim-chat{display:grid;gap:10px}
.sim-msg{margin:0;padding:12px 14px;border-radius:16px;max-width:92%;color:var(--text)}
.sim-msg b{display:block;font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;color:var(--text-muted);margin-bottom:2px}
.sim-msg.pac{justify-self:end;background:rgba(var(--tint),.12);border-radius:16px 16px 4px 16px}
.sim-msg.ava{background:var(--bg-card);border:1px solid var(--border);border-radius:16px 16px 16px 4px}
.sim-msg.ava.alerta{border-color:#d97706;box-shadow:0 0 0 1px #d97706}
.sim-msg.ava.ok{border-color:#16a34a;box-shadow:0 0 0 1px #16a34a}
.sim-passos{margin:0;padding-left:20px;display:grid;gap:10px;color:var(--text)}
.sim-passos b{color:var(--secondary)}
.sim-nota{margin-top:14px;font-size:.85rem;color:var(--text-muted);display:flex;gap:8px}
.sim-nota i{margin-top:3px;color:var(--secondary)}
.tab-rolagem{overflow-x:auto;border:1px solid var(--border);border-radius:var(--radius)}
.comparacao{width:100%;border-collapse:collapse;min-width:560px;background:var(--bg-card)}
.comparacao caption{position:absolute;left:-9999px}
.comparacao th,.comparacao td{padding:12px 14px;text-align:left;border-bottom:1px solid var(--border);color:var(--text);font-size:.94rem;vertical-align:top}
.comparacao thead th{background:rgba(var(--tint),.10);font-size:.85rem;text-transform:uppercase;letter-spacing:.03em}
.comparacao td.bom{color:var(--secondary);font-weight:600}
.comparacao tr:last-child>*{border-bottom:0}
.video{margin:0 auto;max-width:860px}
.video video{width:100%;height:auto;border-radius:var(--radius);box-shadow:var(--shadow-lg);display:block;background:#000}
.ref{background:var(--bg);border:1px solid var(--border);border-radius:var(--radius);padding:22px}
.ref h3{font-size:1.1rem;color:var(--text);margin-bottom:10px;display:flex;gap:10px;align-items:center}
.ref h3 i{color:var(--secondary)}
.ref h3.ref-2{margin-top:20px}
.ref p{color:var(--text)}
.ref-sub{margin-top:8px;color:var(--text-muted)!important;font-size:.92rem}
#referencia .duas>div>p{color:var(--text-muted)}
#referencia .duas>div>p+p{margin-top:12px}
@media (max-width:960px){.hero-av,.duas,.sim-grade{grid-template-columns:minmax(0,1fr)}.cartoes.quatro{grid-template-columns:repeat(2,1fr)}.cx{margin-top:0}}
@media (max-width:640px){.cartoes.tres,.cartoes.quatro{grid-template-columns:1fr}.fluxo{overflow-x:visible}.fluxo-svg:not(.fluxo-v){display:none}.fluxo-v{display:block}}
"""

JS = r"""
(function(){
  const bts=[...document.querySelectorAll('.sim-bt')]; if(!bts.length) return;
  const resp=document.getElementById('sim-resp');
  const p2=document.querySelector('#sim-p2 span'), p3=document.querySelector('#sim-p3 span');
  const casos={
    vencida:{cls:'alerta', fala:'Sua receita expirou. Para sua segurança, recomendo agendar uma consulta para renovação.',
             p2:'a receita expirou há 15 dias.', p3:'gera um alerta e orienta o paciente a buscar o médico.'},
    valida:{cls:'ok', fala:'Pela sua receita em vigor, hoje são estes remédios, nestes horários. Quer que eu lembre você na hora de cada um?',
            p2:'a receita está dentro do prazo.', p3:'o LLM responde com base na receita em vigor.'}
  };
  function mostrar(k){
    const c=casos[k];
    bts.forEach(function(b){b.setAttribute('aria-pressed', b.dataset.caso===k?'true':'false');});
    resp.classList.remove('ok','alerta'); resp.classList.add(c.cls);
    resp.querySelector('span').textContent=c.fala; p2.textContent=c.p2; p3.textContent=c.p3;
  }
  bts.forEach(function(b){b.addEventListener('click',function(){mostrar(b.dataset.caso);});});
  mostrar('vencida');
})();
"""


def main():
    pagina = moldura(TITULO, DESCRICAO, f"{PASTA}/", "portfolio", CORPO, CSS, JS)
    og = f"{SITE}/{PASTA}/img/og-avatares.jpg"
    pagina = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og, pagina, count=1)
    pagina = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + og, pagina, count=1)
    os.makedirs(os.path.join(RAIZ, PASTA), exist_ok=True)
    with open(os.path.join(RAIZ, PASTA, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina)
    print(f"{PASTA}/index.html ok")


if __name__ == "__main__":
    main()
