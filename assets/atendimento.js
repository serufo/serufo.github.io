/* Atendimento do site serufo.github.io: roteiro sem IA que leva o pedido ao WhatsApp.
   Roda só no navegador. Não guarda nem envia nada sozinho. */
(function () {
  'use strict';

  // Configuração. O número fica em formato internacional, só dígitos: 55 + DDD + número.
  var CONFIG = Object.assign({
    whatsapp: '5531991222703',  // 55 + DDD + número, só dígitos
    email: 'serufo@ufmg.br'
  }, window.ATENDIMENTO_CONFIG || {});

  var script = document.currentScript;
  var base = script ? new URL('.', script.src).href : '/assets/';
  var langAttr = (document.documentElement.lang || 'pt').toLowerCase();
  var lingua = ['en', 'es', 'it'].indexOf(langAttr.slice(0, 2)) >= 0 ? langAttr.slice(0, 2) : 'pt';

  var T = null;            // textos do arquivo atendimento.<lingua>.json
  var estado = { assunto: null };
  var el = {};

  function h(tag, attrs, filhos) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), attrs[k]);
      else if (attrs[k] !== false && attrs[k] != null) n.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    });
    (filhos || []).forEach(function (f) { if (f) n.appendChild(typeof f === 'string' ? document.createTextNode(f) : f); });
    return n;
  }

  function evento(nome, dados) {
    try { if (window.gtag) window.gtag('event', nome, dados || {}); } catch (e) {}
    try { if (window.clarity) window.clarity('event', nome); } catch (e) {}
  }

  function normal(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9\s-]/g, ' ').replace(/\s+/g, ' ').trim();
  }

  function preencher(modelo, dados) {
    return modelo.replace(/\{(\w+)\}/g, function (_, k) { return dados[k] || ''; });
  }

  function rolar() { el.corpo.scrollTop = el.corpo.scrollHeight; }

  function msg(texto, quem) {
    var m = h('div', { 'class': 'at-msg ' + quem }, [
      h('span', { 'class': 'at-sr', text: (quem === 'bot' ? T.bot : T.voce) + ': ' }), texto
    ]);
    el.corpo.appendChild(m);
    rolar();
    return m;
  }

  function links(lista) {
    if (!lista || !lista.length) return;
    var m = h('div', { 'class': 'at-msg bot' });
    lista.forEach(function (l, i) {
      if (i) m.appendChild(document.createTextNode('\n'));
      m.appendChild(h('a', { href: l.url, text: l.texto }));
    });
    el.corpo.appendChild(m);
  }

  function limparOpcoes() {
    Array.prototype.forEach.call(el.corpo.querySelectorAll('.at-opcoes'), function (o) { o.remove(); });
  }

  function opcoes(lista) {
    limparOpcoes();
    var box = h('div', { 'class': 'at-opcoes', role: 'group' });
    lista.forEach(function (o) {
      box.appendChild(h('button', { type: 'button', 'class': o.principal ? 'at-principal' : null, text: o.rotulo, onclick: function () { limparOpcoes(); o.acao(); } }));
    });
    el.corpo.appendChild(box);
    rolar();
    var primeiro = box.querySelector('button');
    if (primeiro && el.janela.contains(document.activeElement)) primeiro.focus({ preventScroll: true });
  }

  function assuntoPorId(id) { return T.assuntos.filter(function (a) { return a.id === id; })[0] || T.assuntos[T.assuntos.length - 1]; }

  function menuAssuntos() {
    opcoes(T.assuntos.map(function (a) { return { rotulo: a.rotulo, acao: function () { escolher(a); } }; }));
  }

  function depoisDaResposta() {
    opcoes([
      { rotulo: T.falar, principal: true, acao: function () { msg(T.falar, 'voce'); formulario(''); } },
      { rotulo: T.resolveu, acao: function () { msg(T.resolveu, 'voce'); msg(T.bom, 'bot'); evento('atendimento_resolvido', { assunto: estado.assunto.id }); menuAssuntos(); } },
      { rotulo: T.outros, acao: function () { msg(T.outros, 'voce'); msg(T.saudacao, 'bot'); menuAssuntos(); } }
    ]);
  }

  function escolher(a) {
    estado.assunto = a;
    msg(a.rotulo, 'voce');
    evento('atendimento_assunto', { assunto: a.id });
    (a.respostas || []).forEach(function (r) { msg(r, 'bot'); });
    links(a.links);
    if (a.direto) formulario(''); else depoisDaResposta();
  }

  function buscar(pergunta) {
    var q = ' ' + normal(pergunta) + ' ';
    var melhor = null, nota = 0;
    T.faq.forEach(function (f) {
      var n = 0;
      f.palavras.forEach(function (p) {
        var w = normal(p);
        if (w.length < 3) return;
        if (q.indexOf(' ' + w) >= 0) n += w.indexOf(' ') > 0 ? 2 : 1;
      });
      if (n > nota) { nota = n; melhor = f; }
    });
    return nota >= 1 ? melhor : null;
  }

  function perguntaLivre(e) {
    e.preventDefault();
    var texto = el.entrada.value.trim();
    if (!texto) return;
    el.entrada.value = '';
    limparOpcoes();
    msg(texto, 'voce');
    var f = buscar(texto);
    evento('atendimento_pergunta', { achou: f ? 'sim' : 'nao' });
    if (f) {
      estado.assunto = assuntoPorId(f.assunto);
      msg(f.resposta, 'bot');
      depoisDaResposta();
    } else {
      estado.assunto = assuntoPorId('outro');
      msg(T.naoAchei, 'bot');
      opcoes([
        { rotulo: T.falar, principal: true, acao: function () { msg(T.falar, 'voce'); formulario(texto); } },
        { rotulo: T.outros, acao: function () { msg(T.outros, 'voce'); menuAssuntos(); } }
      ]);
    }
  }

  function campo(id, rotulo, controle, obrigatorio) {
    controle.id = 'at-' + id;
    controle.name = id;
    if (obrigatorio) { controle.required = true; controle.setAttribute('aria-required', 'true'); }
    return h('label', { 'for': controle.id }, [rotulo, controle]);
  }

  function formulario(pedidoInicial) {
    limparOpcoes();
    var a = estado.assunto || assuntoPorId('outro');
    var C = T.campos;
    msg(T.pedirDados, 'bot');
    var nome = h('input', { type: 'text', autocomplete: 'name', maxlength: '80' });
    var inst = h('input', { type: 'text', autocomplete: 'organization', maxlength: '100' });
    var papel = h('input', { type: 'text', autocomplete: 'organization-title', maxlength: '80' });
    var pedido = h('textarea', { maxlength: '300', rows: '3' });
    pedido.value = pedidoInicial || '';
    var prazo = h('input', { type: 'text', maxlength: '60' });
    var periodo = h('select');
    C.periodos.forEach(function (p) { periodo.appendChild(h('option', { value: p, text: p || C.semPreferencia })); });
    var erro = h('p', { 'class': 'at-erro', role: 'alert', hidden: true });
    var form = h('form', { 'class': 'at-form', novalidate: true }, [
      campo('nome', C.nome, nome, true),
      campo('instituicao', C.instituicao, inst),
      campo('papel', C.papel, papel),
      campo('pedido', C.pedido, pedido, true),
      a.prazo ? campo('prazo', C.prazo, prazo) : null,
      campo('periodo', C.periodo, periodo),
      erro,
      h('button', { type: 'submit', text: C.continuar })
    ]);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var faltando = [nome, pedido].filter(function (c) { return !c.value.trim(); });
      [nome, pedido].forEach(function (c) { c.setAttribute('aria-invalid', faltando.indexOf(c) >= 0 ? 'true' : 'false'); });
      if (faltando.length) {
        erro.textContent = C.obrigatorio + ' (' + faltando.map(function (c) { return c.parentNode.firstChild.textContent; }).join(', ') + ')';
        erro.hidden = false;
        faltando[0].focus();
        return;
      }
      var dados = {
        nome: nome.value.trim(), instituicao: inst.value.trim(), papel: papel.value.trim(),
        pedido: pedido.value.trim(), prazo: a.prazo ? prazo.value.trim() : '', periodo: periodo.value,
        assunto: a.rotulo
      };
      form.remove();
      msg([dados.nome, dados.instituicao, dados.pedido].filter(Boolean).join(' · '), 'voce');
      previa(dados);
    });
    el.corpo.appendChild(form);
    rolar();
    nome.focus({ preventScroll: true });
  }

  function montarMensagem(d) {
    var M = T.mensagem;
    var pagina = CONFIG.pagina || T.paginas[location.pathname.replace(/^\/(en|es|it)\//, '/').replace(/index\.html$/, '')] || document.title.split(/\s[|·—-]\s/)[0];
    var linhas = [preencher(M.ola, d)];
    if (d.instituicao) linhas.push(preencher(M.de, d));
    if (d.papel) linhas.push(preencher(M.papel, d));
    linhas.push(preencher(M.assunto, d));
    linhas.push(preencher(M.pedido, d));
    if (d.prazo) linhas.push(preencher(M.prazo, d));
    if (d.periodo) linhas.push(preencher(M.periodo, d));
    linhas.push(preencher(M.origem, { pagina: pagina, lingua: T.lingua }));
    return linhas.join('\n');
  }

  function linkWhats(texto) {
    var n = String(CONFIG.whatsapp || '').replace(/\D/g, '');
    return 'https://wa.me/' + n + '?text=' + encodeURIComponent(texto);
  }

  function previa(d) {
    msg(T.previa, 'bot');
    var area = h('textarea', { id: 'at-previa', rows: '7' });
    area.value = montarMensagem(d);
    var whats = h('a', { 'class': 'at-principal', href: linkWhats(area.value), target: '_blank', rel: 'noopener', text: T.abrirWhats,
      onclick: function () { evento('atendimento_whatsapp', { assunto: estado.assunto ? estado.assunto.id : 'outro' }); } });
    var mail = h('a', { href: 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(preencher(T.mensagem.emailAssunto, d)) + '&body=' + encodeURIComponent(area.value), text: T.email });
    var nota = h('p', { 'class': 'at-nota', role: 'status' });
    var copiar = h('button', { type: 'button', text: T.copiar, onclick: function () {
      var feito = function () { nota.textContent = T.copiado; };
      try {
        navigator.clipboard.writeText(area.value).then(feito, function () { area.select(); nota.textContent = T.copiarFalhou; });
      } catch (e) { area.select(); nota.textContent = T.copiarFalhou; }
    } });
    area.addEventListener('input', function () {
      whats.href = linkWhats(area.value);
      mail.href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(preencher(T.mensagem.emailAssunto, d)) + '&body=' + encodeURIComponent(area.value);
    });
    var box = h('div', { 'class': 'at-previa' }, [
      h('label', { 'for': 'at-previa', 'class': 'at-sr', text: T.previaRotulo }), area,
      h('div', { 'class': 'at-acoes' }, [whats, copiar, mail]),
      String(CONFIG.whatsapp || '').replace(/\D/g, '') ? null : h('p', { 'class': 'at-nota', text: T.semNumero }),
      h('p', { 'class': 'at-nota', text: T.emailTexto + ' ' + CONFIG.email + '.' }),
      nota
    ]);
    el.corpo.appendChild(box);
    rolar();
    opcoes([{ rotulo: T.recomecar, acao: function () { el.corpo.textContent = ''; iniciar(); } }]);
    area.focus({ preventScroll: true });
  }

  function iniciar() {
    estado.assunto = null;
    msg(T.saudacao, 'bot');
    menuAssuntos();
  }

  function abrir() {
    el.janela.hidden = false;
    el.lancador.setAttribute('aria-expanded', 'true');
    if (!el.corpo.childNodes.length) iniciar();
    evento('atendimento_aberto');
    var alvo = el.corpo.querySelector('.at-opcoes button') || el.fechar;
    alvo.focus({ preventScroll: true });
  }

  function fechar() {
    el.janela.hidden = true;
    el.lancador.setAttribute('aria-expanded', 'false');
    el.lancador.focus();
  }

  function montar() {
    var icone = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/></svg>';
    el.lancador = h('button', { type: 'button', 'class': 'at-lancador', 'aria-label': T.botaoAria, 'aria-expanded': 'false', 'aria-controls': 'at-janela', onclick: abrir });
    el.lancador.innerHTML = icone;
    el.lancador.appendChild(h('span', { text: T.botao }));

    el.fechar = h('button', { type: 'button', 'class': 'at-fechar', 'aria-label': T.fechar, text: '×', onclick: fechar });
    var priv = h('p', { 'class': 'at-priv', id: 'at-priv', hidden: true, text: T.privacidade });
    var botaoPriv = h('button', { type: 'button', 'aria-expanded': 'false', 'aria-controls': 'at-priv', text: T.privacidadeBotao, onclick: function () {
      priv.hidden = !priv.hidden; botaoPriv.setAttribute('aria-expanded', String(!priv.hidden));
    } });
    el.corpo = h('div', { 'class': 'at-corpo', role: 'log', 'aria-live': 'polite', 'aria-relevant': 'additions' });
    el.entrada = h('input', { type: 'text', id: 'at-entrada', maxlength: '200', autocomplete: 'off', placeholder: T.digitar });
    var entrada = h('form', { 'class': 'at-entrada', onsubmit: perguntaLivre }, [
      h('label', { 'for': 'at-entrada', 'class': 'at-sr', text: T.digitar }), el.entrada,
      h('button', { type: 'submit', text: T.perguntar })
    ]);
    el.janela = h('section', { id: 'at-janela', 'class': 'at-janela', role: 'dialog', 'aria-modal': 'false', 'aria-labelledby': 'at-titulo', hidden: true, 'data-clarity-mask': 'true' }, [
      h('div', { 'class': 'at-topo' }, [h('div', null, [h('h2', { id: 'at-titulo', text: T.titulo }), h('p', { text: T.subtitulo })]), el.fechar]),
      h('p', { 'class': 'at-aviso' }, [h('span', { text: T.aviso }), botaoPriv]),
      priv, el.corpo, entrada
    ]);
    el.janela.addEventListener('keydown', function (e) { if (e.key === 'Escape') fechar(); });
    document.body.appendChild(el.janela);
    document.body.appendChild(el.lancador);
  }

  function carregar(l) {
    return fetch(base + 'atendimento.' + l + '.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  }

  function comecar() {
    // Por enquanto só em português: nas versões traduzidas, o botão aparece quando existir atendimento.<lingua>.json.
    carregar(lingua).catch(function (e) { if (lingua !== 'pt') throw e; return carregar('pt'); }).catch(function (e) { if (window.ATENDIMENTO_TEXTOS) return window.ATENDIMENTO_TEXTOS; throw e; }).then(function (t) { T = t; montar(); }).catch(function () {});
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', comecar); else comecar();
})();
