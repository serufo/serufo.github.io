"""Seção extra da página da série (entra em GUIAS[slug] do gerar_series.py):
o roteiro do estudo em fluxo, a conta do tempo líquido, o painel mínimo e as fontes conferidas."""
import html, importlib.util, os

_s = importlib.util.spec_from_file_location("episodios", os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodios.py"))
ep = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ep)
COR = "#0f9488"

ETAPAS = [("Linha de base", "mesmo profissional, mesmo tipo de consulta"),
          ("Implantação controlada", "sorteio, ondas ou série temporal"),
          ("Três medidas", "")]
MEDIDAS = [("Tempo líquido", "com IA, revisão e correção, menos o habitual", "#2563eb"),
           ("Qualidade e segurança", "auditoria cega, erros graves por 100 notas", "#059669"),
           ("Carga de trabalho", "NASA-TLX, revisão, fora do horário", "#d97706")]
PAINEL = [("Eficiência", "Minutos por nota e tempo líquido por consulta"),
          ("Segurança", "Erros graves e omissões por 100 notas"),
          ("Qualidade", "Completude, factualidade e adequação ao caso"),
          ("Carga", "NASA-TLX, tempo de revisão e trabalho fora do horário"),
          ("Operação", "Fechamento em 24 horas, falhas técnicas e taxa de uso"),
          ("Equidade", "Desempenho por idioma, especialidade, idade e complexidade")]


def _svg():
    e = html.escape
    s = ['<svg class="roteiro-fluxo" viewBox="0 0 760 600" role="img" aria-label="Fluxo do estudo: linha de base, implantação controlada, três medidas (tempo líquido, qualidade e segurança, carga) e a decisão: avançar se tudo estiver bem, ou pausar e voltar ao fluxo manual" font-family="Inter,system-ui,sans-serif" font-size="13">',
         '<defs><marker id="mseta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#94a3b8"/></marker></defs>']
    y = 10
    for i, (p, d) in enumerate(ETAPAS[:2]):
        s.append(f'<rect x="190" y="{y}" width="380" height="58" rx="12" fill="rgba(15,148,136,.10)" stroke="{COR}" stroke-width="1.5"/>')
        s.append(f'<circle cx="220" cy="{y + 29}" r="14" fill="{COR}"/><text x="220" y="{y + 34}" text-anchor="middle" fill="#fff" font-weight="700">{i + 1}</text>')
        s.append(f'<text x="246" y="{y + 25}" fill="currentColor" font-weight="600">{e(p)}</text>')
        s.append(f'<text x="246" y="{y + 44}" fill="currentColor" opacity=".7" font-size="11.5">{e(d)}</text>')
        s.append(f'<path d="M380 {y + 58}V{y + 84}" stroke="#94a3b8" stroke-width="1.25" marker-end="url(#mseta)"/>')
        y += 86
    s.append(f'<text x="380" y="{y + 12}" text-anchor="middle" fill="currentColor" font-weight="600">3. Medir as três coisas juntas</text>')
    y += 24
    for i, (p, d, c) in enumerate(MEDIDAS):
        x = 14 + i * 250
        s.append(f'<rect x="{x}" y="{y}" width="232" height="70" rx="12" fill="var(--bg-card,#fff)" stroke="{c}" stroke-width="2"/>')
        s.append(f'<text x="{x + 116}" y="{y + 30}" text-anchor="middle" fill="{c}" font-weight="700">{e(p)}</text>')
        s.append(f'<text x="{x + 116}" y="{y + 50}" text-anchor="middle" fill="currentColor" opacity=".75" font-size="11">{e(d)}</text>')
        s.append(f'<path d="M{x + 116} {y + 70}L380 {y + 116}" stroke="#94a3b8" stroke-width="1.25" marker-end="url(#mseta)"/>')
    y += 118
    s.append(f'<path d="M380 {y}L540 {y + 45}L380 {y + 90}L220 {y + 45}Z" fill="var(--bg-card,#fff)" stroke="#94a3b8" stroke-width="1.5"/>')
    s.append(f'<text x="380" y="{y + 41}" text-anchor="middle" fill="currentColor" font-weight="600">Critérios definidos</text>')
    s.append(f'<text x="380" y="{y + 58}" text-anchor="middle" fill="currentColor" font-weight="600">antes foram cumpridos?</text>')
    s.append(f'<path d="M220 {y + 45}H150V{y + 110}" stroke="#059669" stroke-width="1.5" fill="none" marker-end="url(#mseta)"/>')
    s.append(f'<text x="180" y="{y + 38}" text-anchor="middle" fill="#059669" font-size="12" font-weight="600">sim, todos</text>')
    s.append(f'<path d="M540 {y + 45}H610V{y + 110}" stroke="#e11d48" stroke-width="1.5" fill="none" marker-end="url(#mseta)"/>')
    s.append(f'<text x="580" y="{y + 38}" text-anchor="middle" fill="#e11d48" font-size="12" font-weight="600">não</text>')
    yb = y + 114
    s.append(f'<rect x="40" y="{yb}" width="220" height="60" rx="12" fill="rgba(5,150,105,.10)" stroke="#059669" stroke-width="1.5"/>')
    s.append(f'<text x="150" y="{yb + 26}" text-anchor="middle" fill="currentColor" font-weight="600">Avançar a implantação</text>')
    s.append(f'<text x="150" y="{yb + 44}" text-anchor="middle" fill="currentColor" opacity=".7" font-size="11">e seguir monitorando</text>')
    s.append(f'<rect x="500" y="{yb}" width="220" height="60" rx="12" fill="rgba(225,29,72,.08)" stroke="#e11d48" stroke-width="1.5"/>')
    s.append(f'<text x="610" y="{yb + 26}" text-anchor="middle" fill="currentColor" font-weight="600">Pausar e analisar a causa</text>')
    s.append(f'<text x="610" y="{yb + 44}" text-anchor="middle" fill="currentColor" opacity=".7" font-size="11">e voltar ao fluxo manual</text>')
    s.append('</svg>')
    return "".join(s)


