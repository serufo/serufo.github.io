/* Botão de compartilhar dos apps e jogos de Práticas (serufo.github.io).
   Uso: <button type="button" data-compartilhar>Compartilhar</button>
   Opcional: data-url, data-titulo e data-texto. Sem eles, usa o endereço canônico e o og:title/og:description da página.
   No celular abre o compartilhamento do próprio aparelho; no computador mostra WhatsApp, LinkedIn e Copiar link. */
(function () {
  'use strict';
  var D = document;
  var css = '.comp-pop{position:absolute;z-index:100001;min-width:13.5rem;background:#fff;color:#0f172a;border:1px solid #e2e8f0;border-radius:14px;box-shadow:0 14px 36px rgba(15,23,42,.22);padding:6px;font:500 .95rem/1.3 Inter,system-ui,sans-serif;text-align:left}' +
    '.comp-pop a,.comp-pop button{display:flex;align-items:center;gap:10px;width:100%;padding:9px 12px;border:0;background:none;border-radius:10px;color:#0f172a;text-decoration:none;font:inherit;cursor:pointer}' +
    '.comp-pop a:hover,.comp-pop button:hover,.comp-pop a:focus-visible,.comp-pop button:focus-visible{background:#f0fdf4;outline:none}' +
    '.comp-pop i{width:1.2em;text-align:center;font-size:1.1em}.comp-pop .fa-whatsapp{color:#16a34a}.comp-pop .fa-linkedin{color:#0a66c2}' +
    '.comp-ok{color:#15803d;font-weight:700;padding:6px 12px 4px;font-size:.85rem}' +
    '.btn-compartilhar{display:inline-flex;align-items:center;gap:8px;padding:9px 18px;border-radius:999px;border:0;background:#15803d;color:#fff;font:700 .95rem/1 Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 4px 14px rgba(21,128,61,.3)}' +
    '.btn-compartilhar:hover{background:#166534}.btn-compartilhar:focus-visible{outline:3px solid #facc15;outline-offset:2px}' +
    '.compartilhar-linha{margin:10px 0 4px}' +
    '.barra-comp{background:none;border:0;padding:0;color:#93c5fd;font:600 .85rem/1 system-ui,sans-serif;cursor:pointer;white-space:nowrap}' +
    '.pr-comp{background:none;border:0;padding:0;color:var(--text-muted,#64748b);font:inherit;font-weight:600;cursor:pointer}.pr-comp:hover{color:var(--secondary,#15803d)}';
  var st = D.createElement('style'); st.textContent = css; D.head.appendChild(st);

  function meta(sel) { var m = D.querySelector(sel); return m ? m.getAttribute('content') || m.getAttribute('href') || '' : ''; }
  function dados(b) {
    var url = b.getAttribute('data-url') || meta('link[rel="canonical"]') || location.href.split('#')[0];
    var titulo = b.getAttribute('data-titulo') || meta('meta[property="og:title"]') || D.title;
    var texto = b.getAttribute('data-texto') || (b.getAttribute('data-url') ? '' : meta('meta[property="og:description"]'));
    return { url: url, titulo: titulo.replace(/\s*\|\s*Serufo\s*$/, ''), texto: texto };
  }
  function medir(metodo, d) { try { if (window.gtag) window.gtag('event', 'share', { method: metodo, item_id: d.url }); } catch (e) { /* sem análise */ } }
  var aberto = null;
  function fechar() { if (aberto) { aberto.remove(); aberto = null; D.removeEventListener('click', foraClique, true); D.removeEventListener('keydown', tecla, true); } }
  function foraClique(ev) { if (aberto && !aberto.contains(ev.target)) fechar(); }
  function tecla(ev) { if (ev.key === 'Escape') fechar(); }
  function copiar(txt) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(txt);
    return new Promise(function (ok, erro) {
      var t = D.createElement('textarea'); t.value = txt; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
      D.body.appendChild(t); t.select(); try { D.execCommand('copy') ? ok() : erro(); } catch (e) { erro(e); } t.remove();
    });
  }
  function menu(b, d) {
    fechar();
    var p = D.createElement('div'); p.className = 'comp-pop'; p.setAttribute('role', 'menu');
    var msg = d.titulo + (d.texto ? '\n' + d.texto : '') + '\n' + d.url;
    var fa = !!D.querySelector('link[href*="font-awesome"]');
    var ic = function (c) { return fa ? '<i class="' + c + '" aria-hidden="true"></i>' : ''; };
    p.innerHTML = '<a role="menuitem" target="_blank" rel="noopener" data-m="whatsapp">' + ic('fab fa-whatsapp') + 'WhatsApp</a>' +
      '<a role="menuitem" target="_blank" rel="noopener" data-m="linkedin">' + ic('fab fa-linkedin') + 'LinkedIn</a>' +
      '<button type="button" role="menuitem" data-m="copiar">' + ic('fas fa-link') + 'Copiar link</button>';
    p.querySelector('[data-m="whatsapp"]').href = 'https://wa.me/?text=' + encodeURIComponent(msg);
    p.querySelector('[data-m="linkedin"]').href = 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(d.url);
    p.addEventListener('click', function (ev) {
      var a = ev.target.closest('[data-m]'); if (!a) return;
      var m = a.getAttribute('data-m'); medir(m, d);
      if (m !== 'copiar') { setTimeout(fechar, 50); return; }
      copiar(d.url).then(function () {
        var ok = D.createElement('div'); ok.className = 'comp-ok'; ok.textContent = 'Link copiado!'; p.appendChild(ok); setTimeout(fechar, 1400);
      }, function () { var ok = D.createElement('div'); ok.className = 'comp-ok'; ok.textContent = d.url; p.appendChild(ok); });
    });
    D.body.appendChild(p);
    var r = b.getBoundingClientRect(), w = p.offsetWidth, h = p.offsetHeight;
    var x = Math.min(Math.max(8, r.left + window.scrollX), window.scrollX + D.documentElement.clientWidth - w - 8);
    var y = r.bottom + window.scrollY + 6;
    if (r.bottom + h + 12 > window.innerHeight && r.top > h + 12) y = r.top + window.scrollY - h - 6;
    p.style.left = x + 'px'; p.style.top = y + 'px';
    aberto = p;
    setTimeout(function () { D.addEventListener('click', foraClique, true); D.addEventListener('keydown', tecla, true); var f = p.querySelector('a,button'); if (f) f.focus({ preventScroll: true }); }, 0);
  }
  D.addEventListener('click', function (ev) {
    var b = ev.target.closest ? ev.target.closest('[data-compartilhar]') : null; if (!b) return;
    ev.preventDefault();
    var d = dados(b);
    var celular = window.matchMedia && window.matchMedia('(hover:none) and (pointer:coarse)').matches;
    if (navigator.share && celular) {
      navigator.share({ title: d.titulo, text: d.texto || d.titulo, url: d.url }).then(function () { medir('nativo', d); }).catch(function (e) { if (!e || e.name !== 'AbortError') menu(b, d); });
    } else menu(b, d);
  });
})();
