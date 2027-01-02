"""Ilustrações próprias (SVG 200x100, fundo escuro) para cada slide da série
Como escolher uma tarefa clínica de baixo risco para iniciar a implantação de IA?
I[(episódio, slide)] -> svg, para os slides 1 a 6. O slide 7 usa o selo (no gerador).
"""
import importlib.util, os

_s = importlib.util.spec_from_file_location("ilustracoes_base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ilustracoes_base.py"))
_b = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_b)
svg, t, seta, caixa, doc, pessoa, robo, check, xis, lupa, linha_etapas, barras = (
    _b.svg, _b.t, _b.seta, _b.caixa, _b.doc, _b.pessoa, _b.robo, _b.check, _b.xis, _b.lupa, _b.linha_etapas, _b.barras)
OURO, OURO2, CLARO, CINZA, ESC, VERM, VERDE, AZUL, ROXO = (
    _b.OURO, _b.OURO2, _b.CLARO, _b.CINZA, _b.ESC, _b.VERM, _b.VERDE, _b.AZUL, _b.ROXO)
AMB = "#fbbf24"


def escudo(x, y, e=1, cor=OURO):
    return (f'<path d="M{x} {y - 16 * e}L{x + 14 * e} {y - 10 * e}V{y + 2 * e}C{x + 14 * e} {y + 12 * e} {x + 6 * e} {y + 18 * e} {x} {y + 21 * e}'
            f'C{x - 6 * e} {y + 18 * e} {x - 14 * e} {y + 12 * e} {x - 14 * e} {y + 2 * e}V{y - 10 * e}Z" fill="{ESC}" stroke="{cor}" stroke-width="1.6"/>')


def cruz(x, y, e=1, cor=OURO):
    return f'<path d="M{x - 6 * e} {y}H{x + 6 * e}M{x} {y - 6 * e}V{y + 6 * e}" stroke="{cor}" stroke-width="{3 * e}" stroke-linecap="round"/>'


def botao(x, y, rot, cor=VERM, w=44):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="16" rx="8" fill="{cor}"/>'
            + t(x + w / 2, y + 11, rot, 7, "#0b0e14", peso=700))


def etiqueta(x, y, rot, cor=AMB, w=40):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="3" fill="none" stroke="{cor}" stroke-width="1.1" stroke-dasharray="2 1.5"/>'
            + t(x + w / 2, y + 8.5, rot, 6.5, cor, peso=700))


def lista(itens, x=60, y0=22, passo=14, marca="check", tam=7.5, cor=CLARO):
    s = ""
    for i, it in enumerate(itens):
        y = y0 + i * passo
        if marca == "check":
            m = check(x, y, e=.7)
        elif marca == "xis":
            m = xis(x, y, e=.7)
        else:
            m = f'<circle cx="{x}" cy="{y}" r="2.5" fill="{OURO}"/>'
        s += m + t(x + 9, y + 2.6, it, tam, cor, "start")
    return s


def quatro(destaque=None):
    """Os quatro critérios da primeira tarefa (ep. 3)."""
    rot = [("Delimitada", "□"), ("Conferível", "✓"), ("Reversível", "↺"), ("Sem decisão", "⊘")]
    s = ""
    for i, (r, g) in enumerate(rot):
        x = 10 + i * 47
        on = destaque in (None, i)
        cor = OURO if on else CINZA
        fundo = OURO if destaque == i else ESC
        s += f'<rect x="{x}" y="22" width="40" height="40" rx="8" fill="{fundo}" stroke="{cor}" stroke-width="1.4"/>'
        s += t(x + 20, 49, g, 20, "#0b0e14" if destaque == i else cor, peso=700)
        s += t(x + 20, 78, r, 7, CLARO if on else CINZA)
    return s


def escada(destaque=None, ate=None, letra="A"):
    """Gradiente de autonomia A0 a A4 (ep. 6)."""
    s = ""
    for i in range(5):
        x, h = 22 + i * 32, 14 + i * 14
        on = ate is None or i <= ate
        borda = OURO if on else CINZA
        fundo = OURO if destaque == i else ESC
        s += f'<rect x="{x}" y="{88 - h}" width="28" height="{h}" rx="3" fill="{fundo}" stroke="{borda}" stroke-width="1.2"/>'
        s += t(x + 14, 84 - h, f"{letra}{i}", 7.5, CLARO if on else CINZA, peso=700)
    return s


