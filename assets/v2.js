/* Nova versão do site (v2): abre e fecha os grupos do menu (Aprender, Construir, Sobre). */
(function () {
  var btns = Array.prototype.slice.call(document.querySelectorAll('#nav .v2-gbtn'));
  if (!btns.length) return;
  function sub(b) { return document.getElementById(b.getAttribute('aria-controls')); }
  function fecha(exceto) {
    btns.forEach(function (b) {
      if (b === exceto) return;
      b.setAttribute('aria-expanded', 'false');
      var s = sub(b); if (s) s.classList.remove('v2-aberto');
    });
  }
  btns.forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var abrir = b.getAttribute('aria-expanded') !== 'true';
      fecha(b);
      b.setAttribute('aria-expanded', String(abrir));
      var s = sub(b); if (s) s.classList.toggle('v2-aberto', abrir);
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest || !e.target.closest('#nav')) fecha(); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var aberto = btns.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; })[0];
    fecha(); if (aberto) aberto.focus();
  });
})();
