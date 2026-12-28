/* Janela de entrar, apelido e avisos. Usa window.SerufoDados (dados.js). */
(() => {
  'use strict';
  const D = window.SerufoDados; if (!D) return;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  let fundo = null, depois = null;

  function fechar() { if (fundo) { fundo.remove(); fundo = null; document.removeEventListener('keydown', tecla); } }
  function tecla(e) { if (e.key === 'Escape') fechar(); }
  function abrir(html) {
    fechar();
    // em tela cheia (jogos) a janela ficaria escondida: sai da tela cheia antes
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {});
    fundo = document.createElement('div'); fundo.className = 'sd-fundo';
    fundo.innerHTML = `<div class="sd-modal" role="dialog" aria-modal="true" aria-labelledby="sdTit"><button type="button" class="sd-x" data-x aria-label="Fechar">&times;</button>${html}</div>`;
    fundo.addEventListener('click', e => { if (e.target === fundo) fechar(); });
    fundo.querySelector('[data-x]').addEventListener('click', fechar);
    document.body.appendChild(fundo); document.addEventListener('keydown', tecla);
    const f = fundo.querySelector('input,button.pri,button'); if (f) f.focus();
    return fundo.querySelector('.sd-modal');
  }
  const aviso = () => D.modo === 'demo' ? '<p class="sd-demo">Demonstração: o banco ainda não foi ligado. Nada sai deste aparelho e nenhuma conta é criada.</p>' : '';

  function telaEntrar(motivo) {
    const m = abrir(`${aviso()}<h3 id="sdTit">Entrar</h3>
      <p>${esc(motivo || 'Entre para gravar seu recorde no mural, curtir e comentar.')}</p>
      <div class="sd-prov">
        <button type="button" class="sd-btn" data-p="google"><i class="fab fa-google" aria-hidden="true"></i>Entrar com Google</button>
        <button type="button" class="sd-btn" data-p="github"><i class="fab fa-github" aria-hidden="true"></i>Entrar com GitHub</button>
      </div>
      <div class="sd-ou">ou receba um link por e-mail</div>
      <form class="sd-campo" data-email><label for="sdEmail">Seu e-mail</label>
        <input id="sdEmail" type="email" required autocomplete="email" placeholder="nome@exemplo.com">
        <button type="submit" class="sd-btn">Enviar link</button></form>
      <p class="sd-erro" hidden></p><p class="sd-ok" hidden></p>
      <p class="sd-letra">Ao entrar, você concorda com a <a href="${D.base}privacidade/" target="_blank" rel="noopener">política de privacidade</a>. Seu e-mail não aparece para ninguém: no site aparece o apelido que você escolher e, só se você marcar, a foto do seu login.</p>
      <div class="sd-acoes"><button type="button" class="sd-btn" data-fechar>Agora não</button></div>`);
    const erro = m.querySelector('.sd-erro'), ok = m.querySelector('.sd-ok');
    const tratar = async (p, email) => {
      erro.hidden = ok.hidden = true;
      try { const r = await D.entrar(p, email); if (r && r.mensagem) { ok.textContent = r.mensagem; ok.hidden = false; } }
      catch (e) { erro.textContent = e.message; erro.hidden = false; }
    };
    m.querySelectorAll('[data-p]').forEach(b => b.addEventListener('click', () => tratar(b.dataset.p)));
    m.querySelector('[data-email]').addEventListener('submit', e => { e.preventDefault(); tratar('email', m.querySelector('#sdEmail').value.trim()); });
    m.querySelector('[data-fechar]').addEventListener('click', fechar);
  }

  function telaPerfil(primeira) {
    const u = D.usuario(); if (!u) return telaEntrar();
    const m = abrir(`${aviso()}<h3 id="sdTit">${primeira ? 'Escolha seu apelido' : 'Sua conta'}</h3>
      <p>${primeira ? 'É o nome que aparece no mural e nos comentários. Evite seu nome completo.' : 'Você entrou como ' + esc(u.email || 'usuário') + '. Esse e-mail não aparece no site.'}</p>
      <form data-perfil>
        <div class="sd-campo"><label for="sdApelido">Apelido</label>
          <input id="sdApelido" maxlength="20" required value="${esc(u.apelido || '')}" placeholder="Ex.: Caçadora de Focos" autocomplete="nickname">
          <small class="sd-sub" style="margin:0">De 3 a 20 letras, números, espaço, ponto, hífen ou sublinhado.</small></div>
        <label class="sd-check sd-check-foto">${u.fotoLogin ? `<input type="checkbox" name="foto" ${u.foto ? 'checked' : ''}>${D.fotoHtml(u.fotoLogin, 'grande')}` : '<input type="checkbox" name="foto" disabled>'}<span>${u.fotoLogin ? 'Mostrar a foto do meu login ao lado do apelido no mural e nos comentários. Qualquer visitante vê a foto.' : 'Mostrar foto ao lado do apelido (só para quem entra com Google ou GitHub).'}</span></label>
        <p style="margin:14px 0 4px;font-weight:600;color:inherit">Quer saber quando sair conteúdo novo?</p>
        <label class="sd-check"><input type="checkbox" name="email" ${u.avisoEmail ? 'checked' : ''}><span>Receber as novidades das séries e aulas por e-mail. Dá para sair quando quiser.</span></label>
        <label class="sd-check"><input type="checkbox" name="push" ${u.avisoPush ? 'checked' : ''} ${D.pushSuportado() ? '' : 'disabled'}><span>Receber notificação neste aparelho${D.pushSuportado() ? '' : ' (este navegador não aceita; no iPhone, adicione o site à Tela de Início e abra pelo ícone)'}.</span></label>
        <p class="sd-erro" hidden></p>
        <div class="sd-acoes">${primeira ? '' : '<button type="button" class="sd-link" data-sair>Sair</button><button type="button" class="sd-link" data-apagar style="color:#b91c1c">Apagar minha conta</button>'}
          <button type="submit" class="sd-btn pri">Salvar</button></div>
      </form>`);
    const erro = m.querySelector('.sd-erro');
    m.querySelector('[data-perfil]').addEventListener('submit', async e => {
      e.preventDefault(); erro.hidden = true;
      const apelido = D.limpaApelido(m.querySelector('#sdApelido').value);
      if (!D.apelidoValido(apelido)) { erro.textContent = 'Use de 3 a 20 letras, números, espaço, ponto, hífen ou sublinhado.'; erro.hidden = false; return; }
      const querPush = m.querySelector('[name=push]').checked, querEmail = m.querySelector('[name=email]').checked, querFoto = m.querySelector('[name=foto]').checked;
      const salvar = m.querySelector('button[type=submit]');
      // pede a permissão já no toque em Salvar: o Chrome do celular só mostra a janela se o pedido vem do toque
      const pedido = querPush && !u.avisoPush && D.pushSuportado() ? D.pedirPermissao() : null;
      try {
        // 1) guarda apelido e e-mail na hora; a notificação vem depois, porque depende da permissão do navegador
        await D.salvarPerfil(Object.assign({ apelido, avisoEmail: querEmail, avisoPush: querPush && u.avisoPush }, querFoto !== !!u.foto ? { mostrarFoto: querFoto } : {}));
        const f = depois; depois = null; if (f) f();
        if (!querPush && u.avisoPush) await D.desativarPush().catch(() => {});
        if (!(querPush && !u.avisoPush)) { fechar(); return; }
        salvar.disabled = true; salvar.textContent = 'Aguardando permissão...';
        const ok = m.querySelector('.sd-ok') || erro.insertAdjacentElement('afterend', Object.assign(document.createElement('p'), { className: 'sd-ok' }));
        ok.textContent = 'Apelido salvo. Agora permita as notificações na janela do navegador.'; ok.hidden = false;
        if (pedido) await pedido;
        await D.ativarPush();
        await D.salvarPerfil({ avisoPush: true });
        fechar();
      } catch (er) {
        erro.textContent = er.message; erro.hidden = false;
        salvar.disabled = false; salvar.textContent = 'Salvar';
      }
    });
    const sair = m.querySelector('[data-sair]'); if (sair) sair.addEventListener('click', async () => { await D.sair(); fechar(); });
    const apagar = m.querySelector('[data-apagar]');
    if (apagar) apagar.addEventListener('click', async () => {
      if (!confirm('Apagar sua conta? Saem do site seu apelido, recordes, curtidas, comentários e avisos.')) return;
      try { await D.apagarConta(); fechar(); } catch (er) { erro.textContent = er.message; erro.hidden = false; }
    });
  }

  // Garante login + apelido e então roda a ação (ou guarda para depois do retorno do Google).
  async function exigir(acao, motivo) {
    await D.pronto;
    const u = D.usuario();
    if (u && u.apelido) return acao();
    depois = acao;
    if (u) telaPerfil(true); else telaEntrar(motivo);
  }
  D.aoMudar(u => {
    if (u && !u.apelido && !fundo) telaPerfil(true);
    else if (u && u.apelido && depois && fundo && fundo.querySelector('#sdEmail')) { fechar(); const f = depois; depois = null; f(); }
    else if (u && !u.apelido && fundo && fundo.querySelector('#sdEmail')) telaPerfil(true);
  });

  // Chip de conta: <span data-sd-conta></span>
  function chip(el) {
    const pintar = u => {
      el.innerHTML = u ? `<span>Você: ${D.fotoHtml(u.fotoLogin)}<strong>${esc(u.apelido || 'sem apelido')}</strong></span> <button type="button" class="sd-link" data-c="perfil">Minha conta</button>`
        : `<button type="button" class="sd-btn" data-c="entrar"><i class="fas fa-right-to-bracket" aria-hidden="true"></i>Entrar</button>`;
    };
    el.classList.add('sd-conta-linha');
    el.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (!b) return; b.dataset.c === 'perfil' ? telaPerfil(false) : telaEntrar(); });
    D.aoMudar(pintar); D.pronto.then(() => pintar(D.usuario()));
  }
  const montar = () => document.querySelectorAll('[data-sd-conta]').forEach(chip);
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', montar) : montar();

  // Linha de conta dentro dos jogos: ${SerufoConta.htmlJogo()} na tela do jogo
  const miolo = () => {
    const u = D.usuario();
    return u && u.apelido
      ? `<span>Você: ${D.fotoHtml(u.fotoLogin)}<strong>${esc(u.apelido)}</strong></span> <button type="button" class="sd-jogo-link" data-sd-perfil>Minha conta</button>`
      : `<button type="button" class="sd-jogo-entrar" data-sd-entrar><i class="fas fa-right-to-bracket" aria-hidden="true"></i> Entrar para aparecer no mural</button>`;
  };
  const htmlJogo = () => `<span class="sd-jogo-conta" data-sd-jogo-conta>${miolo()}</span>`;
  const repintar = () => document.querySelectorAll('[data-sd-jogo-conta]').forEach(el => { el.innerHTML = miolo(); });
  D.aoMudar(repintar); D.pronto.then(repintar);
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-sd-entrar],[data-sd-perfil]'); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    D.pronto.then(() => b.hasAttribute('data-sd-perfil') ? telaPerfil(false) : (D.usuario() ? telaPerfil(!D.usuario().apelido) : telaEntrar('Entre para gravar seus recordes no mural dos jogos, curtir e comentar.')));
  }, true);

  window.SerufoConta = { entrar: telaEntrar, perfil: telaPerfil, exigir, esc, htmlJogo, abrir, fechar };
})();
