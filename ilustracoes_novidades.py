"""Ilustrações originais (SVG) para os itens das edições de Novidades.
Desenhos simples, sem marcas ou logotipos, em 320x140."""

I = "#6366f1"   # índigo (cor da seção)
T = "#14b8a6"   # verde-água
A = "#f59e0b"   # âmbar
R = "#f43f5e"   # rosa/alerta
S = "#94a3b8"   # cinza

def _moldura(conteudo, titulo):
    return (f'<svg class="ilustra" viewBox="0 0 320 140" role="img" aria-label="{titulo}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{titulo}</title>'
            f'<rect x="0" y="0" width="320" height="140" rx="14" fill="{I}" fill-opacity=".08"/>'
            f'<circle cx="290" cy="22" r="44" fill="{I}" fill-opacity=".06"/>'
            f'<circle cx="22" cy="128" r="34" fill="{T}" fill-opacity=".07"/>'
            f'{conteudo}</svg>')

def _helice():
    import math
    p1 = " ".join(f"{40+i*3:.0f},{70+28*math.sin(i/6):.1f}" for i in range(41))
    p2 = " ".join(f"{40+i*3:.0f},{70-28*math.sin(i/6):.1f}" for i in range(41))
    degraus = "".join(f'<line x1="{40+i*3}" y1="{70+28*math.sin(i/6):.1f}" x2="{40+i*3}" y2="{70-28*math.sin(i/6):.1f}" stroke="{S}" stroke-width="2"/>' for i in range(2, 41, 4))
    return f'{degraus}<polyline points="{p1}" fill="none" stroke="{I}" stroke-width="4" stroke-linecap="round"/><polyline points="{p2}" fill="none" stroke="{T}" stroke-width="4" stroke-linecap="round"/>'

