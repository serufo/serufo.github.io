"""Seção extra da página da série (entra em GUIAS[slug] do gerar_series.py):
o roteiro em fluxo (5 perguntas + 4 passos) e as fontes conferidas."""
import html, importlib.util, os

_s = importlib.util.spec_from_file_location("episodios", os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodios.py"))
ep = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ep)
COR = "#0f9488"

PERGUNTAS = [
    ("1", "Se errar, o dano é baixo?", "sem atraso, troca de remédio ou diagnóstico perdido"),
    ("2", "Dá para conferir na fonte?", "prontuário, laudo, exame ou protocolo, em minutos"),
    ("3", "A ação depende de uma pessoa?", "sem prescrever, dar alta, classificar urgência ou enviar"),
    ("4", "Escopo e população estão escritos?", "objetivo, dados, exclusões, versão e uso proibido"),
    ("5", "O benefício é mensurável?", "linha de base definida e fluxo sem processo paralelo"),
]
PASSOS = [("1 fluxo", "uma tarefa, uma equipe"), ("Validação silenciosa", "em paralelo, sem afetar o cuidado"),
          ("Critérios de parada", "continuar, suspender, voltar ao manual"), ("Piloto supervisionado", "revisão obrigatória e medidas")]


def _svg():
    e = html.escape
    y0, alt, gap = 70, 52, 12
    s = [f'<svg class="roteiro-fluxo" viewBox="0 0 760 640" role="img" aria-label="Fluxo para escolher a primeira tarefa de IA: cinco perguntas e, se todas forem sim, quatro passos até o piloto" font-family="Inter,system-ui,sans-serif" font-size="13">',
         '<defs><marker id="rseta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#94a3b8"/></marker></defs>',
         f'<rect x="230" y="10" width="300" height="40" rx="20" fill="{COR}"/><text x="380" y="35" text-anchor="middle" fill="#fff" font-weight="700">Tarefa candidata</text>']
    for i, (n, p, d) in enumerate(PERGUNTAS):
        y = y0 + i * (alt + gap)
        s.append(f'<path d="M380 {y - gap}V{y}" stroke="#94a3b8" stroke-width="1.25" marker-end="url(#rseta)"/>')
        s.append(f'<rect x="150" y="{y}" width="460" height="{alt}" rx="10" fill="var(--bg-card,#fff)" stroke="#94a3b8" stroke-width="1.25"/>')
        s.append(f'<circle cx="176" cy="{y + alt / 2}" r="14" fill="{COR}"/><text x="176" y="{y + alt / 2 + 5}" text-anchor="middle" fill="#fff" font-weight="700">{n}</text>')
        s.append(f'<text x="200" y="{y + 22}" fill="currentColor" font-weight="600">{e(p)}</text>')
        s.append(f'<text x="200" y="{y + 40}" fill="currentColor" opacity=".7" font-size="11.5">{e(d)}</text>')
        s.append(f'<path d="M610 {y + alt / 2}H660" stroke="#e11d48" stroke-width="1.25" marker-end="url(#rseta)"/>')
        s.append(f'<text x="630" y="{y + alt / 2 - 6}" text-anchor="middle" fill="#e11d48" font-size="11">não</text>')
    yf = y0 + 5 * (alt + gap) - gap
    s.append(f'<rect x="664" y="{y0}" width="84" height="{yf - y0}" rx="10" fill="rgba(225,29,72,.08)" stroke="#e11d48" stroke-width="1.25"/>')
    s.append(f'<text x="706" y="{(y0 + yf) / 2 - 8}" text-anchor="middle" fill="#e11d48" font-weight="600" font-size="12">fica para</text>')
    s.append(f'<text x="706" y="{(y0 + yf) / 2 + 10}" text-anchor="middle" fill="#e11d48" font-weight="600" font-size="12">depois</text>')
    s.append(f'<path d="M380 {yf}V{yf + 26}" stroke="#94a3b8" stroke-width="1.25" marker-end="url(#rseta)"/>')
    s.append(f'<text x="396" y="{yf + 18}" fill="currentColor" opacity=".7" font-size="11.5">5 vezes sim</text>')
    yp = yf + 30
    for i, (p, d) in enumerate(PASSOS):
        x = 12 + i * 188
        s.append(f'<rect x="{x}" y="{yp}" width="172" height="64" rx="10" fill="rgba(15,148,136,.10)" stroke="{COR}" stroke-width="1.5"/>')
        s.append(f'<text x="{x + 86}" y="{yp + 27}" text-anchor="middle" fill="currentColor" font-weight="600">{e(p)}</text>')
        s.append(f'<text x="{x + 86}" y="{yp + 46}" text-anchor="middle" fill="currentColor" opacity=".7" font-size="11">{e(d)}</text>')
        if i < 3:
            s.append(f'<path d="M{x + 172} {yp + 32}H{x + 186}" stroke="#94a3b8" stroke-width="1.25" marker-end="url(#rseta)"/>')
    s.append('</svg>')
    return "".join(s)


def _fontes():
    usadas = []
    for e in ep.EPISODIOS:
        for f in e["fontes"]:
            if f not in usadas:
                usadas.append(f)
    itens = []
    for k in usadas:
        ref = ep.REF[k]
        doi = ref.rsplit("doi:", 1)[1]
        txt = html.escape(ref.rsplit(" doi:", 1)[0])
        itens.append(f'<li>{txt} <a href="https://doi.org/{doi}" rel="noopener">doi:{doi}</a></li>')
    return "\n".join(itens)


def secao():
    return f"""
  <section class="roteiro" id="roteiro">
    <style>
    .roteiro{{border:2px solid {COR};border-radius:16px;padding:28px;margin:8px 0 40px;background:rgba(15,148,136,.05)}}
    .roteiro h2{{margin-top:0}} .roteiro .roteiro-fluxo{{display:block;width:100%;height:auto;max-width:760px;margin:12px auto 0}}
    .roteiro p{{max-width:70ch}}
    .fontes-serie{{margin:0 0 40px}} .fontes-serie ol{{padding-left:1.4em;font-size:.92rem}} .fontes-serie li{{margin:6px 0;overflow-wrap:anywhere}}
    </style>
    <h2>O roteiro da série em um fluxo</h2>
    <p>Uma tarefa só serve para começar se passar pelas cinco perguntas. Se alguma resposta for não, ela fica para uma fase mais madura. Se todas forem sim, são quatro passos até o piloto.</p>
    {_svg()}
  </section>
  <section class="fontes-serie" id="fontes">
    <h2>Fontes</h2>
    <p class="serie-desc">Texto próprio, com base nestes artigos. Cada episódio traz as suas fontes em "Sobre este episódio".</p>
    <ol>
{_fontes()}
    </ol>
  </section>"""


def descricoes():
    """pasta -> texto do 'Sobre este episódio' (legenda + fontes + hashtags)."""
    out = {}
    for e in ep.EPISODIOS:
        pasta = f"serie-{ep.SLUG}/episodio-{e['n']:02d}"
        fontes = "; ".join(ep.CURTA[k] for k in e["fontes"])
        out[pasta] = f"{e['legenda']}\n\nFontes: {fontes}.\n\n{ep.CONVITE}\n\n{ep.HASHTAGS}"
    return out