def ficha(destaque=None):
    itens = ["Objetivo", "Usuários", "Dados", "Exclusões", "Limites", "Versão", "Uso proibido"]
    s = '<rect x="56" y="6" width="88" height="90" rx="6" fill="#2a313b" stroke="#9aa4b1" stroke-width="1.2"/>'
    for i, it in enumerate(itens):
        y = 18 + i * 11.2
        on = destaque is None or it in destaque
        s += f'<rect x="64" y="{y - 5}" width="6" height="6" rx="1.5" fill="{OURO if on else "none"}" stroke="{OURO if on else CINZA}" stroke-width="1"/>'
        s += t(76, y + 1, it, 7, CLARO if on else CINZA, "start", 600 if on else 500)
    return s


def passos(destaque=None):
    return linha_etapas(["1 fluxo", "silenciosa", "critérios", "piloto"], destaque, y=34)


def quadro4(destaque=None):
    itens = [("Documentação", AZUL), ("Decisão", ROXO), ("Imagem", OURO), ("Educação", AMB)]
    s = ""
    for i, (r, c) in enumerate(itens):
        x, y = 28 + (i % 2) * 76, 8 + (i // 2) * 44
        on = destaque is None or i in destaque
        s += caixa(x, y, 68, 38, r, c if on else CINZA, 7.5)
        if destaque and i in destaque:
            s += f'<rect x="{x}" y="{y}" width="68" height="38" rx="5" fill="{c}" opacity=".18"/>'
    return s


I = {}

# Ep. 1: apoio, não substituta
I[1, 1] = svg(pessoa(70, 34, CLARO, 1.5) + robo(140, 48, OURO, 1.2) + seta(124, 50, 92, 50, OURO2)
              + t(70, 84, "decide", 8, CLARO, peso=700) + t(140, 84, "apoia", 8, OURO2, peso=700))
I[1, 2] = svg(caixa(20, 28, 48, 32, "Tarefa", OURO) + caixa(76, 28, 48, 32, "Para quem", OURO) + caixa(132, 28, 48, 32, "Limite", OURO)
              + t(100, 84, "uma pergunta clara por uso", 7.5, CINZA))
I[1, 3] = svg(doc(34, 24, "artigo", CINZA) + seta(72, 43, 122, 43, OURO) + t(97, 36, "?", 12, AMB, peso=800)
              + '<rect x="128" y="22" width="44" height="40" rx="4" fill="#2a313b" stroke="#2dd4bf" stroke-width="1.3"/>'
              + cruz(150, 42, 1.2) + t(150, 74, "seu hospital", 7, CINZA))
I[1, 4] = svg(robo(50, 40, AZUL) + t(50, 66, "sugere", 7.5, CINZA) + seta(68, 40, 118, 40, OURO)
              + pessoa(140, 28, CLARO, 1.3) + t(140, 66, "decide e responde", 7.5, OURO2, peso=700))
I[1, 5] = svg("".join(f'<circle cx="{58 + (i % 2) * 84}" cy="{30 + (i // 2) * 40}" r="15" fill="none" stroke="{c}" stroke-width="2"/>'
                      + t(58 + (i % 2) * 84, 33 + (i // 2) * 40, r, 6.8, CLARO) for i, (r, c) in
                      enumerate([("tarefa", OURO), ("fluxo", AZUL), ("treino", ROXO), ("confiar", AMB)]))
              + t(100, 53, "140", 14, OURO2, peso=800) + t(100, 62, "estudos", 6.5, CINZA))
I[1, 6] = svg("".join(f'<rect x="{12 + i * 15}" y="40" width="11" height="20" rx="3" fill="{OURO if i < 3 else ESC}" stroke="{OURO}" stroke-width="1"/>'
                      for i in range(12)) + t(100, 30, "12 episódios", 9, CLARO, peso=700)
              + t(100, 76, "critérios · exemplos · o que evitar · como avançar", 6.8, CINZA))

# Ep. 2: onde ajuda e evidência
I[2, 1] = svg(quadro4())
I[2, 2] = svg(doc(40, 22, "rascunho", AZUL) + seta(76, 41, 112, 41, OURO) + pessoa(140, 30, CLARO, 1.1) + check(160, 26, e=.8)
              + t(140, 76, "revisão", 7, CINZA))
I[2, 3] = svg(quadro4([1]))
I[2, 4] = svg(quadro4([2, 3]))
I[2, 5] = svg(barras([(22, 31, "só técnico", "22", CINZA), (3, 31, "utilidade", "3", OURO), (4, 31, "prospectivo", "4", AZUL)],
                     base=80, alt=58, x0=36, larg=30, gap=26) + t(100, 97, "de 31 estudos", 7, CINZA))
I[2, 6] = svg(barras([(3, 31, "utilidade", "3", OURO), (0.01, 31, "desfecho", "0", VERM)], base=80, alt=58, x0=52, larg=30, gap=40)
              + t(170, 40, "!", 20, AMB, peso=800) + t(170, 56, "erros e", 6.8, CINZA) + t(170, 64, "omissões", 6.8, CINZA))

# Ep. 3: os quatro critérios
I[3, 1] = svg(quatro())
I[3, 2] = svg(quatro(0))
I[3, 3] = svg(quatro(1))
I[3, 4] = svg(quatro(2))
I[3, 5] = svg(quatro(3))
I[3, 6] = svg(escada(destaque=1, ate=1, letra="N")
              + t(22, 20, "nível 1: rascunho,", 7, OURO2, "start", 700) + t(22, 29, "resumo e busca", 6.8, CINZA, "start"))

# Ep. 4: dano
I[4, 1] = svg(escudo(100, 46, 1.9) + cruz(100, 48, 1.3))
I[4, 2] = svg(lista(["atraso relevante", "prescrição inadequada", "diagnóstico perdido", "prioridade trocada", "aviso perigoso ao paciente"],
                    x=52, y0=16, passo=16, marca="xis"))
I[4, 3] = svg('<rect x="40" y="18" width="60" height="60" rx="6" fill="#2a313b" stroke="#2dd4bf" stroke-width="1.3"/>'
              + "".join(f'<rect x="{46 + (i % 4) * 13}" y="{34 + (i // 4) * 13}" width="9" height="9" rx="2" fill="{OURO if i == 5 else "#3b4452"}"/>' for i in range(12))
              + '<path d="M40 30H100" stroke="#2dd4bf" stroke-width="1.3"/>'
              + t(142, 44, "o erro", 8, CLARO) + t(142, 56, "custa tempo", 8, OURO2, peso=700))
I[4, 4] = svg(doc(42, 20, "", AZUL) + etiqueta(36, 64, "RASCUNHO", AMB, 42) + seta(82, 40, 118, 40, OURO)
              + pessoa(140, 28, CLARO, 1.1) + t(140, 70, "revisa e assina", 7, CINZA))
I[4, 5] = svg(barras([(30, 60, "jan", "", AZUL), (42, 60, "fev", "", AZUL), (26, 60, "mar", "", AZUL), (55, 60, "abr", "", OURO)],
                     base=80, alt=56, x0=30, larg=22, gap=14) + lupa(160, 40, 12) + t(164, 80, "padrões", 7, CINZA))
I[4, 6] = svg(robo(30, 50, VERM) + seta(44, 50, 84, 50, VERM) + '<rect x="90" y="32" width="6" height="36" rx="2" fill="#2dd4bf"/>'
              + t(93, 82, "alguém vê?", 6.8, OURO2) + seta(100, 50, 142, 50, CINZA) + pessoa(162, 38, CINZA, 1.1))

# Ep. 5: conferir na fonte
I[5, 1] = svg(doc(30, 24, "resultado", AZUL) + lupa(92, 42, 13) + doc(136, 24, "prontuário", OURO))
I[5, 2] = svg(caixa(14, 34, 56, 30, "conferir", OURO) + check(70, 34, e=.9) + t(100, 56, "≠", 20, CINZA, peso=800)
              + caixa(130, 34, 56, 30, "refazer", CINZA) + xis(186, 34, e=.9))
I[5, 3] = svg("".join(f'<path d="M30 {24 + i * 16}H110" stroke="{CLARO}" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
                      + f'<rect x="120" y="{18 + i * 16}" width="50" height="11" rx="3" fill="none" stroke="{OURO}" stroke-width="1"/>'
                      + t(145, 26 + i * 16, ["prontuário", "laudo", "diretriz", "exame"][i], 6.5, OURO2) for i in range(4)))
I[5, 4] = svg(doc(84, 14, "", AZUL, 34, 44) + etiqueta(76, 64, "RASCUNHO", AMB, 50) + seta(130, 40, 160, 40, OURO) + check(172, 40))
I[5, 5] = svg("".join(check(24 + i * 22, 40, e=.8) for i in range(6)) + xis(156, 40, e=.8)
              + '<path d="M146 54L166 54" stroke="#fbbf24" stroke-width="2"/>' + t(156, 66, "passou", 7, AMB, peso=700)
              + t(80, 66, "revisão no automático", 7, CINZA))
I[5, 6] = svg(t(100, 30, "cada informação", 9, CLARO) + seta(100, 38, 100, 58, OURO) + t(100, 74, "tem onde conferir?", 9, OURO2, peso=700))

# Ep. 6: sem autonomia
I[6, 1] = svg(robo(60, 46, AZUL, 1.2) + t(60, 80, "prepara", 7.5, CINZA) + seta(80, 46, 116, 46, OURO)
              + pessoa(140, 34, CLARO, 1.2) + t(140, 80, "age", 7.5, OURO2, peso=700))
I[6, 2] = svg(lista(["prescrever", "mudar medicação", "dar alta"], x=16, y0=28, passo=18, marca="xis")
              + lista(["classificar urgência", "enviar mensagem", "ação irreversível"], x=102, y0=28, passo=18, marca="xis"))
I[6, 3] = svg(escada(destaque=1, ate=1) + t(22, 20, "subir é", 7, CINZA, "start") + t(22, 29, "opcional", 7, OURO2, "start", 700))
I[6, 4] = svg(robo(36, 46, AZUL) + seta(52, 46, 86, 46, CINZA) + escudo(104, 44, 1.1) + check(104, 46, e=.8)
              + seta(122, 46, 156, 46, OURO) + t(172, 49, "ação", 8, CLARO) + t(104, 84, "autorização caso a caso", 7, CINZA))
I[6, 5] = svg(botao(18, 30, "Corrigir", AZUL) + botao(78, 30, "Rejeitar", AMB) + botao(138, 30, "Parar", VERM)
              + seta(100, 52, 100, 70, CINZA) + t(100, 84, "voltar ao fluxo manual", 7.5, OURO2, peso=700))
I[6, 6] = svg(robo(50, 46, CINZA) + '<path d="M38 34L62 58M62 34L38 58" stroke="#f43f5e" stroke-width="2.5"/>'
              + seta(76, 46, 112, 46, OURO) + pessoa(136, 30, CLARO, 1.1) + doc(152, 30, "", OURO, 20, 26)
              + t(144, 80, "a equipe assume", 7.5, CINZA))

# Ep. 7: ficha e escopo
I[7, 1] = svg(ficha())
I[7, 2] = svg(ficha())
I[7, 3] = svg(ficha(["Dados"]) + '<rect x="154" y="34" width="32" height="26" rx="4" fill="none" stroke="#fbbf24" stroke-width="1.3"/>'
              + t(170, 50, "LGPD", 7.5, AMB, peso=700))
I[7, 4] = svg(ficha(["Uso proibido"]) + xis(170, 46))
I[7, 5] = svg("".join(pessoa(32 + i * 34, 34, CINZA, .9) for i in range(5))
              + '<rect x="10" y="22" width="180" height="40" rx="8" fill="none" stroke="#f43f5e" stroke-width="1.3" stroke-dasharray="4 3"/>'
              + t(100, 80, "fora do primeiro teste", 8, VERM, peso=700))
I[7, 6] = svg(caixa(22, 34, 52, 26, "v 1.0", OURO) + check(74, 34, e=.8) + seta(80, 47, 118, 47, CINZA)
              + caixa(124, 34, 52, 26, "v 1.1", AMB) + t(150, 74, "validar de novo", 7, AMB, peso=700))

# Ep. 8: benefício mensurável
I[8, 1] = svg('<path d="M20 80H180" stroke="#9aa4b1"/><path d="M20 80V16" stroke="#9aa4b1"/>'
              + '<path d="M22 40H80" stroke="#9aa4b1" stroke-width="2" stroke-dasharray="4 3"/>' + t(51, 34, "linha de base", 6.8, CINZA)
              + '<path d="M80 40L110 46L140 58L178 62" stroke="#2dd4bf" stroke-width="3" fill="none"/>'
              + '<path d="M80 16V80" stroke="#fbbf24" stroke-width="1"/>' + t(80, 92, "piloto", 7, AMB))
I[8, 2] = svg(lista(["tempo de documentação", "omissões", "erros factuais", "taxa de revisão"], x=44, y0=20, passo=18, marca="ponto"))
I[8, 3] = svg(lista(["carga de trabalho", "aceitação da equipe", "eventos adversos"], x=36, y0=26, passo=20, marca="ponto")
              + pessoa(168, 44, OURO2, 1.1))
I[8, 4] = svg(barras([(40, 50, "habitual", "", CINZA), (30, 50, "com IA", "", OURO)], base=80, alt=56, x0=60, larg=30, gap=30)
              + t(100, 96, "comparar, não isolar", 7, CINZA))
I[8, 5] = svg(linha_etapas(["antes", "IA", "revisa", "fim"], None, y=20)
              + '<path d="M60 70H150" stroke="#f43f5e" stroke-width="1.5" stroke-dasharray="3 3"/>' + t(105, 82, "processo paralelo", 6.8, VERM))
I[8, 6] = svg('<path d="M60 56C60 36 82 30 90 44C98 30 120 36 120 56C120 70 90 84 90 84C90 84 60 70 60 56Z" fill="none" stroke="#fbbf24" stroke-width="2"/>'
              + t(90, 96, "gostar", 7, AMB) + t(140, 60, "≠", 16, CINZA, peso=800) + check(170, 52) + t(170, 74, "provar", 7, OURO2))

# Ep. 9: bons exemplos e evitar
I[9, 1] = svg(caixa(14, 18, 80, 64, "", VERDE) + t(54, 36, "começar", 8, OURO2, peso=700)
              + "".join(check(54, 50 + i * 12, e=.55) for i in range(3))
              + caixa(106, 18, 80, 64, "", VERM) + t(146, 36, "depois", 8, VERM, peso=700)
              + "".join(xis(146, 50 + i * 12, e=.55) for i in range(3)))
I[9, 2] = svg(doc(36, 24, "evolução", AZUL) + doc(84, 24, "carta", AZUL) + doc(132, 24, "sumário", OURO))
I[9, 3] = svg(_b.cilindro(34, 30, 30, 36, ROXO) + seta(70, 48, 96, 48, CINZA) + doc(100, 28, "auditoria", OURO, 26, 34)
              + doc(146, 28, "diretriz", AZUL, 26, 34) + t(159, 22, "fonte", 6.5, OURO2))
I[9, 4] = svg('<path d="M30 30V56M22 44C22 60 38 60 38 44" stroke="#60a5fa" stroke-width="2" fill="none"/>'
              + '<rect x="26" y="22" width="8" height="18" rx="4" fill="#60a5fa"/>' + seta(46, 44, 76, 44, CINZA)
              + doc(80, 26, "transcrição", AZUL, 26, 34) + '<rect x="132" y="24" width="44" height="40" rx="4" fill="#2a313b" stroke="#2dd4bf" stroke-width="1.3"/>'
              + '<path d="M132 34H176" stroke="#2dd4bf"/>' + t(154, 54, "09h", 9, OURO2, peso=700) + t(154, 76, "agenda", 7, CINZA))
I[9, 5] = svg(lista(["triagem de emergência", "diagnóstico", "ajuste de medicamento", "estratificação para tratar"],
                    x=46, y0=20, passo=18, marca="xis"))
I[9, 6] = svg(lista(["previsão de deterioração", "orientação direta ao paciente", "o que atrase o cuidado"],
                    x=36, y0=28, passo=20, marca="xis"))

# Ep. 10: uso pretendido e validação local
I[10, 1] = svg(doc(30, 24, "artigo", CINZA) + t(45, 16, "AUC 0,95", 7, CINZA) + seta(70, 43, 124, 43, OURO)
               + '<rect x="128" y="24" width="44" height="40" rx="4" fill="#2a313b" stroke="#2dd4bf" stroke-width="1.3"/>'
               + cruz(150, 44, 1.1) + t(150, 16, "aqui?", 8, AMB, peso=700))
I[10, 2] = svg(linha_etapas(["problema", "população", "decisão", "limites", "ação"], None, y=34))
I[10, 3] = svg('<rect x="24" y="26" width="52" height="40" rx="4" fill="#2a313b" stroke="#9aa4b1" stroke-width="1.2"/>' + t(50, 50, "externa", 7.5, CINZA)
               + seta(80, 46, 116, 46, OURO)
               + '<rect x="124" y="26" width="52" height="40" rx="4" fill="#2a313b" stroke="#2dd4bf" stroke-width="1.5"/>' + t(150, 50, "local", 8, OURO2, peso=700))
I[10, 4] = svg(barras([(50, 60, "geral", "", OURO), (52, 60, "adultos", "", OURO), (20, 60, "idosos", "", VERM), (48, 60, "setor B", "", OURO)],
                      base=80, alt=56, x0=26, larg=26, gap=18))
I[10, 5] = svg(caixa(16, 30, 76, 40, "", AMB) + t(54, 46, "falso positivo", 7.5, AMB, peso=700) + t(54, 58, "exame a mais", 6.8, CINZA)
               + caixa(108, 30, 76, 40, "", VERM) + t(146, 46, "falso negativo", 7.5, VERM, peso=700) + t(146, 58, "cuidado atrasa", 6.8, CINZA))
I[10, 6] = svg('<path d="M30 80H110V20" stroke="#9aa4b1" fill="none"/><path d="M30 80C40 30 70 22 110 20" stroke="#60a5fa" stroke-width="2.5" fill="none"/>'
               + t(70, 92, "AUC", 7, CINZA) + t(134, 56, "≠", 16, CINZA, peso=800) + pessoa(166, 38, OURO2, 1.1) + t(166, 76, "paciente", 7, CINZA))

# Ep. 11: integrar, monitorar, governar
I[11, 1] = svg(linha_etapas(["integrar", "monitorar", "governar"], None, y=34))
I[11, 2] = svg(linha_etapas(["integrar", "monitorar", "governar"], 0, y=14) + botao(24, 70, "Corrigir", AZUL, 46)
               + botao(77, 70, "Suspender", AMB, 46) + botao(130, 70, "Escalar", VERM, 46))
I[11, 3] = svg(linha_etapas(["integrar", "monitorar", "governar"], 1, y=8)
               + '<path d="M20 90L50 84L80 86L110 80L140 70L180 62" stroke="#fbbf24" stroke-width="2" fill="none"/>'
               + '<path d="M20 76H180" stroke="#2dd4bf" stroke-width="1" stroke-dasharray="3 3"/>' + t(180, 99, "deriva", 7, AMB, "end"))
I[11, 4] = svg(linha_etapas(["integrar", "monitorar", "governar"], 2, y=8) + escudo(60, 74, .9)
               + pessoa(100, 66, CLARO, .8) + t(100, 97, "responsável", 6, CINZA) + doc(130, 60, "", AZUL, 18, 24))
I[11, 5] = svg('<rect x="30" y="22" width="60" height="50" rx="6" fill="#0b0e14" stroke="#9aa4b1" stroke-width="1.3"/>'
               + t(60, 54, "?", 20, CINZA, peso=800) + seta(94, 47, 124, 47, VERM) + pessoa(146, 34, CINZA, 1.1)
               + t(146, 82, "não pega tudo", 7, VERM))
I[11, 6] = svg("".join(caixa(10 + i * 46, 30, 42, 36, r, OURO, 6.5) for i, r in enumerate(["conhecer", "tempo", "autoridade", "intervir"])))

# Ep. 12: roteiro final
I[12, 1] = svg('<circle cx="100" cy="50" r="32" fill="none" stroke="#2dd4bf" stroke-width="8"/>' + check(100, 50, e=2))
I[12, 2] = svg(passos(0))
I[12, 3] = svg(passos(1))
I[12, 4] = svg(passos(2))
I[12, 5] = svg(passos(3))
I[12, 6] = svg(escada(ate=1) + t(22, 16, "diagnóstico e tratamento:", 6.8, CINZA, "start")
               + t(22, 26, "validação prospectiva", 6.8, AMB, "start", 700))
