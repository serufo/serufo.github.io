# -*- coding: utf-8 -*-
"""Gera projetos/album-ao-vivo.html: exemplos reais do álbum ao vivo (S2 Eventos).

Uso: python3 gerar_album_ao_vivo.py
Depois rode `python3 i18n/construir.py gerar` (versões en/es/it) e `python3 gerar_sitemap.py`.

A página mostra dois eventos reais (casamento Carol & Serufo e aniversário de 1 ano do
Jotavê) e explica o funcionamento a partir do código do repositório s2photobook.
Nenhuma foto de convidado é reproduzida: as telas são desenhos feitos aqui. A tela do casamento
usa a foto dos noivos do próprio site (img/album-ao-vivo-noivos.webp), com o sim do Serufo (30/12/2026).
Os textos das telas dos sites ficam em português nas quatro línguas (data-i18n="manter").
"""
import os

import aplicar_conta_menu
from gerar_portfolio import moldura, CSS_COMUM

RAIZ = os.path.dirname(os.path.abspath(__file__))
CASAMENTO = "https://carolserufo.web.app/"
JOTAVE = "https://jotave-2641d.web.app/"

CSS = CSS_COMUM + r"""
.aa-exemplos{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:26px}
.aa-card{display:flex;flex-direction:column;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);box-shadow:var(--shadow);overflow:hidden}
.aa-vitrine{display:flex;justify-content:center;align-items:center;padding:30px 20px;background:radial-gradient(ellipse at 50% 30%,rgba(var(--tint),.14),transparent 70%)}
.aa-corpo{display:flex;flex-direction:column;flex:1;padding:22px}
.aa-corpo h3{font-size:1.3rem;margin:2px 0 6px;color:var(--text)}
.aa-corpo p{color:var(--text-muted);line-height:1.6;font-size:.96rem}
.aa-area{font-size:.8rem;font-weight:600;color:var(--badge-text)}
.aa-corpo .btn{margin-top:18px;justify-content:center}
/* celular desenhado com a tela de entrada de cada site */
.aa-fone{width:210px;aspect-ratio:9/18.5;border-radius:30px;border:9px solid #111827;box-shadow:0 18px 40px rgba(0,0,0,.28);position:relative;overflow:hidden;display:flex;flex-direction:column}
.aa-fone::before{content:"";position:absolute;top:6px;left:50%;transform:translateX(-50%);width:54px;height:12px;border-radius:999px;background:#111827;z-index:2}
.aa-fone .t-data{font-size:.62rem;letter-spacing:.04em}
.aa-fone .t-tit{font-size:1.05rem;line-height:1.1;text-transform:uppercase}
.aa-fone .t-conv{font-size:.72rem;margin-top:10px}
.aa-fone .t-btn{margin-top:8px;padding:7px 0;border-radius:4px;font-size:.72rem;letter-spacing:.06em;text-align:center}
.aa-rosa{background:#e91e63;color:#fff;font-family:'Comic Sans MS','Segoe Print',cursive;padding:30px 16px 0}
.aa-rosa .t-btn{background:#fff;color:#e91e63;width:80%;align-self:center}
.aa-rosa .t-conv{text-align:center}
.aa-rosa .foto{margin-top:auto;align-self:center;width:100%;height:auto;display:block}
.aa-escuro{background:#0b0b0b;color:#f5f5f5;font-family:Georgia,'Times New Roman',serif;padding:0 16px;justify-content:center;text-align:center}
.aa-escuro .t-data{font-size:1rem;letter-spacing:0}
.aa-escuro .t-tit{font-size:.82rem;color:#d4d4d4}
.aa-escuro .t-conv{color:#bdbdbd}
.aa-escuro .t-btn{border:1px solid #7f1d1d;color:#b91c1c}
.aa-escuro .t-rod{font-size:.5rem;color:#9ca3af;margin-top:4px}
/* fluxo em 4 passos */
.aa-fluxo{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;counter-reset:passo}
.aa-passo{position:relative;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:18px;box-shadow:var(--shadow);counter-increment:passo}
.aa-passo::before{content:counter(passo);position:absolute;top:-14px;left:16px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:.9rem;color:#fff;background:var(--secondary)}
.aa-passo:not(:last-child)::after{content:"";position:absolute;right:-17px;top:50%;width:16px;height:16px;transform:translateY(-50%);background:var(--secondary);clip-path:polygon(0 15%,70% 50%,0 85%)}
.aa-passo svg{width:100%;height:auto;display:block;margin:8px 0 12px}
.aa-passo h3{font-size:1.02rem;margin-bottom:6px;color:var(--text)}
.aa-passo p{font-size:.9rem;color:var(--text-muted);line-height:1.55}
.aa-svg-tela{fill:var(--text);opacity:.88}
.aa-svg-moldura{fill:none;stroke:var(--text);stroke-width:3}
.aa-svg-foto{fill:rgba(var(--tint),.35)}
.aa-svg-foto2{fill:rgba(var(--tint2),.45)}
.aa-svg-destaque{fill:var(--secondary)}
.aa-svg-linha{fill:none;stroke:var(--secondary);stroke-width:3;stroke-linecap:round;stroke-dasharray:6 6}
.aa-svg-claro{fill:var(--bg)}
@media (max-width:900px){.aa-fluxo{grid-template-columns:repeat(2,1fr);row-gap:30px}.aa-passo:nth-child(2)::after{display:none}}
@media (max-width:560px){.aa-fluxo{grid-template-columns:1fr}.aa-passo:not(:last-child)::after{right:auto;left:50%;top:auto;bottom:-23px;transform:translateX(-50%) rotate(90deg);display:block}}
/* quem vê o quê */
.aa-papeis{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:18px}
.aa-papel{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:20px;box-shadow:var(--shadow)}
.aa-papel i{font-size:1.4rem;color:var(--secondary)}
.aa-papel h3{margin:10px 0 8px;font-size:1.1rem;color:var(--text)}
.aa-papel ul{margin:0;padding-left:18px;color:var(--text-muted);font-size:.93rem;line-height:1.6}
/* telão */
.aa-telao{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:28px;align-items:center}
.aa-telao svg{width:100%;height:auto;display:block;border-radius:14px;box-shadow:var(--shadow-lg)}
.aa-telao ul{margin:0;padding-left:18px;color:var(--text-muted);line-height:1.7}
.aa-telao li b{color:var(--text)}
@media (max-width:800px){.aa-telao{grid-template-columns:1fr}}
/* por dentro */
.aa-arq{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;gap:14px;align-items:stretch}
.aa-bloco{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:18px;box-shadow:var(--shadow)}
.aa-bloco h3{font-size:1rem;margin-bottom:6px;color:var(--text);display:flex;gap:8px;align-items:center}
.aa-bloco h3 i{color:var(--secondary)}
.aa-bloco p{font-size:.9rem;color:var(--text-muted);line-height:1.55}
.aa-bloco + .aa-bloco{margin-top:12px}
.aa-seta{display:grid;place-items:center;color:var(--secondary);font-size:1.4rem}
@media (max-width:900px){.aa-arq{grid-template-columns:1fr}.aa-seta{transform:rotate(90deg);padding:4px 0}}
.aa-nota{margin-top:26px;padding:14px 16px;border-radius:12px;border:1px dashed rgba(var(--tint),.45);background:rgba(var(--tint),.06);color:var(--text-muted);font-size:.92rem;line-height:1.6}
.aa-nota b{color:var(--text)}
"""