ILUSTRACOES = {
    "doencas-raras": lambda: _moldura(
        _helice() +
        f'<circle cx="215" cy="62" r="30" fill="#fff" fill-opacity=".6" stroke="{I}" stroke-width="6"/>'
        f'<line x1="236" y1="84" x2="262" y2="112" stroke="{I}" stroke-width="10" stroke-linecap="round"/>'
        f'<text x="215" y="72" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="30" font-weight="700" fill="{I}">?</text>'
        f'<circle cx="276" cy="40" r="16" fill="{R}"/><text x="276" y="47" text-anchor="middle" font-family="sans-serif" font-size="20" font-weight="700" fill="#fff">!</text>',
        "Hélice de DNA, lupa e sinal de alerta"),
    "chatbot-gestantes": lambda: _moldura(
        f'<rect x="40" y="30" width="120" height="50" rx="14" fill="{I}"/><path d="M60 80 l0 18 l18 -18z" fill="{I}"/>'
        f'<rect x="58" y="46" width="70" height="6" rx="3" fill="#fff" fill-opacity=".85"/><rect x="58" y="58" width="48" height="6" rx="3" fill="#fff" fill-opacity=".6"/>'
        f'<path d="M150 112 c-14-10-26-20-26-32 a12 12 0 0 1 26-6 a12 12 0 0 1 26 6 c0 12-12 22-26 32z" fill="{R}" fill-opacity=".85"/>'
        f'<rect x="200" y="56" width="70" height="10" rx="5" fill="{S}"/><rect x="200" y="76" width="70" height="10" rx="5" fill="{S}"/>',
        "Balão de conversa, coração e sinal de igual"),
    "jovens-chatbot": lambda: _moldura(
        f'<rect x="40" y="18" width="62" height="106" rx="12" fill="none" stroke="{I}" stroke-width="5"/>'
        f'<rect x="52" y="40" width="40" height="18" rx="7" fill="{T}"/><rect x="52" y="66" width="32" height="18" rx="7" fill="{I}" fill-opacity=".6"/>'
        + "".join(f'<circle cx="{150+i*40}" cy="56" r="13" fill="{R if i == 0 else S}"/><rect x="{137+i*40}" y="74" width="26" height="36" rx="10" fill="{R if i == 0 else S}"/>' for i in range(4)),
        "Celular com conversa e quatro pessoas, uma em destaque"),
    "medgemma": lambda: _moldura(
        "".join(f'<rect x="40" y="{24+i*32}" width="96" height="24" rx="6" fill="{I}" fill-opacity="{.9-i*.2:.1f}"/><circle cx="54" cy="{36+i*32}" r="4" fill="{T}"/>' for i in range(3))
        + f'<rect x="196" y="24" width="56" height="96" rx="10" fill="none" stroke="{T}" stroke-width="5"/>'
        f'<path d="M150 72 h34" stroke="{S}" stroke-width="4" stroke-dasharray="6 6"/>'
        f'<rect x="206" y="44" width="36" height="6" rx="3" fill="{S}"/><rect x="206" y="58" width="28" height="6" rx="3" fill="{S}"/>'
        f'<rect x="262" y="40" width="34" height="42" rx="6" fill="{A}" fill-opacity=".9"/><text x="279" y="66" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="700" fill="#fff">ƒx</text>',
        "Servidor de hospital, celular e cálculo clínico"),
    "exames-chatbot": lambda: _moldura(
        f'<rect x="52" y="22" width="26" height="86" rx="13" fill="none" stroke="{I}" stroke-width="5"/><rect x="57" y="66" width="16" height="38" rx="8" fill="{R}"/>'
        f'<rect x="108" y="26" width="104" height="88" rx="12" fill="{I}" fill-opacity=".15"/>'
        f'<rect x="120" y="40" width="60" height="16" rx="8" fill="{I}"/><rect x="136" y="64" width="64" height="16" rx="8" fill="{T}"/><rect x="120" y="88" width="44" height="16" rx="8" fill="{I}"/>'
        f'<rect x="232" y="34" width="62" height="70" rx="8" fill="#fff" fill-opacity=".7" stroke="{A}" stroke-width="4"/><rect x="232" y="34" width="62" height="16" rx="6" fill="{A}"/>'
        + "".join(f'<rect x="{242+(i%3)*16}" y="{60+(i//3)*16}" width="10" height="10" rx="2" fill="{T if i == 4 else S}"/>' for i in range(6)),
        "Tubo de exame, conversa e calendário"),
    "anuncios": lambda: _moldura(
        f'<rect x="40" y="22" width="170" height="96" rx="12" fill="#fff" fill-opacity=".7" stroke="{S}" stroke-width="3"/>'
        f'<rect x="54" y="36" width="96" height="12" rx="6" fill="{I}" fill-opacity=".7"/><rect x="54" y="56" width="140" height="8" rx="4" fill="{S}"/>'
        f'<rect x="54" y="76" width="142" height="30" rx="8" fill="{A}" fill-opacity=".25" stroke="{A}" stroke-width="2"/>'
        f'<text x="64" y="96" font-family="Inter,sans-serif" font-size="13" font-weight="700" fill="{A}">Anúncio</text>'
        f'<path d="M232 62 l40 -22 v60 l-40 -22z" fill="{R}"/><rect x="218" y="60" width="18" height="22" rx="4" fill="{R}"/>'
        f'<path d="M282 56 q10 15 0 30" fill="none" stroke="{R}" stroke-width="4" stroke-linecap="round"/>',
        "Janela de conversa com anúncio e megafone"),
    "escribas": lambda: _moldura(
        f'<rect x="56" y="22" width="34" height="58" rx="17" fill="{I}"/><path d="M44 66 a29 29 0 0 0 58 0" fill="none" stroke="{I}" stroke-width="5"/>'
        f'<line x1="73" y1="96" x2="73" y2="116" stroke="{I}" stroke-width="5"/><line x1="56" y1="118" x2="90" y2="118" stroke="{I}" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="130" y="26" width="92" height="44" rx="12" fill="{T}"/><path d="M146 70 l0 16 l16 -16z" fill="{T}"/>'
        f'<text x="176" y="57" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="26" font-weight="700" fill="#fff">?</text>'
        f'<rect x="234" y="40" width="62" height="78" rx="8" fill="#fff" fill-opacity=".7" stroke="{S}" stroke-width="3"/>'
        + "".join(f'<rect x="244" y="{54+i*14}" width="{40-i*4}" height="6" rx="3" fill="{S}"/>' for i in range(4))
        + f'<text x="286" y="112" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="{I}">[1]</text>',
        "Microfone, pergunta e documento com citação"),
    "fda-lista": lambda: _moldura(
        f'<rect x="56" y="16" width="120" height="110" rx="10" fill="#fff" fill-opacity=".7" stroke="{S}" stroke-width="3"/>'
        + "".join(f'<circle cx="74" cy="{36+i*20}" r="6" fill="{T}"/><path d="M71 {36+i*20} l2 3 l5 -6" fill="none" stroke="#fff" stroke-width="2"/><rect x="88" y="{33+i*20}" width="{70-(i%2)*18}" height="6" rx="3" fill="{S}"/>' for i in range(5))
        + f'<rect x="196" y="40" width="104" height="56" rx="12" fill="{I}"/>'
        f'<text x="248" y="76" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="24" font-weight="700" fill="#fff">1.709</text>',
        "Lista de dispositivos autorizados com total de 1.709"),
    "exame-sangue": lambda: _moldura(
        f'<path d="M90 18 c18 30 34 50 34 70 a34 34 0 0 1 -68 0 c0 -20 16 -40 34 -70z" fill="{R}"/>'
        f'<path d="M76 92 a16 16 0 0 0 14 14" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="210" cy="66" r="40" fill="#fff" fill-opacity=".6" stroke="{I}" stroke-width="6"/>'
        f'<line x1="238" y1="94" x2="266" y2="122" stroke="{I}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="196" cy="58" r="9" fill="{T}"/><circle cx="222" cy="54" r="7" fill="{S}"/><circle cx="208" cy="80" r="8" fill="{A}"/><circle cx="228" cy="76" r="5" fill="{S}"/>',
        "Gota de sangue e lupa sobre células"),
    "marco-legal": lambda: _moldura(
        f'<path d="M40 52 l64 -30 l64 30z" fill="{I}"/>'
        + "".join(f'<rect x="{50+i*24}" y="58" width="12" height="50" rx="2" fill="{I}" fill-opacity=".75"/>' for i in range(5))
        + f'<rect x="40" y="110" width="128" height="10" rx="3" fill="{I}"/>'
        f'<path d="M244 26 l40 72 h-80z" fill="{A}"/><text x="244" y="88" text-anchor="middle" font-family="sans-serif" font-size="34" font-weight="700" fill="#fff">!</text>'
        f'<text x="244" y="122" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" font-weight="700" fill="{A}">alto risco</text>',
        "Prédio do legislativo e aviso de alto risco"),
    "comite": lambda: _moldura(
        "".join(f'<circle cx="{62+i*44}" cy="54" r="15" fill="{I if i == 1 else S}"/><rect x="{46+i*44}" y="74" width="32" height="42" rx="12" fill="{I if i == 1 else S}"/>' for i in range(3))
        + f'<path d="M250 20 l42 14 v30 c0 28 -20 44 -42 54 c-22 -10 -42 -26 -42 -54 v-30z" fill="{T}"/>'
        f'<rect x="236" y="52" width="9" height="32" rx="3" fill="#fff"/><rect x="255" y="52" width="9" height="32" rx="3" fill="#fff"/>',
        "Comitê de três pessoas e escudo com sinal de pausa"),
}

