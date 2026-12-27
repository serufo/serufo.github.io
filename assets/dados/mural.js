/* Mural público do modo arcade: <div data-sd-mural="patrulha-antidengue" data-limite="20"></div> */
(() => {
  'use strict';
  const D = window.SerufoDados, C = window.SerufoConta; if (!D) return;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const num = n => Number(n).toLocaleString('pt-BR');
  async function pintar(el) {
    const jogo = el.dataset.sdMural, limite = +el.dataset.limite || 20;
    el.classList.add('sd-mural');
    try {
      const lista = await D.mural(jogo, limite);
      el.innerHTML = (D.modo === 'demo' ? '<p class="sd-demo">Demonstração: os nomes com "Exemplo" são fictícios. Quando o banco for ligado, aparecem só partidas reais.</p>' : '')
        + (lista.length ? `<ol>${lista.map(p => `<li class="${p.eu ? 'eu' : ''}"><span class="pos">${p.posicao}º</span><span class="nome">${esc(p.apelido)}${p.eu ? ' (você)' : ''}</span><span class="sem">Semana ${p.semana}</span><span class="pts">${num(p.pontos)} pts</span></li>`).join('')}</ol>`
          : '<p class="sd-vazio">Ninguém gravou ainda. Seja a primeira pessoa no mural!</p>');
    } catch (e) { el.innerHTML = `<p class="sd-vazio">Não deu para carregar o mural agora. ${esc(e.message)}</p>`; }
  }
  const todos = () => document.querySelectorAll('[data-sd-mural]').forEach(pintar);
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', todos) : todos();
  D.aoMudar(todos);
  window.SerufoMural = { atualizar: todos };
})();