def _painel():
    linhas = "".join(f"<tr><th>{html.escape(d)}</th><td>{html.escape(i)}</td></tr>" for d, i in PAINEL)
    return f'<table class="painel-min"><thead><tr><th>Domínio</th><th>Indicador principal</th></tr></thead><tbody>{linhas}</tbody></table>'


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
    .roteiro h2{{margin-top:0}} .roteiro h3{{margin:28px 0 8px}} .roteiro .roteiro-fluxo{{display:block;width:100%;height:auto;max-width:760px;margin:12px auto 0}}
    .roteiro p{{max-width:70ch}}
    .conta-liquida{{font:600 1.05rem/1.5 Inter,system-ui,sans-serif;border-left:4px solid {COR};padding:10px 16px;margin:10px 0;background:rgba(15,148,136,.08);border-radius:0 10px 10px 0;max-width:70ch}}
    .painel-min{{border-collapse:collapse;width:100%;max-width:760px;font-size:.95rem}} .painel-min th,.painel-min td{{text-align:left;padding:8px 10px;border-bottom:1px solid rgba(148,163,184,.35);vertical-align:top}}
    .painel-min thead th{{color:{COR}}}
    .fontes-serie{{margin:0 0 40px}} .fontes-serie ol{{padding-left:1.4em;font-size:.92rem}} .fontes-serie li{{margin:6px 0;overflow-wrap:anywhere}}
    </style>
    <h2>O roteiro da avaliação em um fluxo</h2>
    <p>Compare a IA com o fluxo habitual, meça tempo, qualidade e carga ao mesmo tempo, e decida com critérios escritos antes de começar.</p>
    {_svg()}
    <h3>A conta do tempo líquido</h3>
    <p class="conta-liquida">Tempo líquido = tempo com IA (documentar, revisar e corrigir) − tempo no fluxo habitual</p>
    <p>Resultado negativo indica economia. Zero é empate. Positivo quer dizer que a IA acrescentou trabalho.</p>
    <h3>Painel mínimo</h3>
    {_painel()}
  </section>
  <section class="fontes-serie" id="fontes">
    <h2>Fontes</h2>
    <p class="serie-desc">Texto próprio, com base nestes artigos. Cada episódio traz as suas fontes em "Sobre este episódio". Os episódios sem fonte tratam de método de avaliação.</p>
    <ol>
{_fontes()}
    </ol>
  </section>"""


def descricoes():
    """pasta -> texto do 'Sobre este episódio' (legenda + fontes + hashtags)."""
    out = {}
    for e in ep.EPISODIOS:
        pasta = f"serie-{ep.SLUG}/episodio-{e['n']:02d}"
        partes = [e["legenda"]]
        if e["fontes"]:
            partes.append("Fontes: " + "; ".join(ep.CURTA[k] for k in e["fontes"]) + ".")
        partes += [ep.CONVITE, ep.HASHTAGS]
        out[pasta] = "\n\n".join(partes)
    return out