# --------------------------------------------------------------- desenhos (sem texto)
FOTO = ('<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" class="{c}"/>'
        '<circle cx="{sx}" cy="{sy}" r="{r}" class="aa-svg-claro" opacity=".8"/>'
        '<path d="M{x} {b} L{m1} {p1} L{m2} {p2} L{m3} {p3} L{xw} {b} Z" class="aa-svg-claro" opacity=".55"/></g>')


def foto(x, y, w, h, c="aa-svg-foto"):
    return FOTO.format(x=x, y=y, w=w, h=h, c=c, sx=x + w * .72, sy=y + h * .3, r=min(w, h) * .1,
                       b=y + h, m1=x + w * .3, p1=y + h * .5, m2=x + w * .5, p2=y + h * .72,
                       m3=x + w * .72, p3=y + h * .45, xw=x + w)


def qr(x, y, s):
    """QR code estilizado (não é um código de verdade)."""
    c = s / 7
    cel = []
    padrao = ["1110111", "1010101", "1110111", "0001000", "1101011", "0110110", "1011101"]
    for i, linha in enumerate(padrao):
        for j, v in enumerate(linha):
            if v == "1":
                cel.append(f'<rect x="{x + j * c:.1f}" y="{y + i * c:.1f}" width="{c:.1f}" height="{c:.1f}"/>')
    return (f'<rect x="{x - c * .6:.1f}" y="{y - c * .6:.1f}" width="{s + c * 1.2:.1f}" height="{s + c * 1.2:.1f}" rx="3" class="aa-svg-claro"/>'
            f'<g class="aa-svg-tela">{"".join(cel)}</g>')


