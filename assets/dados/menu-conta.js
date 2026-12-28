/* Botão de conta no menu de todas as páginas.
   Leve: só carrega o banco quando a pessoa toca no botão ou volta do login. */
(() => {
  'use strict';
  const eu = document.currentScript;
  const BASE = new URL('../../', (eu && eu.src) || location.origin + '/assets/dados/menu-conta.js').href;
  const V = { css: 4, config: 4, dados: 10, conta: 7 };
  const L = { pt: ['Entrar', 'Minha conta'], en: ['Sign in', 'My account'], es: ['Entrar', 'Mi cuenta'], it: ['Accedi', 'Il mio account'] }[(document.documentElement.lang || 'pt').slice(0, 2)] || ['Entrar', 'Minha conta'];

  function montar() {
    if (document.querySelector('.sd-menu-conta')) return;
    const tema = document.getElementById('themeToggle');
    const acoes = (tema && tema.parentElement) || document.querySelector('.header-actions');
    if (!acoes) return;
    if (!document.querySelector('link[href*="assets/dados/dados.css"]')) {
      const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = BASE + 'assets/dados/dados.css?v=' + V.css; document.head.appendChild(l);
    }
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'sd-menu-conta';
    acoes.insertBefore(b, tema && tema.parentElement === acoes ? tema : acoes.firstChild);

    const pintar = apelido => {
      if (apelido) { b.classList.add('logado'); b.textContent = apelido.trim().charAt(0).toUpperCase() || '?'; b.title = L[1] + ': ' + apelido; b.setAttribute('aria-label', L[1] + ' (' + apelido + ')'); }
      else { b.classList.remove('logado'); b.innerHTML = '<i class="fas fa-user" aria-hidden="true"></i>'; b.title = L[0]; b.setAttribute('aria-label', L[0]); }
    };
    // estado guardado pela camada de dados (sem abrir o banco)
    let cache = null; try { cache = JSON.parse(localStorage.getItem('serufo-conta-menu')); } catch (e) {}
    const demo = /[?&]demo=1(&|$)/.test(location.search);
    let token = false; try { token = Object.keys(localStorage).some(k => /^sb-.+-auth-token$/.test(k)); } catch (e) {}
    pintar(cache && (cache.modo === 'demo' ? demo : token) ? (cache.apelido || '?') : null);

    let ligado = false;
    const ligar = () => {
      if (ligado || !window.SerufoDados) return; ligado = true;
      const D = window.SerufoDados;
      D.aoMudar(u => pintar(u ? (u.apelido || '?') : null));
      D.pronto.then(() => { const u = D.usuario(); pintar(u ? (u.apelido || '?') : null); });
    };
    const carregar = () => {
      const s = (src, ok) => new Promise((res, rej) => { if (ok()) return res(); const e = document.createElement('script'); e.src = BASE + src; e.onload = res; e.onerror = () => rej(new Error('Não deu para abrir a conta agora.')); document.head.appendChild(e); });
      return s('assets/dados/config.js?v=' + V.config, () => !!window.SERUFO_DADOS_CONFIG)
        .then(() => s('assets/dados/dados.js?v=' + V.dados, () => !!window.SerufoDados))
        .then(() => s('assets/dados/conta.js?v=' + V.conta, () => !!window.SerufoConta))
        .then(() => { ligar(); return window.SerufoDados.pronto; });
    };
    b.addEventListener('click', () => {
      b.disabled = true;
      carregar().then(() => {
        const D = window.SerufoDados, C = window.SerufoConta, u = D.usuario();
        if (D.erroInicio()) throw D.erroInicio();
        u ? C.perfil(!u.apelido) : C.entrar();
      }).catch(e => alert(e.message)).finally(() => { b.disabled = false; });
    });
    ligar();
    // voltando do login (Google, GitHub ou link do e-mail): carrega o banco para concluir a entrada
    if (/[?&](code|error_description)=/.test(location.search) && !window.SerufoDados) carregar().catch(() => {});
  }
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', montar) : montar();
  // quem já ativou os avisos recebe a versão nova do serviço de notificações (ícones, imagem e botões)
  try { if ('serviceWorker' in navigator) navigator.serviceWorker.getRegistration(BASE + 'avisos/').then(r => r && r.update()).catch(() => {}); } catch (e) {}
})();
