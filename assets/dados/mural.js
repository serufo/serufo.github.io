/* Mural público do modo arcade: <div data-sd-mural="patrulha-antidengue" data-limite="20"></div> */
(() => {
  'use strict';
  const D = window.SerufoDados, C = window.SerufoConta; if (!D) return;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const num = n => Number(n).toLocaleString('pt-BR');
  const NOMES = { 'patrulha-antidengue': 'Patrulha Antidengue', 'patrulha-antidengue-2': 'Patrulha Antidengue 2', 'patrulha-antidengue-3': 'Patrulha Antidengue 3' };
  const PAGINAS = { 'patrulha-antidengue': 'praticas/patrulha-antidengue.html', 'patrulha-antidengue-2': 'praticas/patrulha-antidengue-2.html', 'patrulha-antidengue-3': 'praticas/patrulha-antidengue-3.html' };
  const linhas = new WeakMap();

  // Compartilhar a própria posição: menu do celular quando existe; senão, janela com as redes
  async function compartilhar(p) {
    const nome = p.nome || NOMES[p.jogo] || 'jogo';
    const url = p.url || ('https://serufo.github.io/' + (PAGINAS[p.jogo] || '') + '#mural');
    const texto = `Estou em ${p.posicao}º lugar no mural do modo arcade da ${nome}: semana ${p.semana}, ${num(p.pontos)} pontos. Você chega mais longe?`;
    if (window.gtag) gtag('event', 'compartilhar_mural', { jogo: p.jogo, posicao: p.posicao });
    if (navigator.share) {
      try { await navigator.share({ title: nome, text: texto, url }); return true; }
      catch (e) { if (e && e.name === 'AbortError') return false; }
    }
    if (!C || !C.abrir) { try { await navigator.clipboard.writeText(texto + ' ' + url); } catch (e) {} return true; }
    const t = encodeURIComponent(texto), u = encodeURIComponent(url), tu = encodeURIComponent(texto + ' ' + url);
    const redes = [
      ['WhatsApp', 'fab fa-whatsapp', 'https://wa.me/?text=' + tu],
      ['X', 'fab fa-x-twitter', 'https://twitter.com/intent/tweet?text=' + t + '&url=' + u],
      ['Facebook', 'fab fa-facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + u],
      ['LinkedIn', 'fab fa-linkedin', 'https://www.linkedin.com/sharing/share-offsite/?url=' + u],
      ['Telegram', 'fab fa-telegram', 'https://t.me/share/url?url=' + u + '&text=' + t]
    ];
    const m = C.abrir(`<h3 id="sdTit">Compartilhar minha posição</h3><p>${esc(texto)}</p>
      <div class="sd-prov">${redes.map(r => `<a class="sd-btn" href="${r[2]}" target="_blank" rel="noopener"><i class="${r[1]}" aria-hidden="true"></i>${r[0]}</a>`).join('')}
      <button type="button" class="sd-btn" data-copiar><i class="fas fa-link" aria-hidden="true"></i>Copiar texto e link</button></div>
      <p class="sd-ok" hidden>Copiado. Cole no Instagram, Threads ou onde quiser.</p>
      <div class="sd-acoes"><button type="button" class="sd-btn" data-fechar>Fechar</button></div>`);
    m.querySelector('[data-fechar]').addEventListener('click', C.fechar);
    m.querySelector('[data-copiar]').addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(texto + ' ' + url); } catch (e) {}
      m.querySelector('.sd-ok').hidden = false;
    });
    return true;
  }

  async function pintar(el) {
    const jogo = el.dataset.sdMural, limite = +el.dataset.limite || 20;
    el.classList.add('sd-mural');
    if (!linhas.has(el)) el.innerHTML = '<p class="sd-vazio">Carregando o mural...</p>';
    try {
      const lista = await D.mural(jogo, limite);
      linhas.set(el, lista);
      el.innerHTML = (D.modo === 'demo' ? '<p class="sd-demo">Demonstração: os nomes com "Exemplo" são fictícios. Quando o banco for ligado, aparecem só partidas reais.</p>' : '')
        + (lista.length ? `<ol>${lista.map((p, i) => `<li class="${p.eu ? 'eu' : ''}"><span class="pos">${p.posicao}º</span><span class="nome">${D.fotoHtml(p.foto)}${esc(p.apelido)}${p.eu ? ' (você)' : ''}</span><span class="sem">Semana ${p.semana}</span><span class="pts">${num(p.pontos)} pts</span>${p.eu ? `<button type="button" class="sd-comp" data-i="${i}" aria-label="Compartilhar minha posição" title="Compartilhar minha posição"><i class="fas fa-share-nodes" aria-hidden="true"></i></button>` : '<span></span>'}</li>`).join('')}</ol>`
          : '<p class="sd-vazio">Ninguém gravou ainda. Seja a primeira pessoa no mural!</p>');
    } catch (e) { el.innerHTML = `<p class="sd-vazio">Não deu para carregar o mural agora. ${esc(e.message)} <button type="button" class="sd-btn" data-sd-mural-de-novo>Tentar de novo</button></p>`; }
  }
  document.addEventListener('click', e => {
    const r = e.target.closest('[data-sd-mural-de-novo]'); if (r) { pintar(r.closest('[data-sd-mural]')); return; }
    const b = e.target.closest('.sd-comp'); if (!b) return;
    const el = b.closest('[data-sd-mural]'), p = (linhas.get(el) || [])[+b.dataset.i]; if (!p) return;
    compartilhar({ jogo: el.dataset.sdMural, posicao: p.posicao, semana: p.semana, pontos: p.pontos });
  });
  const todos = () => document.querySelectorAll('[data-sd-mural]').forEach(pintar);
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', todos) : todos();
  D.aoMudar(todos);
  window.SerufoMural = { atualizar: todos, compartilhar };
})();