def fone(x, y, w, h, dentro):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" class="aa-svg-tela"/>'
            f'<rect x="{x + 5}" y="{y + 12}" width="{w - 10}" height="{h - 24}" rx="6" class="aa-svg-claro"/>{dentro}')


SVG1 = (f'<svg viewBox="0 0 200 130" aria-hidden="true">'
        f'<rect x="10" y="8" width="180" height="104" rx="8" class="aa-svg-tela"/>'
        f'<rect x="16" y="14" width="168" height="92" rx="4" class="aa-svg-claro"/>'
        f'{foto(22, 22, 66, 78)}{foto(94, 52, 34, 48, "aa-svg-foto2")}{foto(132, 52, 34, 48)}'
        f'{qr(150, 20, 24)}'
        f'<rect x="90" y="112" width="20" height="10" class="aa-svg-tela"/><rect x="70" y="122" width="60" height="4" rx="2" class="aa-svg-tela"/></svg>')

SVG2 = (f'<svg viewBox="0 0 200 130" aria-hidden="true">'
        f'<rect x="20" y="18" width="70" height="70" rx="6" class="aa-svg-tela" opacity=".15"/>{qr(30, 28, 50)}'
        + fone(118, 6, 64, 118, f'{qr(132, 42, 36)}<path d="M126 60 H174" class="aa-svg-linha"/>')
        + '<path d="M95 53 C 104 53, 106 60, 114 60" class="aa-svg-linha"/></svg>')

SVG3 = (f'<svg viewBox="0 0 200 130" aria-hidden="true">'
        + fone(68, 6, 64, 118, f'{foto(76, 22, 48, 62)}<circle cx="100" cy="102" r="11" class="aa-svg-destaque"/>'
               '<circle cx="100" cy="102" r="5" class="aa-svg-claro"/>')
        + '<path d="M30 40 l12 -8 l14 0 l4 6 h10 v34 h-50 z" class="aa-svg-tela" opacity=".25"/>'
          '<circle cx="45" cy="56" r="9" class="aa-svg-claro"/>'
          '<path d="M150 50 h26 M150 64 h34 M150 78 h20" class="aa-svg-linha"/></svg>')

SVG4 = (f'<svg viewBox="0 0 200 130" aria-hidden="true">'
        '<path d="M38 52 a16 16 0 0 1 30 -8 a13 13 0 0 1 22 10 a11 11 0 0 1 -2 22 h-48 a12 12 0 0 1 -2 -24 z" class="aa-svg-foto2"/>'
        '<path d="M64 84 v20 M56 96 l8 8 l8 -8" class="aa-svg-linha" style="stroke-dasharray:none"/>'
        f'<rect x="96" y="20" width="96" height="70" rx="6" class="aa-svg-tela"/><rect x="101" y="25" width="86" height="60" rx="3" class="aa-svg-claro"/>'
        f'{foto(106, 30, 76, 50, "aa-svg-foto")}'
        '<rect x="139" y="90" width="10" height="8" class="aa-svg-tela"/><rect x="128" y="98" width="32" height="4" rx="2" class="aa-svg-tela"/>'
        '<circle cx="182" cy="24" r="9" class="aa-svg-destaque"/><path d="M178 24 l3 3 l5 -6" stroke="#fff" stroke-width="2" fill="none"/></svg>')

