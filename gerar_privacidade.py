#!/usr/bin/env python3
"""Gera privacidade/index.html (Política de privacidade) a partir do molde da Consultoria.

Uso (na raiz do repositório):
  python3 gerar_privacidade.py
  python3 i18n/construir.py gerar      # versões en/es/it
  python3 aplicar_privacidade.py       # link no rodapé das páginas
  python3 gerar_sitemap.py

O texto fica em CONTEUDO abaixo. Ao mudar o que o site coleta (por exemplo,
ligar o formulário do resumo semanal a um serviço de e-mail), atualize o
texto e a data em ATUALIZADA antes de publicar a mudança.
"""
import os, re

RAIZ = os.path.dirname(os.path.abspath(__file__))
ATUALIZADA = '27 de dezembro de 2026'
URL = 'https://serufo.github.io/privacidade/'
TITULO = 'Política de privacidade | Serufo'
DESCRICAO = ('Como o site serufo.github.io trata os seus dados: estatísticas de visita, '
             'resumo semanal, contas, mural dos jogos, comentários, avisos, contato e atendimento, com base na LGPD.')

CSS = """
  .resumo{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:14px}
  .resumo div{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:18px;box-shadow:var(--shadow);min-width:0}
  .resumo i{color:var(--secondary);font-size:1.2rem;margin-bottom:6px;display:block}
  .resumo p{font-size:.95rem;color:var(--muted)}
  .resumo strong{color:var(--ink)}
  .fluxo{display:flex;flex-direction:column;gap:12px}
  .fluxo-cab,.trilha{display:grid;grid-template-columns:1fr 24px 1fr 24px 1fr 24px 1fr;align-items:stretch;gap:6px}
  .fluxo-cab span{font-size:.75rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--secondary);padding:0 4px}
  .fluxo-cab span:empty{padding:0}
  .etapa{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:12px 14px;font-size:.92rem;min-width:0;overflow-wrap:break-word}
  .etapa.voce{border-left:4px solid var(--secondary)}
  .etapa.quem{border-left:4px solid var(--accent)}
  .seta{display:flex;align-items:center;justify-content:center;color:var(--muted);font-weight:700}
  .etapa small{display:none}
  .local{background:var(--card);border:1px dashed var(--border);border-radius:12px;padding:12px 14px;font-size:.92rem}
  .tabela{width:100%;overflow-x:auto}
  table{width:100%;border-collapse:collapse;font-size:.93rem;min-width:620px}
  th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--border)}
  th{font-family:'Space Grotesk',sans-serif;font-size:.85rem;color:var(--muted);text-transform:uppercase;letter-spacing:.04em}
  .texto p,.texto li{max-width:760px}
  .texto p+p{margin-top:10px}
  .texto ul{margin:8px 0 12px 20px}
  .texto li{margin:4px 0}
  .atualizada{color:var(--muted);font-size:.9rem;margin-top:8px}
  mark.pendente{background:#fde68a;color:#422006;border-radius:4px;padding:0 4px}
  @media(max-width:760px){
    .fluxo-cab{display:none}
    .trilha{grid-template-columns:1fr;gap:4px}
    .seta{transform:rotate(90deg);height:18px}
    .etapa small{display:block;font-size:.7rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--secondary);margin-bottom:2px}
    .trilha{padding-bottom:10px;border-bottom:1px solid var(--border)}
  }
"""



def trilha(voce, sai, quem, tempo):
    s = '<span class="seta" aria-hidden="true">→</span>'
    return (f'<div class="trilha">'
            f'<div class="etapa voce"><small>Você</small>{voce}</div>{s}'
            f'<div class="etapa"><small>O que sai</small>{sai}</div>{s}'
            f'<div class="etapa quem"><small>Quem recebe</small>{quem}</div>{s}'
            f'<div class="etapa"><small>Por quanto tempo</small>{tempo}</div></div>')


