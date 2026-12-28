/* Camada de dados do serufo.github.io.
   Com chaves em config.js usa o Supabase; sem chaves, simula tudo no localStorage
   (modo de demonstração, para testar as telas antes de criar as contas). */
(() => {
  'use strict';
  const CFG = window.SERUFO_DADOS_CONFIG || {};
  // raiz do site a partir deste arquivo (assets/dados/dados.js), para funcionar também em prévias
  const BASE = new URL('../../', (document.currentScript && document.currentScript.src) || location.origin + '/assets/dados/dados.js').href;

  // ?demo=1 força a demonstração (só neste aparelho, nada vai ao banco): serve para ver telas novas em prévia
  const real = !!(CFG.url && CFG.chave) && !/[?&]demo=1(&|$)/.test(location.search);
  const ouvintes = new Set();
  let usuario = null;   // { id, email, apelido, avisoEmail, avisoPush, provedor }
  let sb = null, erroInicio = null;

  // guarda o apelido para o botão de conta do menu aparecer na hora, sem carregar o banco em toda página
  // Foto do login: só endereços do Google e do GitHub (ou o desenho da demonstração)
  const FOTO_OK = /^https:\/\/(lh3\.googleusercontent\.com|avatars\.githubusercontent\.com)\/[A-Za-z0-9\/_=.?&%:+~-]{1,560}$/;
  const fotoSegura = f => (typeof f === 'string' && (FOTO_OK.test(f) || (!real && /^data:image\/svg\+xml,/.test(f)))) ? f : '';
  const fotoDemo = (letra, cor) => 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="${cor}"/><text x="20" y="26" font-family="Arial" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">${letra}</text></svg>`);
  const lembrarMenu = () => { try { usuario ? localStorage.setItem('serufo-conta-menu', JSON.stringify({ apelido: usuario.apelido || '', foto: fotoSegura(usuario.fotoLogin), modo: real ? 'real' : 'demo' })) : localStorage.removeItem('serufo-conta-menu'); } catch (e) {} };
  const avisar = () => { lembrarMenu(); ouvintes.forEach(f => { try { f(usuario); } catch (e) { console.error(e); } }); };
  const limpaApelido = a => String(a || '').replace(/\s+/g, ' ').trim();
  const apelidoValido = a => /^[A-Za-zÀ-ÿ0-9 _.-]{3,20}$/.test(a);
  const paginaAtual = () => location.pathname.replace(/^\/+/, '').replace(/(index)?\.html$/, '').replace(/\/$/, '').toLowerCase().replace(/[^a-z0-9/_.-]/g, '-') || 'inicio';

  // ---------- Modo de demonstração ----------
  function modDemo() {
    const d = demoBase();
    d.mod = d.mod || { bloqueados: [], comentarios: [
      { id: 901, pagina: 'series/antes-de-assinar', texto: 'Exemplo: ótima aula, vou usar o checklist com minha equipe!', status: 'pendente', motivo: null, criado_em: '2026-12-27T20:10:00Z', autor: 'ex-ana', apelido: 'Exemplo Ana', denuncias: 0 },
      { id: 902, pagina: 'praticas/patrulha-antidengue', texto: 'Exemplo: cheguei na semana 9, alguém passa?', status: 'pendente', motivo: null, criado_em: '2026-12-27T21:02:00Z', autor: 'ex-beto', apelido: 'Exemplo Beto', denuncias: 0 },
      { id: 903, pagina: 'series/ia-sem-complicacao', texto: 'Exemplo: COMPRE SEGUIDORES BARATO em site-qualquer', status: 'publicado', motivo: null, criado_em: '2026-12-26T18:40:00Z', autor: 'ex-spam', apelido: 'Exemplo Spam', denuncias: 2 },
      { id: 904, pagina: 'series/antes-de-assinar', texto: 'Exemplo: comentário que já foi escondido.', status: 'oculto', motivo: '3 denúncias', criado_em: '2026-12-25T11:00:00Z', autor: 'ex-caio', apelido: 'Exemplo Caio', denuncias: 3 }
    ] };
    return d;
  }
  const CH = 'serufo-dados-demo-v1';
  const ler = () => { try { return JSON.parse(localStorage.getItem(CH)) || {}; } catch (e) { return {}; } };
  const gravar = d => { try { localStorage.setItem(CH, JSON.stringify(d)); } catch (e) {} };
  function demoBase() {
    const d = ler();
    d.partidas = d.partidas || [
      { apelido: 'Exemplo Ana', semana: 14, pontos: 41230, data: '2026-12-26', foto: fotoDemo('A', '#7c3aed') },
      { apelido: 'Exemplo Beto', semana: 11, pontos: 30110, data: '2026-12-26' },
      { apelido: 'Exemplo Caio', semana: 9, pontos: 22870, data: '2026-12-27', foto: fotoDemo('C', '#0891b2') },
      { apelido: 'Exemplo Duda', semana: 6, pontos: 12040, data: '2026-12-27' }
    ];
    d.curtidas = d.curtidas || {};       // pagina -> { total, eu }
    d.comentarios = d.comentarios || {}; // pagina -> [ { id, apelido, texto, data, status, meu } ]
    return d;
  }
  const demo = {
    async iniciar() { const d = demoBase(); usuario = d.usuario || null; gravar(d); },
    async entrar(provedor, email) {
      const d = demoBase();
      d.usuario = d.usuario || { id: 'demo', email: email || 'voce@exemplo.com', apelido: null, avisoEmail: false, avisoPush: false, provedor, fotoLogin: provedor === 'email' ? '' : fotoDemo('V', '#15803d'), foto: '' };
      gravar(d); usuario = d.usuario; avisar(); return { ok: true, mensagem: provedor === 'email' ? 'Na versão real chega um link no seu e-mail. Aqui na demonstração você já entrou.' : null };
    },
    async sair() { const d = demoBase(); delete d.usuario; gravar(d); usuario = null; avisar(); },
    async salvarPerfil(p) {
      const d = demoBase(); if (!d.usuario) throw new Error('Entre primeiro.');
      if ('mostrarFoto' in p) { if (p.mostrarFoto && !d.usuario.fotoLogin) throw new Error('Seu login não tem foto. Entre com Google ou GitHub para usar a foto.'); d.usuario.foto = p.mostrarFoto ? d.usuario.fotoLogin : ''; p = { ...p }; delete p.mostrarFoto; }
      Object.assign(d.usuario, p); gravar(d); usuario = d.usuario; avisar();
    },
    async apagarConta() { localStorage.removeItem(CH); usuario = null; avisar(); },
    async registrarPartida(r) {
      const d = demoBase(); if (!usuario || !usuario.apelido) throw new Error('Entre e escolha um apelido.');
      const ant = r.rodada && d.partidas.find(x => x.rodada === r.rodada);
      if (ant) { if (r.semana > ant.semana || (r.semana === ant.semana && r.pontos > ant.pontos)) Object.assign(ant, { semana: r.semana, pontos: r.pontos }); }
      else d.partidas.push({ apelido: usuario.apelido, semana: r.semana, pontos: r.pontos, data: new Date().toISOString().slice(0, 10), meu: true, rodada: r.rodada || null });
      d.partidas.forEach(x => { if (x.apelido === usuario.apelido) x.foto = usuario.foto || ''; });
      gravar(d);
      const m = await demo.mural(r.jogo, 1000);
      const pos = m.findIndex(x => x.apelido === usuario.apelido) + 1;
      return { gravada: true, no_mural: true, posicao: pos };
    },
    async mural(jogo, limite = 20) {
      const melhores = {};
      for (const p of demoBase().partidas) {
        const a = melhores[p.apelido];
        if (!a || p.semana > a.semana || (p.semana === a.semana && p.pontos > a.pontos)) melhores[p.apelido] = p;
      }
      return Object.values(melhores).sort((a, b) => b.semana - a.semana || b.pontos - a.pontos).slice(0, limite)
        .map((p, i) => { const eu = !!usuario && p.apelido === usuario.apelido; return { posicao: i + 1, apelido: p.apelido, semana: p.semana, pontos: p.pontos, data: p.data, foto: fotoSegura(eu ? usuario.foto : p.foto), eu }; });
    },
    async curtidas(pagina) { const c = demoBase().curtidas[pagina] || { total: 0, eu: false }; return { total: c.total, curtiu: !!usuario && c.eu }; },
    async curtir(pagina, sim) {
      const d = demoBase(); const c = d.curtidas[pagina] || { total: 0, eu: false };
      if (sim !== c.eu) { c.total += sim ? 1 : -1; c.eu = sim; }
      d.curtidas[pagina] = c; gravar(d); return { total: c.total, curtiu: c.eu };
    },
    async comentarios(pagina) {
      return (demoBase().comentarios[pagina] || []).filter(c => c.status === 'publicado' || c.meu)
        .map(c => ({ ...c, meu: !!usuario && c.meu, foto: fotoSegura(c.meu && usuario ? usuario.foto : c.foto) }));
    },
    async comentar(pagina, texto) {
      const d = demoBase(); if (!usuario || !usuario.apelido) throw new Error('Entre e escolha um apelido.');
      const lista = d.comentarios[pagina] = d.comentarios[pagina] || [];
      const primeiro = !Object.values(d.comentarios).flat().some(c => c.meu && c.status === 'publicado');
      const link = /(https?:\/\/|www\.|\.com\b|@[a-z0-9-]+\.[a-z])/i.test(texto);
      const status = primeiro || link ? 'pendente' : 'publicado';
      lista.push({ id: Date.now(), apelido: usuario.apelido, texto, data: new Date().toISOString(), status, meu: true });
      gravar(d); return { status };
    },
    async aprovarDemo(pagina) { // só existe na demonstração, para ver o fluxo completo
      const d = demoBase(); (d.comentarios[pagina] || []).forEach(c => { if (c.meu) c.status = 'publicado'; }); gravar(d);
    },
    async apagarComentario(id) { const d = demoBase(); for (const k in d.comentarios) d.comentarios[k] = d.comentarios[k].filter(c => !(c.id === id && c.meu)); gravar(d); },
    async denunciar() { return true; },
    // moderação de exemplo: na demonstração quem entra é tratado como moderador
    async ehModerador() { return !!usuario; },
    async modComentarios(filtro) {
      const d = modDemo(); const f = { pendentes: c => c.status === 'pendente', denunciados: c => c.denuncias > 0 && c.status !== 'oculto',
        ocultos: c => c.status === 'oculto', publicados: c => c.status === 'publicado' }[filtro] || (() => false);
      return d.mod.comentarios.filter(f).map(c => Object.assign({}, c, { autor_banido: d.mod.bloqueados.includes(c.autor) }));
    },
    async moderar(id, status) {
      const d = modDemo();
      if (status === 'apagar') d.mod.comentarios = d.mod.comentarios.filter(c => c.id !== id);
      else d.mod.comentarios.forEach(c => { if (c.id === id) { c.status = status; c.motivo = status === 'oculto' ? 'moderação' : null; if (status === 'publicado') c.denuncias = 0; } });
      gravar(d); return status;
    },
    async bloqueados() {
      const d = modDemo();
      return d.mod.bloqueados.map(id => ({ id, apelido: (d.mod.comentarios.find(c => c.autor === id) || { apelido: id }).apelido,
        comentarios: d.mod.comentarios.filter(c => c.autor === id).length }));
    },
    async enviarAviso(a) {
      const d = modDemo(); d.mod.avisos = d.mod.avisos || [];
      if (a.modo === 'contar') return { inscritos: 42, meus: 1 };
      if (a.modo === 'teste' && 'Notification' in window && Notification.permission === 'granted' && navigator.serviceWorker) {
        // na demonstração, o teste aparece como notificação local neste aparelho
        const reg = await navigator.serviceWorker.getRegistration(BASE + 'avisos/');
        const ic = BASE + 'assets/avisos/icone-' + a.tema + '.png';
        if (reg) await reg.showNotification(a.titulo, { body: a.texto, icon: ic, badge: BASE + 'assets/avisos/selo-' + a.tema + '.png',
          image: a.imagem === 'capa' ? BASE + 'assets/avisos/capa-' + a.tema + '.jpg' : undefined,
          actions: (a.botoes || []).map((b, i) => ({ action: 'b' + i, title: b.titulo })) });
      }
      const r = { modo: a.modo, enviados: a.modo === 'todos' ? 42 : 1, removidos: 0, falhas: 0, inscritos: 42 };
      d.mod.avisos.unshift({ criado_em: new Date().toISOString(), modo: a.modo, titulo: a.titulo, texto: a.texto, tema: a.tema, enviados: r.enviados, removidos: 0, falhas: 0 });
      gravar(d); return r;
    },
    async avisos() { return (modDemo().mod.avisos || []).slice(0, 20); },
    async bloquear(id, sim) {
      const d = modDemo();
      d.mod.bloqueados = d.mod.bloqueados.filter(x => x !== id); if (sim) d.mod.bloqueados.push(id);
      if (sim) d.mod.comentarios.forEach(c => { if (c.autor === id && c.status !== 'oculto') { c.status = 'oculto'; c.motivo = 'autor bloqueado'; } });
      gravar(d); return sim;
    }
  };

  // ---------- Supabase ----------
  function carregarScript(src) {
    return new Promise((ok, erro) => {
      if (window.supabase && window.supabase.createClient) return ok();
      const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = () => erro(new Error('Não deu para carregar o banco de dados.'));
      document.head.appendChild(s);
    });
  }
  async function lerPerfil(u) {
    const { data } = await sb.from('perfis').select('*').eq('id', u.id).maybeSingle();
    const meta = u.user_metadata || {}, fotoLogin = fotoSegura(meta.avatar_url || meta.picture || '');
    let foto = data && data.foto ? data.foto : '';
    // a foto do Google/GitHub muda de endereço às vezes: quem ligou a foto fica com a atual
    if (foto && fotoLogin && foto !== fotoLogin) { const r = await sb.from('perfis').update({ foto: fotoLogin }).eq('id', u.id); if (!r.error) foto = fotoLogin; }
    return { id: u.id, email: u.email, provedor: (u.app_metadata || {}).provider, apelido: data ? data.apelido : null,
      avisoEmail: data ? data.aviso_email : false, avisoPush: data ? data.aviso_push : false, fotoLogin, foto };
  }
  const erroAmigavel = e => {
    const m = (e && e.message) || String(e);
    if (/duplicate key|perfis_apelido_key/.test(m)) return new Error('Esse apelido já está em uso. Tente outro.');
    if (/check constraint/.test(m)) return new Error('Use de 3 a 20 letras, números, espaço, ponto, hífen ou sublinhado.');
    return new Error(m);
  };
  const supa = {
    async iniciar() {
      await carregarScript(BASE + 'assets/dados/supabase-2.121.0.js'); // cópia local da biblioteca oficial (MIT)
      sb = window.supabase.createClient(CFG.url, CFG.chave, { auth: { persistSession: true, detectSessionInUrl: true, flowType: 'pkce' } });
      const { data } = await sb.auth.getSession();
      usuario = data.session ? await lerPerfil(data.session.user) : null;
      sb.auth.onAuthStateChange((_ev, sessao) => {
        // a biblioteca pede para não chamar o banco dentro deste aviso: isso trava todas as leituras
        setTimeout(async () => {
          const antes = usuario && usuario.id;
          try { usuario = sessao ? (antes === sessao.user.id ? usuario : await lerPerfil(sessao.user)) : null; }
          catch (e) { console.error(e); }
          avisar();
        }, 0);
      });
    },
    async entrar(provedor, email) {
      const volta = location.href.split('#')[0];
      if (provedor === 'email') {
        const { error } = await sb.auth.signInWithOtp({ email, options: { emailRedirectTo: volta } });
        if (error) throw erroAmigavel(error);
        return { ok: true, mensagem: 'Enviamos um link para ' + email + '. Abra o e-mail neste aparelho para entrar.' };
      }
      const { error } = await sb.auth.signInWithOAuth({ provider: provedor, options: { redirectTo: volta } });
      if (error) throw erroAmigavel(error);
      return { ok: true };
    },
    async sair() { await sb.auth.signOut(); usuario = null; avisar(); },
    async salvarPerfil(p) {
      if (!usuario) throw new Error('Entre primeiro.');
      const linha = { id: usuario.id };
      if ('apelido' in p) linha.apelido = p.apelido;
      if ('avisoEmail' in p) linha.aviso_email = !!p.avisoEmail;
      if ('avisoPush' in p) linha.aviso_push = !!p.avisoPush;
      if ('mostrarFoto' in p) {
        if (p.mostrarFoto && !usuario.fotoLogin) throw new Error('Seu login não tem foto. Entre com Google ou GitHub para usar a foto.');
        linha.foto = p.mostrarFoto ? usuario.fotoLogin : null;
      }
      const { error } = await sb.from('perfis').upsert(linha);
      if (error) throw erroAmigavel(error);
      const novo = { ...p }; if ('mostrarFoto' in novo) { novo.foto = novo.mostrarFoto ? usuario.fotoLogin : ''; delete novo.mostrarFoto; }
      Object.assign(usuario, novo); avisar();
    },
    async apagarConta() { // apaga perfil, partidas, curtidas, comentários e inscrições (cascata)
      if (!usuario) return;
      const { error } = await sb.from('perfis').delete().eq('id', usuario.id);
      if (error) throw erroAmigavel(error);
      await supa.sair();
    },
    async registrarPartida(r) {
      const args = { p_jogo: r.jogo, p_semana: r.semana, p_pontos: r.pontos,
        p_duracao: Math.round(r.duracao), p_focos: r.focos || 0, p_mosquitos: r.mosquitos || 0, p_versao: r.versao || null };
      if (r.rodada) args.p_rodada = r.rodada; // a mesma partida do arcade, gravada a cada semana: o banco atualiza a linha
      const { data, error } = await sb.rpc('registrar_partida', args);
      if (error) throw erroAmigavel(error);
      return data;
    },
    async mural(jogo, limite = 20) {
      const { data, error } = await sb.from('mural_arcade').select('*').eq('jogo', jogo)
        .order('semana', { ascending: false }).order('pontos', { ascending: false }).limit(limite);
      if (error) throw erroAmigavel(error);
      return data.map((p, i) => ({ posicao: i + 1, apelido: p.apelido, semana: p.semana, pontos: p.pontos, data: p.criado_em.slice(0, 10), foto: fotoSegura(p.foto), eu: !!usuario && p.apelido === usuario.apelido }));
    },
    async curtidas(pagina) {
      const { data } = await sb.from('curtidas_total').select('total').eq('pagina', pagina).maybeSingle();
      let curtiu = false;
      if (usuario) { const r = await sb.from('curtidas').select('pagina').eq('pagina', pagina).eq('user_id', usuario.id).maybeSingle(); curtiu = !!r.data; }
      return { total: data ? data.total : 0, curtiu };
    },
    async curtir(pagina, sim) {
      if (!usuario || !usuario.apelido) throw new Error('Entre e escolha um apelido.');
      const r = sim ? await sb.from('curtidas').insert({ pagina }) : await sb.from('curtidas').delete().eq('pagina', pagina).eq('user_id', usuario.id);
      if (r.error && !/duplicate/.test(r.error.message)) throw erroAmigavel(r.error);
      return supa.curtidas(pagina);
    },
    async comentarios(pagina) {
      const pub = await sb.from('comentarios_publicos').select('*').eq('pagina', pagina).order('criado_em').limit(200);
      if (pub.error) throw erroAmigavel(pub.error);
      let lista = pub.data.map(c => ({ id: c.id, apelido: c.apelido, texto: c.texto, data: c.criado_em, status: 'publicado', meu: false, foto: fotoSegura(c.foto) }));
      if (usuario) {
        const meus = await sb.from('comentarios').select('id, texto, status, criado_em').eq('pagina', pagina).eq('user_id', usuario.id);
        const ids = new Set((meus.data || []).map(c => c.id));
        lista = lista.map(c => ({ ...c, meu: ids.has(c.id) }));
        (meus.data || []).filter(c => c.status === 'pendente').forEach(c => lista.push({ id: c.id, apelido: usuario.apelido, texto: c.texto, data: c.criado_em, status: 'pendente', meu: true, foto: fotoSegura(usuario.foto) }));
        lista.sort((a, b) => a.data < b.data ? -1 : 1);
      }
      return lista;
    },
    async comentar(pagina, texto) {
      const { data, error } = await sb.rpc('comentar', { p_pagina: pagina, p_texto: texto });
      if (error) throw erroAmigavel(error);
      return data;
    },
    async apagarComentario(id) { const { error } = await sb.from('comentarios').delete().eq('id', id); if (error) throw erroAmigavel(error); },
    async denunciar(id) { const { error } = await sb.from('denuncias').insert({ comentario_id: id }); if (error && !/duplicate/.test(error.message)) throw erroAmigavel(error); return true; },
    // moderação: cada função confere no banco se quem chama é moderador
    async ehModerador() { if (!usuario) return false; const { data, error } = await sb.rpc('eh_moderador'); if (error) throw erroAmigavel(error); return !!data; },
    async modComentarios(filtro) { const { data, error } = await sb.rpc('moderacao_comentarios', { p_filtro: filtro }); if (error) throw erroAmigavel(error); return data || []; },
    async moderar(id, status) { const { data, error } = await sb.rpc('moderar_comentario', { p_id: id, p_status: status }); if (error) throw erroAmigavel(error); return data; },
    async bloqueados() { const { data, error } = await sb.rpc('moderacao_perfis_bloqueados'); if (error) throw erroAmigavel(error); return data || []; },
    async bloquear(id, sim) { const { data, error } = await sb.rpc('bloquear_perfil', { p_id: id, p_bloquear: !!sim }); if (error) throw erroAmigavel(error); return data; },
    // envio de notificações: a função enviar-aviso confere no servidor se a conta é moderadora
    async enviarAviso(a) {
      const { data, error } = await sb.functions.invoke('enviar-aviso', { body: a });
      if (error) {
        let msg = error.message;
        try { const j = await error.context.json(); if (j && j.erro) msg = j.erro; } catch (e) {}
        throw new Error(/Failed to send|fetch/i.test(msg) ? 'Não consegui falar com a função enviar-aviso. Ela precisa ser publicada de novo no Supabase com o código novo.' : msg);
      }
      return data;
    },
    async avisos() { const { data, error } = await sb.from('avisos_enviados').select('criado_em, modo, titulo, texto, tema, enviados, removidos, falhas').order('criado_em', { ascending: false }).limit(20); if (error) throw erroAmigavel(error); return data || []; }
  };

  // ---------- Notificações push ----------
  const b64 = s => { const p = '='.repeat((4 - s.length % 4) % 4); const r = atob((s + p).replace(/-/g, '+').replace(/_/g, '/')); return Uint8Array.from(r, c => c.charCodeAt(0)); };
  const pushSuportado = () => 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window;
  // Chamar direto no toque do usuário (o Chrome do Android ignora pedidos que chegam depois de uma espera).
  // Guarda o que aconteceu para mostrar um detalhe técnico quando der errado.
  let pedindo = null, ultimoPedido = null;
  function pedirPermissao() {
    if (!('Notification' in window)) return Promise.resolve('denied');
    const antes = Notification.permission;
    if (antes !== 'default') { ultimoPedido = { antes, depois: antes, ms: 0 }; return Promise.resolve(antes); }
    if (!pedindo) {
      const t0 = performance.now(), gesto = !!(navigator.userActivation && navigator.userActivation.isActive);
      pedindo = Promise.resolve(Notification.requestPermission())
        .then(r => { ultimoPedido = { antes, depois: r, ms: Math.round(performance.now() - t0), gesto }; return r; })
        .finally(() => { pedindo = null; });
    }
    return pedindo;
  }
  function detalhePush(extra) {
    const p = ultimoPedido || {};
    const cr = (navigator.userAgent.match(/Chrome\/(\d+)/) || [])[1];
    return ' [detalhe: ' + [p.antes ? 'antes=' + p.antes : '', p.depois ? 'depois=' + p.depois : '', p.ms != null ? p.ms + ' ms' : '',
      p.gesto === false ? 'sem toque' : '', 'agora=' + (window.Notification ? Notification.permission : '-'),
      cr ? 'Chrome ' + cr : '', window.isSecureContext ? '' : 'inseguro', extra || ''].filter(Boolean).join(', ') + ']';
  }
  async function ativarPush() {
    if (!pushSuportado()) throw new Error(/iPhone|iPad/.test(navigator.userAgent)
      ? 'No iPhone, as notificações só funcionam com o site instalado na Tela de Início (iOS 16.4 ou mais novo). No Safari, toque em Compartilhar > Adicionar à Tela de Início, abra o site pelo ícone novo, entre com Google ou GitHub e ative as notificações em Minha conta. O link por e-mail abre no Safari, fora do app, então nesse caso use Google ou GitHub.'
      : 'Este navegador não aceita notificações.' + detalhePush());
    const perm = Notification.permission === 'granted' ? 'granted' : await pedirPermissao();
    const p = ultimoPedido || {};
    if (perm !== 'granted') throw new Error((perm === 'default'
      ? 'A janela de permissão não apareceu ou foi fechada. Toque em Salvar de novo com a opção de notificação marcada e escolha Permitir.'
      : /Android/.test(navigator.userAgent)
        // Chrome do Android: quando a janela é fechada ou ignorada algumas vezes, ele recusa sozinho por cerca de uma semana,
        // e o site não aparece em Bloqueados. "Limpar e redefinir" desfaz isso.
        ? 'O Chrome está recusando as notificações deste site sem mostrar a janela. Isso acontece quando a janela foi fechada ou ignorada algumas vezes: o Chrome segura novos pedidos por cerca de uma semana, e o site não aparece na lista de bloqueados. Para liberar agora: no Chrome, toque em ⋮ > Configurações > Configurações do site > Todos os sites > serufo.github.io > Limpar e redefinir. Você vai precisar entrar de novo. Depois volte, entre, marque a notificação, toque em Salvar e escolha Permitir.'
          : 'As notificações estão bloqueadas neste navegador. Para liberar: clique no ícone ao lado do endereço, abra as permissões do site, mude Notificações para Permitir, recarregue a página e ative de novo.') + detalhePush());
    let etapa = 'registro';
    try {
    const reg = await navigator.serviceWorker.register(BASE + 'avisos/sw.js', { scope: BASE + 'avisos/' });
    if (!real || !CFG.vapidPublica) return { demo: true }; // demonstração: só pede a permissão
    if (!reg.active) await new Promise(ok => { const w = reg.installing || reg.waiting; if (!w) return ok(); w.addEventListener('statechange', () => { if (w.state === 'activated') ok(); }); setTimeout(ok, 5000); });
    etapa = 'inscricao';
    const ins = (await reg.pushManager.getSubscription()) || await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64(CFG.vapidPublica) });
    const j = ins.toJSON();
    etapa = 'gravar';
    const { error } = await sb.from('push_inscricoes').upsert({ endpoint: j.endpoint, p256dh: j.keys.p256dh, auth_chave: j.keys.auth });
    if (error) throw erroAmigavel(error);
    return { ok: true };
    } catch (e) {
      // permissão dada, mas falhou depois: diz em que etapa, para não parecer bloqueio
      throw new Error('A permissão foi dada, mas não consegui ligar as notificações (' + ({ registro: 'registro do serviço', inscricao: 'inscrição no Chrome', gravar: 'gravação no banco' }[etapa]) + '). Tente de novo em instantes.' + detalhePush((e && (e.name || '') + ' ' + (e.message || '')).trim().slice(0, 80)));
    }
  }
  async function desativarPush() {
    if (!pushSuportado()) return;
    const reg = await navigator.serviceWorker.getRegistration(BASE + 'avisos/');
    const ins = reg && await reg.pushManager.getSubscription();
    if (ins) { if (real && sb) await sb.from('push_inscricoes').delete().eq('endpoint', ins.endpoint); await ins.unsubscribe(); }
  }

  try { if ('serviceWorker' in navigator) navigator.serviceWorker.getRegistration(BASE + 'avisos/').then(r => r && r.update()).catch(() => {}); } catch (e) {}
  // O mural é público: lê direto da API, sem esperar a sessão, para aparecer mesmo se o login travar
  async function muralPublico(jogo, limite = 20) {
    const q = 'select=*&jogo=eq.' + encodeURIComponent(jogo) + '&order=semana.desc,pontos.desc&limit=' + (+limite || 20);
    const ctl = 'AbortController' in window ? new AbortController() : null, t = ctl && setTimeout(() => ctl.abort(), 15000);
    let r;
    try { r = await fetch(CFG.url + '/rest/v1/mural_arcade?' + q, { headers: { apikey: CFG.chave }, signal: ctl && ctl.signal }); }
    catch (e) { throw new Error(e && e.name === 'AbortError' ? 'O banco demorou demais para responder.' : 'Sem conexão com o banco.'); }
    finally { if (t) clearTimeout(t); }
    if (!r.ok) throw new Error('O banco respondeu com erro ' + r.status + '.');
    const data = await r.json();
    return data.map((p, i) => ({ posicao: i + 1, apelido: p.apelido, semana: p.semana, pontos: p.pontos, data: String(p.criado_em || '').slice(0, 10), foto: fotoSegura(p.foto), eu: !!usuario && p.apelido === usuario.apelido }));
  }
  const motor = real ? supa : demo;
  const pronto = motor.iniciar().then(avisar).catch(e => { erroInicio = e; console.error(e); });
  const exigeBanco = () => { if (real && !sb) throw new Error('O banco não respondeu (' + ((erroInicio && erroInicio.message) || 'sem detalhes') + ').'); };
  window.SerufoDados = {
    modo: real ? 'real' : 'demo', pronto, novaRodada: () => (window.crypto && crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, () => (Math.random() * 16 | 0).toString(16))), base: BASE, paginaAtual, apelidoValido, limpaApelido, pushSuportado, fotoSegura,
    fotoHtml: (f, cls) => { f = fotoSegura(f); return f ? `<img class="sd-foto${cls ? ' ' + cls : ''}" src="${f.replace(/"/g, '%22')}" alt="" width="24" height="24" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">` : ''; },
    usuario: () => usuario,
    aoMudar(f) { ouvintes.add(f); return () => ouvintes.delete(f); },
    erroInicio: () => erroInicio,
    entrar: (p, email) => pronto.then(exigeBanco).then(() => motor.entrar(p, email)),
    sair: () => pronto.then(() => desativarPush().catch(() => {})).then(() => motor.sair()),
    salvarPerfil: p => pronto.then(exigeBanco).then(() => motor.salvarPerfil(p)),
    apagarConta: () => pronto.then(() => desativarPush().catch(() => {})).then(() => motor.apagarConta()),
    registrarPartida: r => pronto.then(exigeBanco).then(() => motor.registrarPartida(r)),
    mural: (j, n) => real ? muralPublico(j, n) : pronto.then(() => motor.mural(j, n)),
    curtidas: p => pronto.then(exigeBanco).then(() => motor.curtidas(p)),
    curtir: (p, s) => pronto.then(exigeBanco).then(() => motor.curtir(p, s)),
    comentarios: p => pronto.then(exigeBanco).then(() => motor.comentarios(p)),
    comentar: (p, t) => pronto.then(exigeBanco).then(() => motor.comentar(p, t)),
    apagarComentario: id => pronto.then(exigeBanco).then(() => motor.apagarComentario(id)),
    denunciar: id => pronto.then(exigeBanco).then(() => motor.denunciar(id)),
    aprovarDemo: p => real ? Promise.resolve() : demo.aprovarDemo(p),
    moderacao: {
      ehModerador: () => pronto.then(exigeBanco).then(() => motor.ehModerador()),
      comentarios: f => pronto.then(exigeBanco).then(() => motor.modComentarios(f)),
      moderar: (id, st) => pronto.then(exigeBanco).then(() => motor.moderar(id, st)),
      bloqueados: () => pronto.then(exigeBanco).then(() => motor.bloqueados()),
      bloquear: (id, sim) => pronto.then(exigeBanco).then(() => motor.bloquear(id, sim)),
      enviarAviso: a => pronto.then(exigeBanco).then(() => motor.enviarAviso(a)),
      avisos: () => pronto.then(exigeBanco).then(() => motor.avisos())
    },
    ativarPush, desativarPush, pedirPermissao
  };
})();