# telão em tamanho grande, como o slideshow do código: foto da vez em destaque,
# outras na fila, título no canto e QR code pequeno sempre visível
SVG_TELAO = ('<div role="img" aria-label="Desenho do telão: uma foto grande em destaque, outras menores na fila, o título do evento no canto e um QR code pequeno embaixo">'
             f'<svg viewBox="0 0 480 270" aria-hidden="true">'
             '<rect width="480" height="270" fill="#111827"/>'
             f'{foto(14, 30, 170, 226)}{foto(196, 120, 60, 136, "aa-svg-foto2")}{foto(264, 120, 60, 136)}'
             '<rect x="352" y="22" width="110" height="8" rx="4" fill="#f9fafb" opacity=".55"/>'
             '<rect x="332" y="38" width="130" height="16" rx="5" fill="#f472b6"/>'
             '<rect x="352" y="60" width="110" height="16" rx="5" fill="#f472b6"/>'
             '<rect x="380" y="214" width="82" height="8" rx="4" fill="#f9fafb" opacity=".45"/>'
             + qr(398, 154, 48).replace('class="aa-svg-claro"', 'fill="#000"').replace('class="aa-svg-tela"', 'fill="#fff"')
             + '<path d="M458 125 l8 10 l-8 10" stroke="#f9fafb" stroke-width="3" fill="none" opacity=".6"/></svg></div>')

SILHUETA = ('<svg class="silh" viewBox="0 0 120 90" aria-hidden="true"><g fill="#fff" opacity=".28">'
            '<circle cx="42" cy="22" r="13"/><path d="M20 90 q0 -48 22 -52 q22 4 22 52 z"/>'
            '<circle cx="80" cy="20" r="13"/><path d="M58 90 q0 -50 22 -54 q22 4 22 54 z"/></g></svg>')


def tela_casamento():
    return ('<div class="aa-fone aa-rosa" data-i18n="manter" aria-hidden="true">'
            '<div class="t-data">03 DE DEZEMBRO DE 2021</div><div class="t-tit">Casamento<br>Caroline &amp; Serufo</div>'
            '<div class="t-conv">Compartilhe sua foto com a gente...</div><div class="t-btn">ENTRAR</div>'
            '<img class="foto" src="img/album-ao-vivo-noivos.webp" alt="" width="408" height="442" loading="lazy"></div>')


def tela_jotave():
    return ('<div class="aa-fone aa-escuro" data-i18n="manter" aria-hidden="true">'
            '<div class="t-data">17 DE MAIO DE 2025</div><div class="t-tit">Aniversário do Jotavê<br>1 ano</div>'
            '<div class="t-conv">Compartilhe sua foto com a gente...</div><div class="t-btn">ENTRAR</div>'
            '<div class="t-rod">© 2022 S2 Eventos</div></div>')