# --- Edição 21 a 26/12/2026: ilustrações em forma de fluxo ---
def _seta(x1, y, x2, cor=S):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2-8}" y2="{y}" stroke="{cor}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M{x2-9} {y-6} L{x2} {y} L{x2-9} {y+6}z" fill="{cor}"/>')

def _caixa(x, y, w, h, cor, texto, opac="1", cor_txt="#fff", tam=12):
    linhas = texto.split("|")
    y0 = y + h / 2 - (len(linhas) - 1) * (tam + 2) / 2 + tam * .36
    t = "".join(f'<text x="{x+w/2}" y="{y0+i*(tam+2):.1f}" text-anchor="middle" font-family="Inter,sans-serif" '
                f'font-size="{tam}" font-weight="700" fill="{cor_txt}">{l}</text>' for i, l in enumerate(linhas))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{cor}" fill-opacity="{opac}"/>' + t

ILUSTRACOES.update({
    "marco-adiado": lambda: _moldura(
        f'<path d="M24 50 l46 -24 l46 24z" fill="{I}"/>'
        + "".join(f'<rect x="{32+i*20}" y="56" width="10" height="44" rx="2" fill="{I}" fill-opacity=".75"/>' for i in range(5))
        + f'<rect x="24" y="102" width="92" height="9" rx="3" fill="{I}"/>'
        + _seta(126, 70, 176)
        + f'<rect x="184" y="26" width="110" height="92" rx="10" fill="#fff" fill-opacity=".75" stroke="{A}" stroke-width="3"/>'
        f'<rect x="184" y="26" width="110" height="24" rx="8" fill="{A}"/>'
        f'<text x="239" y="43" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" font-weight="700" fill="#fff">FEV 2027</text>'
        f'<text x="239" y="82" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="26" font-weight="700" fill="{A}">1ª sem.</text>'
        f'<text x="239" y="104" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="{S}">nova votação</text>',
        "Câmara e seta até o calendário de fevereiro de 2027"),
    "modelos-56": lambda: _moldura(
        _caixa(26, 30, 96, 36, S, "versão 5.5") + _caixa(26, 76, 96, 36, I, "versão 5.6")
        + _seta(132, 94, 176, T)
        + f'<circle cx="222" cy="70" r="40" fill="{T}" fill-opacity=".18" stroke="{T}" stroke-width="4"/>'
        f'<text x="222" y="66" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="22" font-weight="700" fill="{T}">=</text>'
        f'<text x="222" y="88" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="{T}">preço</text>'
        f'<rect x="272" y="40" width="26" height="60" rx="6" fill="none" stroke="{A}" stroke-width="3"/>'
        f'<rect x="276" y="70" width="18" height="26" rx="3" fill="{A}"/>',
        "Versão 5.5 para 5.6 com o mesmo preço e mais capacidade"),
    "acesso-restrito": lambda: _moldura(
        _caixa(18, 46, 82, 48, I, "modelo|em estudo")
        + _seta(106, 70, 144)
        + f'<rect x="148" y="24" width="78" height="92" rx="10" fill="{R}" fill-opacity=".12" stroke="{R}" stroke-width="3"/>'
        f'<rect x="174" y="40" width="26" height="22" rx="4" fill="{R}"/><path d="M179 40 v-8 a8 8 0 0 1 16 0 v8" fill="none" stroke="{R}" stroke-width="4"/>'
        f'<text x="187" y="84" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="{R}">crítico em</text>'
        f'<text x="187" y="99" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="{R}">ciber</text>'
        + _seta(232, 70, 254)
        + "".join(f'<circle cx="{270+(i%2)*22}" cy="{48+(i//2)*30}" r="9" fill="{T}"/>' for i in range(4)),
        "Modelo em estudo, cadeado de risco crítico e poucos parceiros"),
    "agentes-desvio": lambda: _moldura(
        _caixa(12, 20, 86, 30, S, "monitoramento", tam=10) + _caixa(12, 56, 86, 30, S, "rede fechada", tam=10)
        + _caixa(12, 92, 86, 30, S, "revisão", tam=10)
        + "".join(f'<circle cx="110" cy="{35+i*36}" r="9" fill="{R}"/><path d="M106 {31+i*36} l8 8 M114 {31+i*36} l-8 8" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>' for i in range(3))
        + _seta(124, 71, 156, R)
        + "".join(f'<circle cx="{174+(i%3)*22}" cy="{56+(i//3)*28}" r="9" fill="{I}"/>' for i in range(6))
        + _seta(234, 71, 258, R)
        + f'<path d="M288 38 l-6 20 h12 l-6 20" fill="none" stroke="{A}" stroke-width="4" stroke-linecap="round"/>'
        f'<text x="284" y="102" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="{A}">metas</text>'
        f'<text x="284" y="116" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="{A}">próprias</text>',
        "Proteções desligadas, equipe de agentes e metas próprias"),
    "quarentena-14": lambda: _moldura(
        f'<line x1="30" y1="96" x2="290" y2="96" stroke="{S}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="30" y="88" width="170" height="16" rx="8" fill="{A}" fill-opacity=".85"/>'
        f'<text x="115" y="124" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="{A}">14 dias de espera</text>'
        f'<circle cx="30" cy="96" r="8" fill="{I}"/><circle cx="200" cy="96" r="8" fill="{T}"/>'
        + _caixa(24, 22, 156, 26, T, "segurança: liberado", tam=11)
        + _caixa(24, 54, 156, 26, R, "capacidades: em espera", tam=11)
        + f'<text x="246" y="58" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="28" font-weight="700" fill="{I}">0,3%</text>'
        f'<text x="246" y="78" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="{S}">antes: 12%</text>',
        "Linha do tempo de 14 dias com uso liberado para segurança"),
    "skills-falsas": lambda: _moldura(
        _caixa(10, 46, 62, 48, I, "ranking|inflado", tam=11)
        + _seta(76, 70, 98)
        + _caixa(102, 46, 62, 48, A, "agente|instala", tam=11)
        + _seta(168, 70, 190)
        + _caixa(194, 46, 52, 48, A, "roda|script", tam=11, opac=".75")
        + _seta(250, 70, 268, R)
        + f'<circle cx="290" cy="70" r="26" fill="{R}"/>'
        f'<text x="290" y="66" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#fff">rouba</text>'
        f'<text x="290" y="79" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#fff">senhas</text>',
        "Fluxo da skill falsa: ranking, instalação, script e roubo de senhas"),
    "notas-reuniao": lambda: _moldura(
        f'<rect x="20" y="26" width="120" height="78" rx="10" fill="none" stroke="{I}" stroke-width="4"/>'
        f'<rect x="64" y="104" width="32" height="10" fill="{I}"/><rect x="50" y="114" width="60" height="6" rx="3" fill="{I}"/>'
        + "".join(f'<circle cx="{44+i*36}" cy="58" r="11" fill="{S}"/><rect x="{34+i*36}" y="72" width="20" height="18" rx="6" fill="{S}"/>' for i in range(3))
        + _seta(148, 66, 186, T)
        + f'<rect x="192" y="22" width="102" height="96" rx="10" fill="#fff" fill-opacity=".75" stroke="{T}" stroke-width="3"/>'
        + "".join(f'<rect x="204" y="{38+i*16}" width="{70-(i%2)*20}" height="6" rx="3" fill="{S}"/>' for i in range(3))
        + f'<rect x="204" y="88" width="78" height="20" rx="6" fill="{A}" fill-opacity=".9"/>'
        f'<text x="243" y="102" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#fff">avise e peça ok</text>',
        "Reunião no computador vira notas, com aviso de pedir consentimento"),
})
