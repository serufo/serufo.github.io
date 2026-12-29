/* Resumo semanal: para onde vão as inscrições dos formulários de e-mail do site.
 * Vale para todas as páginas e idiomas.
 *
 * Ordem de escolha:
 * 1. CAPTURA_ENDPOINT preenchido (endereço de um formulário do Kit ou parecido): envia para lá.
 * 2. CAPTURA_DESTINO = 'banco': guarda no banco do site (Supabase), pela função
 *    inscrever_resumo de supabase/atualizacao-2026-12-28-resumo-semanal.sql.
 *    Só a conta moderadora exporta a lista. Rode esse SQL antes de publicar.
 * 3. Nenhum dos dois, ou o banco fora do ar: abre um e-mail pronto para serufo@ufmg.br, como antes.
 */
window.CAPTURA_ENDPOINT = '';
window.CAPTURA_DESTINO = 'banco';

(function () {
  // As chaves públicas do banco ficam em /assets/dados/config.js; carrega se a página não tiver.
  if (window.CAPTURA_DESTINO === 'banco' && !window.SERUFO_DADOS_CONFIG) {
    var s = document.createElement('script');
    s.src = '/assets/dados/config.js';
    s.async = true;
    (document.head || document.documentElement).appendChild(s);
  }
})();

window.capturaEnviar = function (f, ev, email, nome) {
  var ep = (f.dataset && f.dataset.endpoint) || window.CAPTURA_ENDPOINT;
  var cfg = window.SERUFO_DADOS_CONFIG || {};
  // Sem a caixa de autorização no formulário, nada vai para o banco (consentimento da LGPD).
  var banco = !ep && window.CAPTURA_DESTINO === 'banco' && cfg.url && cfg.chave &&
              !!f.querySelector('input[name="consentimento"]');
  if (!ep && !banco) return false;
  ev.preventDefault();

  var lang = (document.documentElement.lang || 'pt').slice(0, 2).toLowerCase();
  if (['pt', 'en', 'es', 'it'].indexOf(lang) < 0) lang = 'pt';
  var M = {
    pt: { env: 'Enviando…', ok: 'Pronto! Você está inscrito no resumo semanal.', okKit: 'Pronto! Confira seu e-mail e clique no link para confirmar a inscrição.',
          lim: 'Muitas inscrições daqui agora. Tente de novo mais tarde.', inv: 'Confira o e-mail digitado.', cons: 'Marque a autorização para receber os e-mails.', erro: 'Não deu para guardar agora. Vou abrir um e-mail pronto para você enviar.' },
    en: { env: 'Sending…', ok: 'Done! You are subscribed to the weekly digest.', okKit: 'Done! Check your inbox and click the link to confirm your subscription.',
          lim: 'Too many sign-ups from here right now. Please try again later.', inv: 'Please check the email address.', cons: 'Please tick the box to agree to receive the emails.', erro: 'We could not save it right now. A ready-made email will open for you to send.' },
    es: { env: 'Enviando…', ok: '¡Listo! Ya estás suscrito al resumen semanal.', okKit: '¡Listo! Revisa tu correo y haz clic en el enlace para confirmar la suscripción.',
          lim: 'Demasiadas inscripciones desde aquí ahora. Inténtalo más tarde.', inv: 'Revisa el correo que escribiste.', cons: 'Marca la autorización para recibir los correos.', erro: 'No se pudo guardar ahora. Se abrirá un correo listo para que lo envíes.' },
    it: { env: 'Invio in corso…', ok: 'Fatto! Sei iscritto al riepilogo settimanale.', okKit: 'Fatto! Controlla la tua email e clicca sul link per confermare l’iscrizione.',
          lim: 'Troppe iscrizioni da qui in questo momento. Riprova più tardi.', inv: 'Controlla l’indirizzo email.', cons: 'Spunta l’autorizzazione a ricevere le email.', erro: 'Non è stato possibile salvare ora. Si aprirà un’email pronta da inviare.' }
  }[lang];

  var aviso = f.querySelector('.captura-retorno');
  if (!aviso) {
    aviso = document.createElement('p');
    aviso.className = 'captura-retorno';
    aviso.setAttribute('role', 'status');
    aviso.setAttribute('aria-live', 'polite');
    aviso.style.cssText = 'margin:10px 0 0;font-weight:600;font-size:.95rem';
    f.appendChild(aviso);
  }
  var consent = f.querySelector('input[name="consentimento"]');
  if (consent && !consent.checked) { aviso.textContent = M.cons; return true; }

  var botao = f.querySelector('button[type=submit],button:not([type])');
  var fim = function () { if (botao) botao.disabled = false; };
  if (botao) botao.disabled = true;
  aviso.textContent = M.env;
  var origem = f.dataset.origem || location.pathname;
  var registrar = function () { if (window.gtag) gtag('event', 'inscricao_resumo', { origem: origem, destino: banco ? 'banco' : 'kit' }); };
  var abrirEmail = function () {
    aviso.textContent = M.erro;
    var corpo = 'Quero receber o resumo semanal.\n\nNome: ' + (nome || '-') + '\nE-mail: ' + email + '\nOrigem: ' + origem;
    setTimeout(function () {
      location.href = 'mailto:serufo@ufmg.br?subject=' + encodeURIComponent('Quero receber o resumo semanal') + '&body=' + encodeURIComponent(corpo);
    }, 1200);
  };

  if (banco) {
    fetch(cfg.url.replace(/\/$/, '') + '/rest/v1/rpc/inscrever_resumo', {
      method: 'POST',
      headers: { 'apikey': cfg.chave, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_email: email, p_nome: nome || null, p_origem: origem, p_idioma: lang, p_consentimento: true })
    })
      .then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.json(); })
      .then(function (res) {
        if (res === 'ok') { aviso.textContent = M.ok; f.reset(); registrar(); }
        else if (res === 'limite') aviso.textContent = M.lim;
        else if (res === 'email_invalido') aviso.textContent = M.inv;
        else if (res === 'sem_consentimento') aviso.textContent = M.cons;
        else abrirEmail();
      })
      .catch(abrirEmail)
      .then(fim);
    return true;
  }

  var dados = new FormData();
  dados.append('email_address', email);
  if (nome) dados.append('fields[first_name]', nome);
  fetch(ep, { method: 'POST', body: dados, mode: 'no-cors' })
    .then(function () { aviso.textContent = M.okKit; f.reset(); registrar(); })
    .catch(abrirEmail)
    .then(fim);
  return true;
};

/* Rede de segurança: se o script do próprio formulário na página falhar ou faltar,
 * liga aqui o envio, para o formulário nunca recarregar a própria página. */
(function () {
  function ligar() {
    document.querySelectorAll('form[data-captura]').forEach(function (f) {
      if (f.dataset.ligado) return;
      f.dataset.ligado = '1';
      f.addEventListener('submit', function (e) {
        var email = ((f.email && f.email.value) || '').trim();
        var nome = ((f.nome && f.nome.value) || '').trim();
        if (window.capturaEnviar && window.capturaEnviar(f, e, email, nome)) return;
        e.preventDefault();
        var corpo = 'Quero receber o resumo semanal.\n\nNome: ' + (nome || '-') + '\nE-mail: ' + email + '\nOrigem: ' + (f.dataset.origem || location.pathname);
        location.href = 'mailto:serufo@ufmg.br?subject=' + encodeURIComponent('Quero receber o resumo semanal') + '&body=' + encodeURIComponent(corpo);
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ligar);
  else ligar();
})();
