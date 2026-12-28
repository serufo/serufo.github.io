/* Curtidas e comentários. Coloque <section data-sd-inter></section> no fim da página
   (data-pagina opcional; o padrão é o caminho da página). */
(() => {
  'use strict';
  const D = window.SerufoDados, C = window.SerufoConta; if (!D || !C) return;
  const esc = C.esc;
  const quando = iso => { try { return new Date(iso).toLocaleDateString('pt-BR', { day: 'numeric', month: 'short', year: 'numeric' }); } catch (e) { return ''; } };
  function montar(el) {
    const pagina = el.dataset.pagina || D.paginaAtual();
    el.classList.add('sd-inter', 'sd-caixa');
    el.setAttribute('aria-labelledby', 'sdInterTit');
    el.innerHTML = `${D.modo === 'demo' ? '<p class="sd-demo">Demonstração: curtidas e comentários ficam só neste aparelho até o banco ser ligado.</p>' : ''}
      <h2 id="sdInterTit" style="font-size:22px">Gostou? Conte o que achou</h2>
      <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center">
        <button type="button" class="sd-curtir" aria-pressed="false"><i class="far fa-heart" aria-hidden="true"></i><span>Curtir</span> <b>0</b></button>
        <span data-sd-conta></span></div>
      <ol class="sd-coments" aria-live="polite"></ol>
      <form class="sd-form"><div class="sd-campo"><label for="sdTexto-${pagina.length}">Seu comentário</label>
        <textarea id="sdTexto-${pagina.length}" maxlength="1000" placeholder="Escreva com respeito. Comentários com links passam pela moderação."></textarea></div>
        <div class="sd-contador">0/1000</div>
        <p class="sd-erro" hidden></p><p class="sd-ok" hidden></p>
        <div class="sd-acoes"><button type="submit" class="sd-btn pri">Comentar</button></div></form>
      <p class="sd-letra sd-sub">O primeiro comentário de cada pessoa é lido pelo Serufo antes de aparecer. Veja a <a href="${D.base}privacidade/">política de privacidade</a>.</p>`;
    // o chip de conta deste bloco
    const chipEl = el.querySelector('[data-sd-conta]');
    if (chipEl && !chipEl.classList.contains('sd-conta-linha')) {
      const pintar = u => { chipEl.innerHTML = u ? `<span>Você: ${D.fotoHtml(u.fotoLogin)}<strong>${esc(u.apelido || 'sem apelido')}</strong></span> <button type="button" class="sd-link" data-c="perfil">Minha conta</button>` : `<button type="button" class="sd-link" data-c="entrar">Entrar</button>`; };
      chipEl.classList.add('sd-conta-linha'); chipEl.style.margin = '0';
      chipEl.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) b.dataset.c === 'perfil' ? C.perfil(false) : C.entrar(); });
      D.aoMudar(pintar); D.pronto.then(() => pintar(D.usuario()));
    }
    const bt = el.querySelector('.sd-curtir'), lista = el.querySelector('.sd-coments'), form = el.querySelector('.sd-form');
    const txt = form.querySelector('textarea'), cont = form.querySelector('.sd-contador'), erro = form.querySelector('.sd-erro'), ok = form.querySelector('.sd-ok');
    const pintarCurtida = c => { bt.setAttribute('aria-pressed', c.curtiu ? 'true' : 'false'); bt.querySelector('i').className = (c.curtiu ? 'fas' : 'far') + ' fa-heart'; bt.querySelector('span').textContent = c.curtiu ? 'Curtiu' : 'Curtir'; bt.querySelector('b').textContent = c.total; };
    const carregar = async () => {
      try { pintarCurtida(await D.curtidas(pagina)); } catch (e) {}
      try {
        const cs = await D.comentarios(pagina);
        lista.innerHTML = cs.length ? cs.map(c => `<li class="sd-coment ${c.status === 'pendente' ? 'pendente' : ''}" data-id="${c.id}">
          <header>${D.fotoHtml(c.foto)}<strong>${esc(c.apelido)}</strong><time datetime="${esc(c.data)}">${quando(c.data)}</time>${c.status === 'pendente' ? '<span class="sd-selo">Aguardando aprovação</span>' : ''}</header>
          <p>${esc(c.texto)}</p>
          <div class="sd-mini">${c.meu ? '<button type="button" class="sd-link" data-a="apagar">Apagar</button>' : (c.status === 'publicado' ? '<button type="button" class="sd-link" data-a="denunciar">Denunciar</button>' : '')}
          ${c.meu && c.status === 'pendente' && D.modo === 'demo' ? '<button type="button" class="sd-link" data-a="aprovar">Simular aprovação</button>' : ''}</div></li>`).join('')
          : '<li class="sd-vazio">Ainda sem comentários. Comece a conversa!</li>';
      } catch (e) { lista.innerHTML = `<li class="sd-vazio">Não deu para carregar os comentários agora.</li>`; }
    };
    bt.addEventListener('click', () => C.exigir(async () => {
      const agora = bt.getAttribute('aria-pressed') !== 'true';
      try { pintarCurtida(await D.curtir(pagina, agora)); if (agora && window.gtag) gtag('event', 'curtir', { pagina }); } catch (e) { alert(e.message); }
    }, 'Entre para curtir este conteúdo.'));
    txt.addEventListener('input', () => { cont.textContent = txt.value.length + '/1000'; });
    form.addEventListener('submit', e => {
      e.preventDefault(); erro.hidden = ok.hidden = true;
      const t = txt.value.trim();
      if (t.length < 2) { erro.textContent = 'Escreva pelo menos 2 caracteres.'; erro.hidden = false; return; }
      C.exigir(async () => {
        try {
          const r = await D.comentar(pagina, t);
          txt.value = ''; cont.textContent = '0/1000';
          ok.textContent = r.status === 'publicado' ? 'Comentário publicado. Obrigado!' : 'Recebido! Ele aparece para todos depois da aprovação.'; ok.hidden = false;
          carregar();
        } catch (er) { erro.textContent = er.message; erro.hidden = false; }
      }, 'Entre para comentar.');
    });
    lista.addEventListener('click', async e => {
      const b = e.target.closest('[data-a]'); if (!b) return;
      const id = +b.closest('[data-id]').dataset.id;
      if (b.dataset.a === 'apagar' && confirm('Apagar seu comentário?')) { await D.apagarComentario(id); carregar(); }
      if (b.dataset.a === 'denunciar') C.exigir(async () => { await D.denunciar(id); b.textContent = 'Denúncia enviada'; b.disabled = true; }, 'Entre para denunciar um comentário.');
      if (b.dataset.a === 'aprovar') { await D.aprovarDemo(pagina); carregar(); }
    });
    D.aoMudar(carregar); D.pronto.then(carregar);
  }
  const todos = () => document.querySelectorAll('[data-sd-inter]').forEach(montar);
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', todos) : todos();
})();