CONTEUDO = f"""<main>
  <div class="hero">
    <div class="kicker">Privacidade</div>
    <h1>Como este site trata os seus dados</h1>
    <p>Explico em linguagem simples o que o site serufo.github.io coleta, para quê, com quem compartilha e como você pode pedir acesso, correção ou exclusão, conforme a Lei Geral de Proteção de Dados (LGPD, Lei 13.709/2018).</p>
    <p class="atualizada">Atualizada em {ATUALIZADA}.</p>
  </div>

  <section aria-labelledby="t-resumo">
    <h2 id="t-resumo">Em resumo</h2>
    <div class="resumo">
      <div><i class="fas fa-chart-line" aria-hidden="true"></i><p><strong>Estatísticas de visita.</strong> Uso Google Analytics e Microsoft Clarity para saber quais conteúdos ajudam e onde o site atrapalha.</p></div>
      <div><i class="fas fa-envelope-open-text" aria-hidden="true"></i><p><strong>Nome e e-mail só se você pedir.</strong> Eles chegam a mim quando você se inscreve no resumo semanal ou me escreve.</p></div>
      <div><i class="fas fa-user-check" aria-hidden="true"></i><p><strong>Conta só se você quiser.</strong> Para gravar recorde no mural, curtir, comentar ou pedir avisos, você entra com Google, GitHub ou e-mail. No site aparece só o apelido que você escolher.</p></div>
      <div><i class="fas fa-comments" aria-hidden="true"></i><p><strong>O atendimento não guarda nada.</strong> A mensagem só sai do seu aparelho quando você mesmo envia.</p></div>
      <div><i class="fas fa-ban" aria-hidden="true"></i><p><strong>Não vendo dados.</strong> Também não peço dados de saúde nem de pacientes.</p></div>
    </div>
  </section>

  <section aria-labelledby="t-fluxo">
    <h2 id="t-fluxo">O caminho dos seus dados</h2>
    <p class="intro">Cada linha mostra uma coisa que você faz no site, o que sai do seu aparelho, quem recebe e por quanto tempo fica guardado.</p>
    <div class="fluxo" role="list">
      <div class="fluxo-cab" aria-hidden="true"><span>Você</span><span></span><span>O que sai</span><span></span><span>Quem recebe</span><span></span><span>Por quanto tempo</span></div>
      <div role="listitem">{trilha('Navega pelas páginas', 'Páginas vistas, cliques, tipo de aparelho e região aproximada', 'Google Analytics e Microsoft Clarity', 'Gravações do Clarity: 30 dias. Estatísticas: até 14 meses')}</div>
      <div role="listitem">{trilha('Pede o resumo semanal', 'Nome (opcional), e-mail, a página e o idioma em que você se inscreveu', 'Supabase (banco do site). Só eu vejo a lista', f'Enquanto você estiver inscrito')}</div>
      <div role="listitem">{trilha('Usa o “Fale comigo” ou me escreve', 'Só o que você escrever, quando tocar em enviar', 'Meu WhatsApp ou meu e-mail', f'Até 2 anos depois do último contato')}</div>
      <div role="listitem">{trilha('Entra com Google, GitHub ou e-mail', 'E-mail e um código que identifica a sua conta', 'Supabase (banco do site) e o serviço que você escolheu para entrar', 'Até você apagar a conta')}</div>
      <div role="listitem">{trilha('Grava um recorde, curte ou comenta', 'Apelido, semana, pontos e tempo de jogo; páginas que curtiu; texto dos comentários', 'Supabase. Apelido, placar e comentários aprovados ficam públicos no site', 'Até você apagar o comentário ou a conta')}</div>
      <div role="listitem">{trilha('Pede avisos por e-mail ou notificação', 'Sua escolha de aviso e, para notificação, o endereço técnico de entrega do seu navegador', 'Supabase, o serviço de envio de e-mails e o serviço de notificação do navegador (Google, Apple ou Mozilla)', 'Até você desligar o aviso')}</div>
      <div role="listitem">{trilha('Assiste a um vídeo ou abre um notebook', 'Dados do seu acesso a esse serviço', 'YouTube, Google Colab e outros serviços', 'Pelas regras de cada serviço')}</div>
      <div class="local" role="listitem"><i class="fas fa-laptop" aria-hidden="true"></i> O tema que você escolhe (claro, escuro ou terminal) e o seu recorde nos jogos sem conta ficam guardados só no seu navegador e não chegam a mim.</div>
    </div>
  </section>

  <section class="texto" aria-labelledby="t-quem">
    <h2 id="t-quem">Quem é o responsável</h2>
    <p>O responsável pelos dados (controlador, na linguagem da LGPD) é José Carlos Serufo Filho, professor e pesquisador, dono deste site. Eu mesmo respondo aos pedidos sobre dados pessoais pelo e-mail <a href="mailto:serufo@ufmg.br?subject=Privacidade">serufo@ufmg.br</a>.</p>
  </section>

  <section class="texto" aria-labelledby="t-dados">
    <h2 id="t-dados">Que dados, para quê e com qual base legal</h2>
    <div class="tabela" tabindex="0" role="region" aria-labelledby="t-dados">
      <table>
        <thead><tr><th scope="col">Dados</th><th scope="col">Para quê</th><th scope="col">Base legal (LGPD)</th></tr></thead>
        <tbody>
          <tr><td><strong>Navegação:</strong> páginas vistas, cliques em links e botões de compartilhar, página de origem, tipo de aparelho e navegador, região aproximada estimada pelo endereço IP.</td><td>Saber quais conteúdos são mais úteis e melhorar o site, com o Google Analytics.</td><td>Legítimo interesse (art. 7º, IX).</td></tr>
          <tr><td><strong>Uso da página:</strong> cliques, rolagem e movimento do cursor, que viram mapas de calor e gravações da sessão.</td><td>Achar partes do site difíceis de usar, com o Microsoft Clarity. A janela de atendimento fica oculta nessas gravações.</td><td>Legítimo interesse (art. 7º, IX).</td></tr>
          <tr><td><strong>Resumo semanal:</strong> nome (opcional), e-mail, a página e o idioma em que você se inscreveu.</td><td>Enviar o resumo semanal das séries, o material de apoio dos episódios e avisos de turmas e cursos.</td><td>Consentimento (art. 7º, I). Você pode cancelar quando quiser.</td></tr>
          <tr><td><strong>Conta e participação:</strong> e-mail e identificador da conta de login, apelido, partidas do modo arcade (semana, pontos, tempo, focos e mosquitos), curtidas, comentários e denúncias de comentários.</td><td>Mostrar o mural dos jogos, as curtidas e os comentários, conferir se um placar é possível, moderar comentários e evitar abusos.</td><td>Consentimento (art. 7º, I), quando você cria a conta. Você pode apagar a conta quando quiser.</td></tr>
          <tr><td><strong>Avisos:</strong> a sua escolha de receber novidades por e-mail ou por notificação e, para notificação, o endereço técnico de entrega do navegador.</td><td>Avisar quando sair conteúdo novo nas séries e aulas.</td><td>Consentimento (art. 7º, I). Você pode desligar em Minha conta.</td></tr>
          <tr><td><strong>Contato e consultoria:</strong> o que você escrever no e-mail ou no WhatsApp, com o seu nome, e-mail ou número.</td><td>Responder ao seu pedido e, na consultoria, preparar uma proposta.</td><td>Procedimentos antes de um contrato, a seu pedido (art. 7º, V), e legítimo interesse nos demais contatos (art. 7º, IX).</td></tr>
        </tbody>
      </table>
    </div>
    <p style="margin-top:14px">O formulário do resumo semanal guarda a sua inscrição no banco do site (Supabase). Ninguém mais vê a lista: nem quem visita o site, nem quem tem conta. Para evitar abuso, o banco guarda por 24 horas um código que muda todo dia, feito a partir do seu endereço de internet, e depois o apaga. Se o banco estiver fora do ar, o formulário abre o seu aplicativo de e-mail com uma mensagem pronta para mim.</p>
    <p>O atendimento “Fale comigo” roda no seu navegador e não guarda o que você digita. A conversa só sai do seu aparelho quando você toca em Abrir no WhatsApp ou Enviar por e-mail. Por favor, não envie dados de pacientes ou de saúde por esses canais.</p>
  </section>

  <section class="texto" aria-labelledby="t-cookies">
    <h2 id="t-cookies">Cookies e como desligar as estatísticas</h2>
    <p>O Google Analytics e o Microsoft Clarity gravam cookies no seu navegador para reconhecer uma mesma visita, como os que começam por _ga (Google) e _clck e _clsk (Microsoft). O site não usa cookies de publicidade.</p>
    <p>Para não ser contado nas estatísticas, você pode:</p>
    <ul>
      <li>bloquear cookies de terceiros nas configurações do navegador;</li>
      <li>usar uma janela anônima ou um bloqueador de rastreamento;</li>
      <li>instalar o complemento de desativação do Google Analytics, oferecido pelo próprio Google.</li>
    </ul>
    <p>O site continua funcionando normalmente em todos esses casos.</p>
  </section>

  <section class="texto" aria-labelledby="t-terceiros">
    <h2 id="t-terceiros">Com quem os dados são compartilhados</h2>
    <p>Não vendo, alugo nem cedo os seus dados. Eles passam por estes serviços, que funcionam como fornecedores do site:</p>
    <ul>
      <li><strong>GitHub (Microsoft):</strong> hospeda o site. Como em todo site, o servidor recebe o endereço IP e dados técnicos de cada acesso.</li>
      <li><strong>Google:</strong> Google Analytics, fontes do Google Fonts, vídeos do YouTube, o catálogo de materiais da página Aulas e o Google Colab, quando você abre um notebook.</li>
      <li><strong>Microsoft:</strong> Microsoft Clarity.</li>
      <li><strong>Supabase:</strong> guarda as contas, o mural dos jogos, as curtidas, os comentários, os pedidos de aviso e as inscrições do resumo semanal, e faz o login por link no e-mail.</li>
      <li><strong>Google e GitHub:</strong> quando você escolhe entrar com a conta deles, confirmam quem você é e enviam o seu e-mail para o login.</li>
      <li><strong>Serviços de notificação dos navegadores (Google, Apple e Mozilla):</strong> entregam as notificações, se você pedir.</li>
      <li><strong>Cloudflare, jsDelivr e unpkg:</strong> entregam ícones, fórmulas matemáticas e as bibliotecas dos apps de Práticas. Recebem o endereço IP de quem carrega a página.</li>
      <li><strong>Meta (WhatsApp) e o serviço de e-mail que recebe serufo@ufmg.br:</strong> só quando você me envia uma mensagem.</li>
    </ul>
    <p>Quando você abre um link para outro site, como redes sociais, YouTube, Colab ou apps no Streamlit, vale a política de privacidade daquele site.</p>
    <p>Algumas dessas empresas tratam dados fora do Brasil, principalmente nos Estados Unidos, com as garantias que cada uma oferece (LGPD, art. 33).</p>
  </section>

  <section class="texto" aria-labelledby="t-tempo">
    <h2 id="t-tempo">Por quanto tempo os dados ficam guardados</h2>
    <ul>
      <li><strong>Gravações do Microsoft Clarity:</strong> 30 dias. Mapas de calor e dados de cliques: 9 meses.</li>
      <li><strong>Estatísticas do Google Analytics:</strong> até 14 meses. Depois disso, ficam só números agregados, sem ligação com um visitante.</li>
      <li><strong>Inscrição no resumo semanal:</strong> enquanto você estiver inscrito. Quando você cancelar pelo link que vem em cada e-mail, o seu e-mail sai da lista na hora; se pedir por mensagem, apago em até 30 dias.</li>
      <li><strong>Conta, recordes, curtidas e comentários:</strong> até você apagar a conta em Minha conta, ou apagar um comentário. Contas sem nenhum acesso por 2 anos são apagadas.</li>
      <li><strong>Avisos por e-mail:</strong> até você desmarcar. Depois disso, tiro o seu e-mail da lista em até 30 dias. Notificações: até você desligar ou o navegador cancelar.</li>
      <li><strong>Mensagens de contato e consultoria:</strong> até 2 anos depois do último contato, ou pelo prazo que a lei exigir quando houver contrato.</li>
    </ul>
  </section>

  <section class="texto" aria-labelledby="t-direitos">
    <h2 id="t-direitos">Seus direitos e como usá-los</h2>
    <p>Pela LGPD (art. 18), você pode me pedir a qualquer momento:</p>
    <ul>
      <li>confirmação de que trato dados seus e acesso a eles;</li>
      <li>correção de dados incompletos, errados ou desatualizados;</li>
      <li>anonimização, bloqueio ou exclusão de dados desnecessários ou tratados em desacordo com a lei;</li>
      <li>exclusão dos dados tratados com o seu consentimento, como o e-mail do resumo semanal;</li>
      <li>portabilidade dos seus dados para outro serviço;</li>
      <li>informação sobre com quem compartilho os seus dados;</li>
      <li>revogação do consentimento, e oposição ao tratamento feito por legítimo interesse.</li>
    </ul>
    <p>Você mesmo pode trocar o apelido, desligar os avisos ou apagar a conta, com tudo o que ela gravou, em Minha conta.</p>
    <p>Para os demais pedidos, escreva para <a href="mailto:serufo@ufmg.br?subject=Privacidade">serufo@ufmg.br</a> com o assunto “Privacidade”. Respondo em até 15 dias.</p>
    <p>Se achar que a sua solicitação não foi atendida, você também pode reclamar à Agência Nacional de Proteção de Dados (ANPD), pelo site gov.br/anpd.</p>
  </section>

  <section class="texto" aria-labelledby="t-outros">
    <h2 id="t-outros">Segurança, crianças e mudanças</h2>
    <p><strong>Segurança.</strong> O site é estático e usa conexão segura (HTTPS). As contas, o mural e os comentários ficam no Supabase, protegidos por regras de acesso: ninguém vê o seu e-mail, e no site aparecem só o apelido, o placar e os comentários aprovados. As mensagens que você me envia ficam na minha caixa de e-mail ou no meu WhatsApp.</p>
    <p><strong>Crianças e adolescentes.</strong> O conteúdo é feito para adultos e profissionais. Não coleto de propósito dados de menores de 18 anos. Os jogos funcionam sem conta. Para entrar, gravar no mural ou comentar, é preciso ter 18 anos ou mais, ou a autorização de pai, mãe ou responsável.</p>
    <p><strong>Mudanças.</strong> Quando eu mudar a forma de tratar dados, por exemplo ao passar o resumo semanal para um serviço de envio de e-mails, atualizo esta página antes e troco a data lá no alto.</p>
  </section>
</main>"""