def pagina():
    corpo = f"""
<section class="pg-hero">
  <div class="container">
    <span class="badge"><i class="fas fa-camera-retro" aria-hidden="true"></i>Projetos · S2 Eventos</span>
    <h1>Álbum ao vivo: as fotos dos convidados <span>no telão da festa</span></h1>
    <p class="lead">Cada evento ganha um site próprio. O convidado lê o QR code no telão, entra com a conta Google, tira a foto pelo celular e ela entra na hora na fila do telão, sem instalar nenhum aplicativo.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="{CASAMENTO}" target="_blank" rel="noopener"><i class="fas fa-external-link-alt" aria-hidden="true"></i><span>Ver o site do casamento</span></a>
      <a class="btn btn-outline" href="{JOTAVE}" target="_blank" rel="noopener"><i class="fas fa-external-link-alt" aria-hidden="true"></i><span>Ver o site do aniversário</span></a>
    </div>
  </div>
</section>

<section class="pg-secao" aria-labelledby="aa-exemplos-tit">
  <div class="container">
    <h2 id="aa-exemplos-tit">Dois eventos que usaram o álbum ao vivo</h2>
    <p class="sub">O mesmo sistema, com o nome, a data, as cores e as letras de cada festa. As páginas de entrada dos dois sites continuam no ar, como registro dos eventos.</p>
    <div class="aa-exemplos">
      <article class="aa-card">
        <div class="aa-vitrine">{tela_casamento()}</div>
        <div class="aa-corpo">
          <span class="aa-area">Casamento · 3 de dezembro de 2021</span>
          <h3>Carol &amp; Serufo</h3>
          <p>A tela de entrada usa o rosa do casamento e uma foto dos noivos. Durante a festa, o telão passou as fotos que os convidados enviaram.</p>
          <a class="btn btn-primary" href="{CASAMENTO}" target="_blank" rel="noopener"><i class="fas fa-external-link-alt" aria-hidden="true"></i><span>Abrir carolserufo.web.app</span></a>
        </div>
      </article>
      <article class="aa-card">
        <div class="aa-vitrine">{tela_jotave()}</div>
        <div class="aa-corpo">
          <span class="aa-area">Aniversário · 17 de maio de 2025</span>
          <h3>Jotavê, 1 ano</h3>
          <p>O mesmo código, com outra cara: fundo escuro, letras clássicas e o título do aniversário. Bastou trocar os textos e o tema e publicar um site novo. Hoje o álbum desse site está desligado, e só a entrada fica no ar.</p>
          <a class="btn btn-primary" href="{JOTAVE}" target="_blank" rel="noopener"><i class="fas fa-external-link-alt" aria-hidden="true"></i><span>Abrir jotave-2641d.web.app</span></a>
        </div>
      </article>
    </div>
    <p class="aa-nota"><b>Sobre as imagens desta página:</b> as telas acima são desenhos das páginas de entrada, com a foto dos noivos que está no site do casamento. Nenhuma foto de convidado foi copiada para cá.</p>
  </div>
</section>

<section class="pg-secao alt" aria-labelledby="aa-fluxo-tit">
  <div class="container">
    <h2 id="aa-fluxo-tit">Como funciona, do QR code ao telão</h2>
    <p class="sub">Quatro passos. O convidado só precisa do celular e da câmera.</p>
    <ol class="aa-fluxo">
      <li class="aa-passo">{SVG1}<h3>O telão chama</h3><p>Um computador ligado ao projetor ou à TV abre o modo telão. As fotos passam ali, e um QR code pequeno fica sempre no canto. De tempos em tempos, o QR code ocupa a tela inteira.</p></li>
      <li class="aa-passo">{SVG2}<h3>O convidado lê o QR code</h3><p>A câmera do celular abre o site do evento no navegador. Ele toca em Entrar e usa a conta Google, sem criar senha nem baixar aplicativo.</p></li>
      <li class="aa-passo">{SVG3}<h3>Tira a foto</h3><p>O botão da câmera abre a câmera do próprio celular. O site diminui a foto antes de enviar, para subir rápido mesmo com internet fraca.</p></li>
      <li class="aa-passo">{SVG4}<h3>A foto chega ao telão</h3><p>A foto vai para a nuvem, aparece na galeria de todos os convidados e entra na fila do telão, onde ganha a tela cheia quando chega a vez dela.</p></li>
    </ol>
  </div>
</section>

<section class="pg-secao" aria-labelledby="aa-telao-tit">
  <div class="container aa-telao">
    {SVG_TELAO}
    <div>
      <h2 id="aa-telao-tit">O que o telão faz sozinho</h2>
      <p class="sub" style="margin-bottom:14px">Ninguém precisa operar o telão durante a festa.</p>
      <ul>
        <li><b>Tela cheia, depois a fila:</b> cada foto entra em tela cheia por alguns segundos e depois desce para a fila, ao lado das anteriores. O telão troca de foto a cada 12 segundos.</li>
        <li><b>Fila que não acaba:</b> as fotos novas passam primeiro. Quando acabam, o telão volta a mostrar as antigas, até chegar outra nova.</li>
        <li><b>Convite repetido:</b> a cada 5 minutos, o QR code aparece grande por 20 segundos, com o endereço do site.</li>
        <li><b>Identidade do evento:</b> a data e o título ficam no canto, com as cores e o fundo da festa.</li>
      </ul>
    </div>
  </div>
</section>

<section class="pg-secao alt" aria-labelledby="aa-papeis-tit">
  <div class="container">
    <h2 id="aa-papeis-tit">O que cada pessoa vê</h2>
    <p class="sub">Um site só, com três jeitos de usar.</p>
    <div class="aa-papeis">
      <div class="aa-papel"><i class="fas fa-mobile-alt" aria-hidden="true"></i><h3>Convidado</h3><ul><li>Botão da câmera para enviar fotos</li><li>Minhas fotos, com o que ele enviou</li><li>Galeria com as fotos de todos, das mais novas para as mais antigas</li></ul></div>
      <div class="aa-papel"><i class="fas fa-tv" aria-hidden="true"></i><h3>Telão</h3><ul><li>Fotos em sequência, com destaque para as novas</li><li>QR code sempre à vista</li><li>Botão para avançar a foto, se alguém quiser</li></ul></div>
      <div class="aa-papel"><i class="fas fa-user-shield" aria-hidden="true"></i><h3>Organizador</h3><ul><li>Apaga qualquer foto da galeria e do telão</li><li>Pode também bloquear quem enviou uma foto imprópria</li><li>O convidado bloqueado vê o aviso de conta suspensa e não envia mais nada</li></ul></div>
    </div>
  </div>
</section>

<section class="pg-secao" aria-labelledby="aa-arq-tit">
  <div class="container">
    <h2 id="aa-arq-tit">Por dentro do sistema</h2>
    <p class="sub">Um aplicativo web em React e TypeScript, com Material UI, que usa os serviços do Firebase, do Google. Cada evento é um site publicado no Firebase Hosting.</p>
    <div class="aa-arq">
      <div>
        <div class="aa-bloco"><h3><i class="fas fa-mobile-alt" aria-hidden="true"></i>Celular do convidado</h3><p>Reduz a foto para até 2048 pixels e cria uma miniatura de 512 pixels para a galeria carregar rápido.</p></div>
        <div class="aa-bloco"><h3><i class="fab fa-google" aria-hidden="true"></i>Login com Google</h3><p>O Firebase Authentication identifica cada convidado. Só quem entra com a conta Google consegue enviar fotos.</p></div>
      </div>
      <div class="aa-seta" aria-hidden="true"><i class="fas fa-arrow-right"></i></div>
      <div>
        <div class="aa-bloco"><h3><i class="fas fa-images" aria-hidden="true"></i>Arquivos das fotos</h3><p>O Cloud Storage guarda a foto e a miniatura.</p></div>
        <div class="aa-bloco"><h3><i class="fas fa-bolt" aria-hidden="true"></i>Registro em tempo real</h3><p>O Realtime Database guarda, para cada foto, o endereço do arquivo, quem enviou, a hora e se ela é deitada ou em pé. As regras do banco só aceitam envios de quem entrou e não está bloqueado.</p></div>
      </div>
      <div class="aa-seta" aria-hidden="true"><i class="fas fa-arrow-right"></i></div>
      <div>
        <div class="aa-bloco"><h3><i class="fas fa-tv" aria-hidden="true"></i>Telão e galerias</h3><p>Ficam escutando o banco. Quando chega um registro novo, a foto aparece na hora, sem ninguém recarregar a página.</p></div>
        <div class="aa-bloco"><h3><i class="fas fa-palette" aria-hidden="true"></i>Cara de cada festa</h3><p>Nome, data, títulos e frases ficam num arquivo de textos. Cores, letras e imagem de fundo ficam no tema. É o que muda de um evento para outro.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="pg-secao alt cta-final">
  <div class="container">
    <h2>Quer um álbum ao vivo no seu evento?</h2>
    <p>Casamentos, aniversários, formaturas e eventos de empresa. Também faço sistemas sob medida com a mesma base.</p>
    <div class="pg-acoes">
      <a class="btn btn-primary" href="../#contact"><i class="fas fa-envelope" aria-hidden="true"></i><span>Fale comigo</span></a>
      <a class="btn btn-outline" href="./#s2eventos"><i class="fas fa-laptop-code" aria-hidden="true"></i><span>Ver o S2 Eventos em Projetos</span></a>
    </div>
  </div>
</section>
"""
    pg = moldura("Álbum ao vivo: exemplos do S2 Eventos | Serufo",
                 "Como funciona o álbum ao vivo do S2 Eventos: QR code no telão, foto pelo celular do convidado "
                 "e a foto no telão da festa. Exemplos reais: um casamento e um aniversário de 1 ano.",
                 "projetos/album-ao-vivo.html", "projetos", corpo, CSS, "")
    pg = aplicar_conta_menu.aplicar(pg, "projetos/album-ao-vivo.html")
    with open(os.path.join(RAIZ, "projetos", "album-ao-vivo.html"), "w", encoding="utf-8") as f:
        f.write(pg)


if __name__ == "__main__":
    pagina()
    print("projetos/album-ao-vivo.html gerada")
