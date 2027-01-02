# Seção "#guia" (guia de consulta rápida) das páginas de séries, usada por gerar_series.py.
SVG = """<svg class="guia-fluxo" viewBox="0 0 760 520" role="img" aria-label="Fluxo das 8 regras: antes de colar, proteja o paciente; antes de assinar, confira" font-family="Inter,system-ui,sans-serif" font-size="13">
<defs><marker id="gseta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#94a3b8"/></marker></defs>
<g fill="none" stroke="#94a3b8" stroke-width="1.25">
<path d="M216 84H274" marker-end="url(#gseta)"/><path d="M466 84H520" marker-end="url(#gseta)"/><path d="M370 124V164" marker-end="url(#gseta)"/><path d="M478 192H520" marker-end="url(#gseta)"/><path d="M628 220V260" marker-end="url(#gseta)"/>
<path d="M107 316V356" marker-end="url(#gseta)"/><path d="M289 316V356" marker-end="url(#gseta)"/><path d="M471 316V356" marker-end="url(#gseta)"/><path d="M653 316V356" marker-end="url(#gseta)"/>
<path d="M107 412V448" marker-end="url(#gseta)"/><path d="M289 412V448" marker-end="url(#gseta)"/><path d="M471 412V448" marker-end="url(#gseta)"/><path d="M653 412V448" marker-end="url(#gseta)"/></g>
<g fill="var(--card,#fff)" stroke="#94a3b8" stroke-width="1.25"><rect x="24" y="60" width="192" height="48" rx="8"/><polygon points="274,84 370,44 466,84 370,124"/><rect x="520" y="56" width="216" height="56" rx="8"/><rect x="262" y="164" width="216" height="56" rx="8"/><rect x="520" y="164" width="216" height="56" rx="8"/><rect x="24" y="260" width="712" height="56" rx="8"/><rect x="24" y="356" width="166" height="56" rx="8"/><rect x="206" y="356" width="166" height="56" rx="8"/><rect x="388" y="356" width="166" height="56" rx="8"/><rect x="570" y="356" width="166" height="56" rx="8"/></g>
<rect x="24" y="448" width="712" height="48" rx="8" fill="rgba(13,122,95,.12)" stroke="#0d7a5f" stroke-width="2"/>
<g fill="currentColor" text-anchor="middle">
<text x="120" y="88" font-weight="600">Tarefa clínica com IA</text>
<text x="370" y="82" font-size="11.5">Precisa identificar</text><text x="370" y="97" font-size="11.5">o paciente?</text>
<text x="628" y="80">Sistema oficial do serviço</text><text x="628" y="98" font-size="11.5" opacity=".7">não vai para o chat geral</text>
<text x="493" y="76" font-size="11.5" opacity=".7">sim</text><text x="392" y="148" font-size="11.5" opacity=".7">não</text>
<text x="370" y="188" font-weight="600">Limpe o caso</text><text x="370" y="206" font-size="11.5" opacity=".7">regras 1 a 3</text>
<text x="628" y="188" font-weight="600">A IA responde</text><text x="628" y="206" font-size="11.5" opacity=".7">texto para você revisar</text>
<text x="380" y="284" font-weight="600">Confira primeiro o que causaria mais dano</text><text x="380" y="302" font-size="11.5" opacity=".7">regra 4: dose, via, frequência, alergia, contraindicação</text>
<text x="107" y="380" font-weight="600">Transcrição</text><text x="107" y="398" font-size="11.5" opacity=".7">de exames · regra 5</text>
<text x="289" y="380" font-weight="600">Documento clínico</text><text x="289" y="398" font-size="11.5" opacity=".7">regra 6</text>
<text x="471" y="380" font-weight="600">Material educativo</text><text x="471" y="398" font-size="11.5" opacity=".7">regra 7</text>
<text x="653" y="380" font-weight="600">Apoio à decisão</text><text x="653" y="398" font-size="11.5" opacity=".7">regra 8</text>
<text x="380" y="476" font-weight="600">Assine: você certifica que conferiu, não que a IA acertou</text></g></svg>"""