def gerar():
    molde = open(os.path.join(RAIZ, 'consultoria/index.html'), encoding='utf-8').read()
    # tira os blocos de idioma (i18n/construir.py gera de novo)
    molde = re.sub(r'<!--i18n:inicio-->.*?<!--i18n:fim-->', '', molde, flags=re.S)
    cab = molde[:molde.index('<main>')]
    pe = molde[molde.index('</main>') + len('</main>'):]
    # metadados
    cab = cab.replace('https://serufo.github.io/consultoria/', URL)
    cab = re.sub(r'<title>.*?</title>', f'<title>{TITULO}</title>', cab)
    cab = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESCRICAO}">', cab)
    for p in ('og:title', 'twitter:title'):
        cab = re.sub(rf'(<meta (?:property|name)="{p}" content=")[^"]*(">)', rf'\g<1>Política de privacidade | Serufo\2', cab)
    for p in ('og:description', 'twitter:description'):
        cab = re.sub(rf'(<meta (?:property|name)="{p}" content=")[^"]*(">)', lambda m: m.group(1) + DESCRICAO + m.group(2), cab)
    cab = cab.replace('assets/og/consultoria.jpg', 'assets/og/principal.jpg')
    for p in ('og:image:alt', 'twitter:image:alt'):
        cab = re.sub(rf'(<meta (?:property|name)="{p}" content=")[^"]*(">)', r'\g<1>Serufo: IA responsável para saúde e trabalho\2', cab)
    cab = cab.replace(' class="active">Consultoria', '>Consultoria')
    cab = cab.replace('</style>', CSS + '</style>', 1)
    pe = re.sub(r'<footer>.*?</footer>',
                '<footer>\n  Serufo · Política de privacidade · <a href="mailto:serufo@ufmg.br">serufo@ufmg.br</a> · <a href="../">serufo.github.io</a>\n'
                '<div style="font-size:.85rem;opacity:.75;margin-top:6px">Este site usa Google Analytics e Microsoft Clarity para estatísticas de acesso.</div>\n</footer>',
                pe, count=1, flags=re.S)
    os.makedirs(os.path.join(RAIZ, 'privacidade'), exist_ok=True)
    with open(os.path.join(RAIZ, 'privacidade/index.html'), 'w', encoding='utf-8') as f:
        f.write(cab + CONTEUDO + pe)
    print('privacidade/index.html')


if __name__ == '__main__':
    gerar()