def secao(href_pdf):
    return f"""
  <section class="guia" id="guia">
    <style>
    .guia{{border:2px solid #0d7a5f;border-radius:16px;padding:28px;margin:8px 0 40px;background:rgba(13,122,95,.05)}}
    .guia h2{{margin-top:0}} .guia .guia-cols{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:start}}
    .guia ol{{margin:6px 0 14px;padding-left:1.4em}} .guia li{{margin:4px 0}} .guia h3{{font-size:1rem;margin:14px 0 4px;color:#0d7a5f}}
    .guia-fluxo{{width:100%;height:auto;display:block}}
    .guia .botoes{{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}}
    .guia .btn-guia{{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:12px 22px;border-radius:999px;font-weight:700;text-decoration:none;background:#0d7a5f;color:#fff}}
    .guia .btn-guia.sec{{background:transparent;color:#0d7a5f;border:2px solid #0d7a5f}}
    .guia .nota{{font-size:.85rem;opacity:.8;margin-top:12px}}
    @media(max-width:760px){{.guia .guia-cols{{grid-template-columns:minmax(0,1fr)}}.guia{{padding:20px}}}}
    </style>
    <div class="kicker" style="color:#0d7a5f;font-weight:800;font-size:.85rem">Guia de consulta rápida · grátis</div>
    <h2>As 8 regras em duas páginas</h2>
    <p class="serie-desc">A IA ajuda a escrever, mas a assinatura continua sendo sua. O guia junta as 8 regras da série: três para proteger o paciente antes de colar o caso no chat e cinco para conferir o que a IA escreveu antes de assinar.</p>
    <div class="guia-cols">
      <div>
        <h3>Antes de colar</h3>
        <ol>
          <li>Nada que identifique o paciente entra no chat.</li>
          <li>Tirar o nome não basta: cuidado com os detalhes.</li>
          <li>Foto de laudo: recorte, porque tarja não basta.</li>
        </ol>
        <h3>Antes de assinar</h3>
        <ol start="4">
          <li>Confira primeiro o que causaria mais dano.</li>
          <li>Transcrição: item a item contra o laudo.</li>
          <li>Documento: procure o que faltou.</li>
          <li>Material educativo: dose e alerta na fonte oficial.</li>
          <li>Apoio à decisão: afaste a hipótese grave.</li>
        </ol>
      </div>
      <div>{SVG}</div>
    </div>
    <div class="botoes">
      <a class="btn-guia" href="{href_pdf}" download data-guia="pdf"><i class="fa-solid fa-file-arrow-down"></i> Baixar o guia (PDF, 2 páginas)</a>
      <a class="btn-guia sec" href="#captura"><i class="fa-solid fa-envelope"></i> Receber o resumo semanal</a>
    </div>
    <p class="nota">Checklist educativo, não orientação para um caso específico. Base: material do curso “Introdução à Inteligência Artificial aplicada à saúde”, da Fiocruz, com conteúdo parafraseado e crédito à fonte.</p>
  </section>
"""


GUIAS = {"antes-de-assinar": secao("../assets/guias/antes-de-assinar-8-regras.pdf")}


# Especial de Ano-Novo da série Antes de assinar (carrossel de 6 slides, 31/12/2026).
# As imagens ficam no repositório, em assets/especiais/antes-de-assinar-ano-novo/.
def especial_ano_novo(pasta="../assets/especiais/antes-de-assinar-ano-novo"):
    tit = "Resolução de 2027: nenhum dado de paciente no chat"
    imgs = "\n".join(
        f'        <img src="{pasta}/slide-{i:02d}.webp" alt="Slide {i} de 6 — {tit}"'
        + (' loading="lazy"' if i > 1 else "") + ">"
        for i in range(1, 7))
    pontos = "\n".join(f'        <button class="ponto" aria-label="Ir para o slide {i}"></button>' for i in range(1, 7))
    return f"""
    <article class="episodio" style="--cor:#0d7a5f" id="ano-novo">
      <div class="num">ESPECIAL DE ANO-NOVO</div>
      <h3>{tit}</h3>
      <div class="data">31/12/2026 · 6 slides · deslize para ver</div>
      <div class="carrossel">
        <div class="trilho">
{imgs}
        </div>
        <button class="seta ant" aria-label="Slide anterior">‹</button>
        <button class="seta prox" aria-label="Próximo slide">›</button>
        <div class="indicadores">
{pontos}
          <span class="contador">1/6</span>
        </div>
      </div>
      <details class="sobre-ep">
        <summary>Sobre este especial</summary>
        <div class="texto">
        <p>Resolução de 2027 para quem usa IA na clínica: nenhum dado de paciente no chat.</p>
        <p>Não é só o nome. Data de nascimento, bairro, profissão e até a foto do laudo podem dizer quem é a pessoa. O carrossel junta as 3 regras da série que resolvem isso antes de colar: nada que identifique o paciente entra no chat; tirar o nome não basta; e, na foto de laudo, tarja não basta.</p>
        <p>Se a tarefa só funciona com o paciente identificado, use o sistema oficial do serviço. Na dúvida, não cole.</p>
        <p>As 8 regras completas estão no <a href="#guia">guia gratuito de duas páginas</a>, e o resumo semanal chega no seu e-mail pelo <a href="#captura">formulário desta página</a>.</p>
        <p>Antes de assinar: IA na clínica com checklist • Especial de Ano-Novo<br>Checklist educativo, não orientação para um caso específico. Base: material do curso Fiocruz de IA aplicada à saúde.<br>serufo@ufmg.br • serufo.github.io</p>
        </div>
      </details>
    </article>
"""


GUIAS["antes-de-assinar"] += especial_ano_novo()


# Série Primeira tarefa da IA na clínica: roteiro em fluxo e fontes (texto em serie-primeira-tarefa-de-ia-na-clinica/)
def _secao_primeira_tarefa():
    import importlib.util, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "serie-primeira-tarefa-de-ia-na-clinica", "secao_serie.py")
    s = importlib.util.spec_from_file_location("secao_primeira_tarefa", p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.secao()

GUIAS["primeira-tarefa-de-ia-na-clinica"] = _secao_primeira_tarefa()


# Série Medir a IA na documentação: roteiro em fluxo, painel e fontes (texto em serie-medir-ia-na-documentacao/)
def _secao_medir_documentacao():
    import importlib.util, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "serie-medir-ia-na-documentacao", "secao_serie.py")
    s = importlib.util.spec_from_file_location("secao_medir_documentacao", p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.secao()

GUIAS["medir-ia-na-documentacao"] = _secao_medir_documentacao()
