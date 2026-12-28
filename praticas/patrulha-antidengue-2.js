/* Patrulha Antidengue 2: o bairro visto de cima. Jogo 2D em canvas, sem bibliotecas.
   Serufo · serufo.github.io · Desenhado todo em código. */
(() => {
  'use strict';

  // ---------- Medidas ----------
  const W = 960, H = 540, ONDAS = 5;
  const RUA = 110, CALC = 20;
  const QX = [110, 700, 1290, 1880], QY = [110, 580, 1050], QW = 480, QH = 360;
  const MW = 2470, MH = 1520;
  const palco = document.getElementById('jogo');
  const area = document.getElementById('jogoArea');
  const tela = document.getElementById('jogoTela');
  const ctx = tela.getContext('2d');
  const camada = document.getElementById('jogoCamada');
  const reduzMov = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const rnd = (a, b) => a + Math.random() * (b - a);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const dist = (ax, ay, bx, by) => Math.hypot(ax - bx, ay - by);
  let semente = 20261227;
  const srnd = () => { semente = (semente * 1103515245 + 12345) % 2147483648; return semente / 2147483648; };

  // ---------- Bairro ----------
  const casas = [], slotsBase = [], arvores = [], entulho = [], carros = [];
  const CORES_TELHADO = ['#c4553a', '#b34a3a', '#8f5aa8', '#3f7fb5', '#c98a2e', '#5f8f4a', '#9a5b3c'];
  const quarteiroes = [];
  QY.forEach((qy, r) => QX.forEach((qx, c) => {
    const tipo = (r === 1 && c === 1) ? 'praca' : (r === 2 && c === 2) ? 'terreno' : 'casas';
    quarteiroes.push({ x: qx, y: qy, tipo });
  }));
  function addSlot(tipo, x, y, onda, extra = {}) { slotsBase.push({ tipo, x, y, onda, ...extra }); }
  const ONDA_TIPO = { pneu: 1, balde: 1, vaso: 2, garrafa: 2, caixa: 3, calha: 3, lata: 4, lona: 4, piscina: 5 };
  quarteiroes.forEach(q => {
    const ix = q.x + CALC, iy = q.y + CALC, iw = QW - 2 * CALC, ih = QH - 2 * CALC;
    if (q.tipo === 'casas') {
      for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) {
        const lx = ix + i * iw / 2, ly = iy + j * ih / 2, lw = iw / 2, lh = ih / 2;
        const hw = 118, hh = 86;
        const hx = i === 0 ? lx + lw - hw - 18 : lx + 18, hy = j === 0 ? ly + lh - hh - 16 : ly + 16;
        const casa = { x: hx, y: hy, w: hw, h: hh, cor: CORES_TELHADO[Math.floor(srnd() * CORES_TELHADO.length)], vert: srnd() < 0.5 };
        casas.push(casa);
        // quintal: lado de fora (rua)
        const qxs = i === 0 ? lx + 34 : lx + lw - 34, qys = j === 0 ? ly + 34 : ly + lh - 34;
        const tiposQuintal = ['pneu', 'balde', 'vaso', 'garrafa', 'lata', 'lona', 'pneu', 'balde', 'vaso'];
        const t1 = tiposQuintal[Math.floor(srnd() * tiposQuintal.length)];
        addSlot(t1, qxs, j === 0 ? ly + lh * 0.55 : ly + lh * 0.45, ONDA_TIPO[t1]);
        let t2 = null;
        if (srnd() < 0.6) { t2 = tiposQuintal[Math.floor(srnd() * tiposQuintal.length)]; addSlot(t2, i === 0 ? lx + lw * 0.42 : lx + lw * 0.58, qys, ONDA_TIPO[t2]); }
        const tetoR = srnd();
        if (tetoR < 0.3) addSlot('caixa', hx + hw / 2 + (i === 0 ? 22 : -22), hy + hh / 2, 3, { teto: true });
        else if (tetoR < 0.5) addSlot('calha', hx + hw / 2, j === 0 ? hy + 4 : hy + hh - 4, 3, { teto: true, larg: hw - 10 });
        if (!t2 && srnd() < 0.35) addSlot('piscina', i === 0 ? lx + 50 : lx + lw - 50, j === 0 ? ly + 38 : ly + lh - 38, 5);
      }
    } else if (q.tipo === 'praca') {
      for (let k = 0; k < 14; k++) arvores.push({ x: ix + 20 + srnd() * (iw - 40), y: iy + 20 + srnd() * (ih - 40), r: 18 + srnd() * 12 });
      // parquinho de pneus e lixeiras
      addSlot('pneu', ix + iw * 0.3, iy + ih * 0.35, 1, { cor: '#e04848' });
      addSlot('pneu', ix + iw * 0.36, iy + ih * 0.35, 1, { cor: '#f2c230' });
      addSlot('lata', ix + iw * 0.72, iy + ih * 0.3, 4);
      addSlot('garrafa', ix + iw * 0.62, iy + ih * 0.72, 2);
      addSlot('vaso', ix + iw * 0.2, iy + ih * 0.75, 2);
    } else {
      for (let k = 0; k < 9; k++) entulho.push({ x: ix + 30 + srnd() * (iw - 60), y: iy + 30 + srnd() * (ih - 60), r: 14 + srnd() * 16 });
      [[0.2, 0.25], [0.28, 0.3], [0.5, 0.2], [0.75, 0.3], [0.3, 0.7], [0.6, 0.65], [0.82, 0.75]].forEach(([a, b], k) => {
        const t = ['pneu', 'pneu', 'lona', 'pneu', 'lata', 'garrafa', 'balde'][k]; addSlot(t, ix + iw * a, iy + ih * b, ONDA_TIPO[t]);
      });
    }
  });
  // carros estacionados (enfeite)
  for (let k = 0; k < 12; k++) {
    const hor = srnd() < 0.5;
    const cor = ['#e04848', '#3b82f6', '#f2c230', '#e2e8f0', '#16a34a', '#334155'][Math.floor(srnd() * 6)];
    if (hor) { const r = Math.floor(srnd() * 4), y = [0, 470, 940, 1410][r] + 22 + (srnd() < 0.5 ? 0 : 66); carros.push({ x: 160 + srnd() * 2150, y, ang: 0, cor }); }
    else { const c = Math.floor(srnd() * 5), x = [0, 590, 1180, 1770, 2360][c] + 22 + (srnd() < 0.5 ? 0 : 66); carros.push({ x, y: 160 + srnd() * 1200, ang: Math.PI / 2, cor }); }
  }

  const NOME_FEITO = { pneu: 'Pneu recolhido!', vaso: 'Areia no prato!', calha: 'Calha limpa!', balde: 'Balde virado!',
    caixa: 'Caixa tampada!', garrafa: 'Garrafa no lixo!', lona: 'Lona esticada!', lata: 'Lata no lixo!', piscina: 'Piscina tratada!' };
  const VOLTA = { pneu: 1, lata: 1, garrafa: 1, balde: 1 };
  const CONF = [null,
    { enchentes: 7, intervalo: 7.5, tempo: 100, vel: 66, estagio: 11, cria: 6.5, entram: 2 },
    { enchentes: 11, intervalo: 6.5, tempo: 105, vel: 74, estagio: 10.5, cria: 6, entram: 3 },
    { enchentes: 14, intervalo: 6, tempo: 110, vel: 82, estagio: 10, cria: 5.5, entram: 4 },
    { enchentes: 17, intervalo: 5.5, tempo: 115, vel: 90, estagio: 9.5, cria: 5, entram: 5 },
    { enchentes: 21, intervalo: 5, tempo: 120, vel: 98, estagio: 9, cria: 4.6, entram: 6 }];
  // Modo arcade: semanas sem fim, cada uma um pouco mais difícil (a semana 1 é igual à do modo normal).
  // As mesmas fórmulas vão para o servidor (teto de pontos e de tempo) para conferir o placar do mural.
  // Com no máximo 48 chuvas e intervalo de pelo menos 2,6 s, a última chuva sempre cai antes do fim da semana.
  function confArcade(n) {
    const k = Math.exp(-(n - 1) / 10);
    return {
      enchentes: Math.min(48, Math.round(Math.min(36, 7 + 3.2 * Math.pow(n - 1, 0.85)) + Math.max(0, n - 40) * 0.25)),
      intervalo: 2.6 + 4.9 * Math.exp(-(n - 1) / 9),
      tempo: 100 + Math.min(40, 2.5 * (n - 1)),
      vel: Math.min(160, 66 + 48 * (1 - k) + Math.max(0, n - 30) * 0.4),
      estagio: 5.5 + 5.5 * k,
      cria: 3.2 + 3.3 * k,
      entram: Math.min(14, 2 + Math.floor((n - 1) * 0.7))
    };
  }
  const MURAL_JOGO = 'patrulha-antidengue-2', PENDENTE = 'patrulha-antidengue-2-arcade-pendente';
  const URL_MURAL = 'https://serufo.github.io/praticas/patrulha-antidengue-2.html#mural';
  const DICAS = [null,
    { titulo: 'Pneus e baldes', texto: 'Pneus parados acumulam água e viram criadouro. Guarde pneus em local coberto ou leve a um ponto de descarte. Baldes ficam secos e de boca para baixo.', fonte: 'Agência Gov (Ministério da Saúde) e Fiocruz', icone: 'pneu' },
    { titulo: 'Pratos de vasos e garrafas', texto: 'Coloque areia nos pratos dos vasos, ou lave-os toda semana com bucha. Esvazie garrafas PET e potes e guarde de boca para baixo.', fonte: 'Agência Gov (Ministério da Saúde) e Fiocruz', icone: 'vaso' },
    { titulo: "Caixa d'água e calhas", texto: "Caixas d'água e tambores foram os criadouros mais comuns nos levantamentos de 2023: cerca de 4 em cada 10 locais com larvas. Caixa sempre bem vedada, calhas limpas e sem folhas.", fonte: 'Ministério da Saúde (via Conass) e Fiocruz', icone: 'caixa' },
    { titulo: 'Lixo, entulho e lonas', texto: 'Amarre bem os sacos de lixo e não acumule sucata e entulho. Lona só bem esticada. Os ovos medem cerca de 0,5 mm e resistem até 1 ano no seco: esfregue a parede dos recipientes com bucha.', fonte: 'Agência Gov, Ministério da Saúde e Fiocruz', icone: 'lata' }];
  const HISTORIA = [
    { titulo: 'Um ano depois', texto: 'O Jardim Esperança cresceu: agora são 10 quarteirões de casas, uma praça e um terreno baldio cheio de pneus.' },
    { titulo: 'Visto de cima', texto: 'Ande pelas ruas e quintais. As setas na borda e o mapa no canto mostram onde está cada foco de água parada.' },
    { titulo: 'Caminhão do fumacê', texto: 'Quando o risco do bairro passa de 40%, é surto e o caminhão do fumacê é liberado. Ele derruba os mosquitos adultos pelo caminho, mas não chega às larvas: os focos você limpa a pé, com a bomba.' },
    { titulo: 'Sua missão', texto: 'Aguente 5 semanas de chuva. Acabe com os focos antes que virem mosquitos e não deixe o risco chegar a 100%.' }];

  // ---------- Estado ----------
  let estado = 'inicio', onda = 1, tempoOnda = 0, pontos = 0, recorde = 0, relogio = 0;
  let slots = [], mosquitos = [], fumaca = [], bombas = [], parts = [], textos = [], chuva = [];
  let fila = [], proxEnchente = 0, chovendo = 0, risco = 0, surto = false, abalo = 0;
  let picadasOnda = 0, avisoFumaca = 0, tutorial = {}, mortosTotal = 0, focosTotal = 0;
  let arcade = false, tempoJogo = 0, recordeArcade = 0, visita = 1.5;
  const conf = () => arcade ? confArcade(onda) : CONF[onda];
  const mult = () => arcade ? 1 + 0.1 * (onda - 1) : 1;
  const ganhar = v => { const g = Math.round(v * mult()); pontos += g; return g; };
  const CAM = { x: 0, y: 0 };
  const jog = { x: 645, y: 525, ang: 0, vx: 0, vy: 0, vida: 5, invul: 0, passo: 0, tanque: 100, bloqueado: false, semUso: 0,
    bombas: 3, recarga: 0, lanca: 0, borrifa: false, emitir: 0, dirigindo: false };
  const cam = { x: 900, y: 525, ang: 0, tanque: 100, emitir: 0, vel: 0 }; // caminhão
  const teclas = { cima: false, baixo: false, esq: false, dir: false, fumaca: false };
  const joy = { ativo: false, dx: 0, dy: 0 };
  try { recorde = +localStorage.getItem('patrulha-antidengue-2-recorde') || 0; recordeArcade = +localStorage.getItem('patrulha-antidengue-2-recorde-arcade') || 0; } catch (e) {}

  // ---------- Som ----------
  let audio = null, mudo = false, ruido = null, chiado = null;
  try { mudo = localStorage.getItem('patrulha-antidengue-mudo') === '1'; } catch (e) {}
  function iniciarAudio() {
    if (audio || mudo) return;
    try {
      audio = new (window.AudioContext || window.webkitAudioContext)();
      ruido = audio.createBuffer(1, audio.sampleRate, audio.sampleRate);
      const d = ruido.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    } catch (e) { audio = null; }
  }
  function tom(freq, dur, tipo = 'sine', vol = 0.12, ate = null) {
    if (!audio || mudo) return;
    const t = audio.currentTime, o = audio.createOscillator(), g = audio.createGain();
    o.type = tipo; o.frequency.setValueAtTime(freq, t); if (ate) o.frequency.exponentialRampToValueAtTime(ate, t + dur);
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
    o.connect(g).connect(audio.destination); o.start(t); o.stop(t + dur + 0.02);
  }
  function estouro(dur, freq, vol = 0.2) {
    if (!audio || mudo) return;
    const t = audio.currentTime, s = audio.createBufferSource(), f = audio.createBiquadFilter(), g = audio.createGain();
    s.buffer = ruido; f.type = 'lowpass'; f.frequency.value = freq; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
    s.connect(f).connect(g).connect(audio.destination); s.start(t); s.stop(t + dur + 0.02);
  }
  function chiar(ligado, grave) {
    if (!audio || mudo) { if (chiado) { try { chiado.s.stop(); } catch (e) {} chiado = null; } return; }
    if (ligado && !chiado) {
      const s = audio.createBufferSource(), f = audio.createBiquadFilter(), g = audio.createGain();
      s.buffer = ruido; s.loop = true; f.type = 'bandpass'; f.frequency.value = grave ? 700 : 2600; f.Q.value = 0.7;
      g.gain.value = 0.05; s.connect(f).connect(g).connect(audio.destination); s.start(); chiado = { s };
    } else if (!ligado && chiado) { try { chiado.s.stop(); } catch (e) {} chiado = null; }
  }
  const SOM = {
    mata: () => tom(880, 0.08, 'triangle', 0.08, 300), pica: () => tom(180, 0.18, 'square', 0.07, 90),
    joga: () => tom(500, 0.25, 'sine', 0.06, 900),
    limpa: () => { estouro(0.35, 1200, 0.22); tom(660, 0.12, 'sine', 0.08); setTimeout(() => tom(990, 0.15, 'sine', 0.08), 90); },
    erra: () => estouro(0.25, 600, 0.15),
    onda: () => [523, 659, 784, 1046].forEach((f, i) => setTimeout(() => tom(f, 0.18, 'triangle', 0.09), i * 110)),
    perde: () => [392, 330, 262].forEach((f, i) => setTimeout(() => tom(f, 0.3, 'triangle', 0.09), i * 180)),
    alerta: () => tom(740, 0.1, 'square', 0.05), sirene: () => { tom(700, 0.25, 'sine', 0.06, 1000); setTimeout(() => tom(1000, 0.25, 'sine', 0.06, 700), 260); }
  };

  // ---------- Tela ----------
  let escala = 1, dpr = 1, mundo = null, kMundo = 1, miniBase = null;
  const MINI = { w: 190, h: 117, x: W - 200, y: H - 127 };
  function ajustar() {
    const r = area.getBoundingClientRect(); if (!r.width || !r.height) return;
    escala = Math.min(r.width / W, r.height / H); dpr = Math.min(window.devicePixelRatio || 1, 2);
    const cw = Math.floor(W * escala), ch = Math.floor(H * escala);
    tela.style.width = cw + 'px'; tela.style.height = ch + 'px';
    tela.width = Math.round(cw * dpr); tela.height = Math.round(ch * dpr);
    const fs = clamp(cw / 52, 10.5, 18) + 'px';
    [camada, document.getElementById('jogoToque'), document.getElementById('jogoBarra')].forEach(el => {
      if (!el) return; el.style.width = cw + 'px'; el.style.height = ch + 'px'; el.style.fontSize = fs;
    });
    const k = Math.min(escala * dpr, 1.25);
    if (!mundo || Math.abs(k - kMundo) > 0.05) {
      kMundo = k; mundo = document.createElement('canvas');
      mundo.width = Math.ceil(MW * k); mundo.height = Math.ceil(MH * k);
      const g = mundo.getContext('2d'); g.setTransform(k, 0, 0, k, 0, 0); desenharMundo(g);
      miniBase = document.createElement('canvas'); miniBase.width = MINI.w * 2; miniBase.height = MINI.h * 2;
      const m = miniBase.getContext('2d'); m.setTransform(MINI.w * 2 / MW, 0, 0, MINI.h * 2 / MH, 0, 0); desenharMini(m);
    }
  }
  new ResizeObserver(ajustar).observe(area);

  function retR(g, x, y, w, h, r) {
    g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
    g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
  }
  function elip(g, x, y, rx, ry, cor) { g.beginPath(); g.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), 0, 0, Math.PI * 2); if (cor) { g.fillStyle = cor; g.fill(); } }
  function coracao(g, x, y, s, cor) {
    g.save(); g.translate(x, y); g.scale(s, s); g.beginPath(); g.moveTo(0, 4);
    g.bezierCurveTo(-7, -2, -5, -9, 0, -5); g.bezierCurveTo(5, -9, 7, -2, 0, 4); g.fillStyle = cor; g.fill(); g.restore();
  }

  // ---------- Mapa fixo ----------
  function desenharMundo(g) {
    g.fillStyle = '#4b5059'; g.fillRect(0, 0, MW, MH);
    // faixas das ruas
    g.fillStyle = '#f2c230';
    [55, 525, 995, 1465].forEach(y => { for (let x = 0; x < MW; x += 60) g.fillRect(x, y - 2, 30, 4); });
    [55, 645, 1235, 1825, 2415].forEach(x => { for (let y = 0; y < MH; y += 60) g.fillRect(x - 2, y, 4, 30); });
    // faixas de pedestre nos cruzamentos
    g.fillStyle = 'rgba(255,255,255,.75)';
    [0, 590, 1180, 1770, 2360].forEach(x => [0, 470, 940, 1410].forEach(y => {
      for (let k = 0; k < 6; k++) { g.fillRect(x + 10 + k * 16, y - 12 + 4, 8, 12); g.fillRect(x + 10 + k * 16, y + RUA - 4, 8, 12); }
    }));
    quarteiroes.forEach(q => {
      g.fillStyle = '#d9d5cc'; g.fillRect(q.x, q.y, QW, QH);
      g.strokeStyle = '#c3beb3'; g.lineWidth = 1;
      for (let x = q.x; x < q.x + QW; x += 30) { g.beginPath(); g.moveTo(x, q.y); g.lineTo(x, q.y + CALC); g.moveTo(x, q.y + QH - CALC); g.lineTo(x, q.y + QH); g.stroke(); }
      const ix = q.x + CALC, iy = q.y + CALC, iw = QW - 2 * CALC, ih = QH - 2 * CALC;
      if (q.tipo === 'casas') {
        g.fillStyle = '#86c776'; g.fillRect(ix, iy, iw, ih);
        g.fillStyle = 'rgba(0,0,0,.04)'; for (let k = 0; k < 140; k++) g.fillRect(ix + srnd() * iw, iy + srnd() * ih, 3, 3);
        g.strokeStyle = '#f5f5f4'; g.lineWidth = 3;
        g.strokeRect(ix + 2, iy + 2, iw - 4, ih - 4);
        g.beginPath(); g.moveTo(ix + iw / 2, iy); g.lineTo(ix + iw / 2, iy + ih); g.moveTo(ix, iy + ih / 2); g.lineTo(ix + iw, iy + ih / 2); g.stroke();
      } else if (q.tipo === 'praca') {
        g.fillStyle = '#9bd38a'; g.fillRect(ix, iy, iw, ih);
        g.strokeStyle = '#e7dcc4'; g.lineWidth = 14; g.beginPath(); g.moveTo(ix, iy + ih / 2); g.lineTo(ix + iw, iy + ih / 2); g.moveTo(ix + iw / 2, iy); g.lineTo(ix + iw / 2, iy + ih); g.stroke();
        elip(g, ix + iw / 2, iy + ih / 2, 34, 34, '#e7dcc4'); elip(g, ix + iw / 2, iy + ih / 2, 22, 22, '#7cc8f0');
        g.fillStyle = '#e8b86b'; g.fillRect(ix + iw * 0.22, iy + ih * 0.22, 90, 60); // areia do parquinho
        g.fillStyle = '#8b6b4a'; [[0.12, 0.55], [0.85, 0.45], [0.55, 0.12]].forEach(([a, b]) => g.fillRect(ix + iw * a, iy + ih * b, 36, 10));
      } else {
        g.fillStyle = '#b79a6d'; g.fillRect(ix, iy, iw, ih);
        g.fillStyle = 'rgba(70,110,40,.5)'; for (let k = 0; k < 60; k++) elip(g, ix + srnd() * iw, iy + srnd() * ih, 6 + srnd() * 8, 4 + srnd() * 5), g.fill();
        g.strokeStyle = '#8a8f99'; g.lineWidth = 2; g.setLineDash([6, 5]); g.strokeRect(ix + 4, iy + 4, iw - 8, ih - 8); g.setLineDash([]);
        entulho.forEach(e => { elip(g, e.x, e.y, e.r, e.r * 0.8, '#9ca3af'); elip(g, e.x - e.r * 0.2, e.y - e.r * 0.2, e.r * 0.5, e.r * 0.4, '#b8bcc4'); g.fillStyle = '#7a4a2a'; g.fillRect(e.x - e.r * 0.6, e.y + 2, e.r * 1.1, 3); });
      }
    });
    // casas (telhados vistos de cima)
    casas.forEach(c => {
      g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(c.x + 7, c.y + 7, c.w, c.h);
      g.fillStyle = c.cor; g.fillRect(c.x, c.y, c.w, c.h);
      g.fillStyle = 'rgba(255,255,255,.14)';
      if (c.vert) { g.fillRect(c.x, c.y, c.w / 2, c.h); } else { g.fillRect(c.x, c.y, c.w, c.h / 2); }
      g.strokeStyle = 'rgba(0,0,0,.16)'; g.lineWidth = 1;
      if (c.vert) for (let y = c.y + 8; y < c.y + c.h; y += 8) { g.beginPath(); g.moveTo(c.x, y); g.lineTo(c.x + c.w, y); g.stroke(); }
      else for (let x = c.x + 8; x < c.x + c.w; x += 8) { g.beginPath(); g.moveTo(x, c.y); g.lineTo(x, c.y + c.h); g.stroke(); }
      g.strokeStyle = 'rgba(0,0,0,.3)'; g.lineWidth = 3; g.beginPath();
      if (c.vert) { g.moveTo(c.x + c.w / 2, c.y); g.lineTo(c.x + c.w / 2, c.y + c.h); } else { g.moveTo(c.x, c.y + c.h / 2); g.lineTo(c.x + c.w, c.y + c.h / 2); }
      g.stroke();
    });
    arvores.forEach(a => { elip(g, a.x + 6, a.y + 6, a.r, a.r, 'rgba(0,0,0,.18)'); elip(g, a.x, a.y, a.r, a.r, '#2f8f46'); elip(g, a.x - a.r * 0.3, a.y - a.r * 0.3, a.r * 0.55, a.r * 0.55, '#45a85b'); });
    carros.forEach(c => { g.save(); g.translate(c.x, c.y); g.rotate(c.ang); g.fillStyle = 'rgba(0,0,0,.2)'; retR(g, -19, -9, 42, 22, 5); g.fill();
      g.fillStyle = c.cor; retR(g, -22, -11, 44, 22, 5); g.fill(); g.fillStyle = 'rgba(20,30,50,.75)'; g.fillRect(4, -8, 9, 16); g.fillRect(-14, -8, 6, 16); g.restore(); });
  }
  function desenharMini(g) {
    g.fillStyle = '#4b5059'; g.fillRect(0, 0, MW, MH);
    quarteiroes.forEach(q => { g.fillStyle = q.tipo === 'casas' ? '#86c776' : q.tipo === 'praca' ? '#9bd38a' : '#b79a6d'; g.fillRect(q.x, q.y, QW, QH); });
    g.fillStyle = 'rgba(160,60,50,.7)'; casas.forEach(c => g.fillRect(c.x, c.y, c.w, c.h));
  }

  // ---------- Colisão ----------
  function bateCasa(x, y, r) {
    for (const c of casas) {
      const px = clamp(x, c.x, c.x + c.w), py = clamp(y, c.y, c.y + c.h);
      if ((x - px) ** 2 + (y - py) ** 2 < r * r) return true;
    }
    for (const a of arvores) if (dist(x, y, a.x, a.y) < a.r * 0.6 + r) return true;
    return false;
  }
  function naRua(x, y) { // o caminhão só anda em rua e calçada
    if (x < 18 || y < 18 || x > MW - 18 || y > MH - 18) return false;
    return !quarteiroes.some(q => x > q.x + 14 && x < q.x + QW - 14 && y > q.y + 14 && y < q.y + QH - 14);
  }

  // ---------- Focos ----------
  function novosSlots() { return slotsBase.map((s, i) => ({ ...s, id: i, estado: 'seco', t: 0, cria: 0, brilho: 0 })); }
  const ativo = s => s.estado === 'agua' || s.estado === 'larvas' || s.estado === 'criadouro';
  function encher(s) {
    s.estado = 'agua'; s.t = 0; s.cria = 1;
    for (let i = 0; i < 6; i++) parts.push({ x: s.x + rnd(-12, 12), y: s.y + rnd(-12, 12), vx: rnd(-30, 30), vy: rnd(-30, 30), vida: 0.6, t: 0, r: 2.5, cor: '#7cc8f0' });
    if (!tutorial.agua) { tutorial.agua = 1; flutuar('Água parada! Vá até lá e jogue a bomba', s.x, s.y - 40, '#1d4ed8', 3.2); }
  }
  function limpar(s) {
    const ganho = ganhar(s.estado === 'agua' ? 60 : s.estado === 'larvas' ? 45 : 35);
    focosTotal++; s.estado = 'limpo'; s.t = 0; s.brilho = 1.2; s.limpoEm = relogio;
    flutuar(NOME_FEITO[s.tipo] + ' +' + ganho, s.x, s.y - 34, '#15803d', 1.6);
    for (let i = 0; i < 16; i++) { const a = rnd(0, 6.28), v = rnd(40, 140); parts.push({ x: s.x, y: s.y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, vida: 0.8, t: 0, r: rnd(2, 4), cor: i % 2 ? '#ffffff' : '#86efac' }); }
    SOM.limpa();
  }

  // ---------- Mosquitos ----------
  function novoMosquito(x, y) {
    if (mosquitos.filter(m => m.estado !== 'morto').length >= 40) return;
    mosquitos.push({ x, y, cx: x, cy: y, vx: rnd(-40, 40), vy: rnd(-40, 40), estado: 'voa', t: 0, fase: rnd(0, 6.28),
      vel: conf().vel * rnd(0.85, 1.15), vive: rnd(30, 40), caca: rnd(0, 2), ax: x, ay: y, troca: 0, a: 1, gira: 0 });
  }
  function matar(m) {
    m.estado = 'morto'; m.t = 0; mortosTotal++;
    flutuar('+' + ganhar(10), m.x, m.y - 12, '#0f172a', 0.8, 13); SOM.mata();
  }
  function flutuar(txt, x, y, cor, vida = 1.2, tam = 15, tela) {
    if (textos.some(t => t.txt === txt && t.t < t.vida * 0.7)) return;
    textos.push({ txt, x, y, cor, vida, t: 0, tam, tela: !!tela });
  }

  // ---------- Fluxo ----------
  function novoJogo() {
    rodada = arcade ? novaRodada() : null;
    onda = 1; pontos = 0; mortosTotal = 0; focosTotal = 0; tutorial = {}; tempoJogo = 0; visita = 1.5;
    slots = novosSlots(); mosquitos = []; fumaca = []; bombas = []; parts = []; textos = [];
    Object.assign(jog, { x: 645, y: 525, ang: 0, vida: 5, invul: 0, tanque: 100, bloqueado: false, bombas: 3, recarga: 0, dirigindo: false });
    Object.assign(cam, { x: 900, y: 525, ang: 0, tanque: 100 });
    surto = false; iniciarOnda();
  }
  function iniciarOnda() {
    const c = conf();
    tempoOnda = c.tempo; picadasOnda = 0; chovendo = 3.5; avisoFumaca = 0;
    fila = []; for (let i = 0; i < c.enchentes; i++) fila.push(i < 3 ? 2.6 + i * 1.4 : 5.4 + (i - 2) * c.intervalo);
    proxEnchente = 0;
    if (onda > 1) {
      let volta = 0;
      slots.forEach(s => { if (s.estado === 'limpo' && VOLTA[s.tipo] && Math.random() < 0.4) { s.estado = 'seco'; volta++; } });
      if (volta) flutuar('Lixo novo nos quintais: cuidar do bairro é trabalho de todos', W / 2, 150, '#b45309', 3, 15, true);
    }
    for (let i = 0; i < c.entram; i++) novoMosquito(rnd(100, MW - 100), rnd(100, MH - 100));
    jog.bombas = 3; jog.tanque = 100; jog.bloqueado = false; cam.tanque = 100;
    estado = 'jogando';
    flutuar(arcade ? 'Arcade · semana ' + onda + (onda > 1 ? ' · pontos x' + mult().toFixed(1).replace('.', ',') : '') : 'Semana ' + onda + ' de ' + ONDAS, W / 2, 200, '#0f172a', 2.2, 26, true);
    mostrar(null);
  }
  function fimOnda(limpa) {
    let bonus = 0; if (limpa) bonus += 100 + Math.round(tempoOnda * 3); if (picadasOnda === 0) bonus += 100;
    bonus = bonus ? ganhar(bonus) : 0; if (limpa || picadasOnda === 0) SOM.onda();
    jog.vida = Math.min(5, jog.vida + 1); chiar(false); jog.borrifa = false; soltarTudo();
    if (!arcade && onda >= ONDAS) { fimJogo(true); return; }
    estado = 'entreOndas';
    const d = DICAS[((onda - 1) % 4) + 1], restam = slots.filter(ativo).length;
    mostrar(`<div class="jc-cartao">
        <p class="jc-selo">${limpa ? 'Semana limpa!' : 'Fim da semana ' + onda}</p>
        <h3>${limpa ? 'Bairro sem focos' : 'A semana acabou'}</h3>
        <p class="jc-pontos">${pontos.toLocaleString('pt-BR')} pontos${bonus ? ' · bônus +' + bonus : ''}</p>
        ${!limpa && restam ? `<p class="jc-alerta">${restam} ${restam === 1 ? 'foco continua' : 'focos continuam'} na semana que vem.</p>` : ''}
        <div class="jc-dica">${iconeDica(d.icone)}<div><strong>Na vida real: ${d.titulo}</strong><p>${d.texto}</p><small>Fonte: ${d.fonte}</small></div></div>
        ${arcade ? '<p class="jc-resumo" id="jcSalvo" aria-live="polite"></p>' + (window.SerufoConta && window.SerufoConta.htmlJogo && !(window.SerufoDados && window.SerufoDados.usuario() && window.SerufoDados.usuario().apelido) ? window.SerufoConta.htmlJogo() : '') : ''}
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="proxima">Começar a semana ${onda + 1}</button>${arcade ? '<button type="button" class="jc-botao sec" data-acao="encerrar">Encerrar o arcade</button>' : ''}</div></div>`);
    if (arcade) salvarSemana();
  }
  function fimJogo(venceu, motivo) {
    estado = 'fim'; chiar(false); jog.borrifa = false; soltarTudo(); if (!venceu) SOM.perde();
    if (arcade) { fimArcade(motivo); return; }
    const novo = pontos > recorde;
    if (novo) { recorde = pontos; try { localStorage.setItem('patrulha-antidengue-2-recorde', String(recorde)); } catch (e) {} }
    placarFinal = { venceu, motivo, novo };
    mostrar(`<div class="jc-cartao">${window.CartaoDengue ? window.CartaoDengue.botao() : ''}
        <p class="jc-selo">${venceu ? 'Missão cumprida' : 'Fim de jogo'}</p>
        <h3>${venceu ? 'O Jardim Esperança venceu a dengue!' : motivo}</h3>
        <p class="jc-pontos">${pontos.toLocaleString('pt-BR')} pontos${novo ? ' · novo recorde!' : ' · recorde ' + recorde.toLocaleString('pt-BR')}</p>
        <p class="jc-resumo">${focosTotal} focos eliminados · ${mortosTotal} mosquitos derrubados · semana ${onda} de ${ONDAS}</p>
        <div class="jc-dica">${iconeDica('fumaca')}<div><strong>Na vida real: o caminhão do fumacê é para surtos</strong>
          <p>O fumacê só atinge os mosquitos adultos que estão voando na hora da aplicação e fica no ar cerca de 30 minutos. Por isso o Ministério da Saúde recomenda usá-lo em surtos e epidemias, depois de eliminar os criadouros. O que resolve é a ronda de 10 minutos por semana em cada casa.</p>
          <small>A bomba de larvicida é coisa de jogo. Na vida real, quem aplica larvicida são os agentes de saúde; em casa, o certo é eliminar o recipiente. Fonte: Agência Gov e Fiocruz.</small></div></div>
        <button type="button" class="jc-botao" data-acao="jogar">Jogar de novo</button></div>`);
  }

  // ---------- Arcade: fim de jogo e mural ----------
  let resultadoArcade = null, posicaoMural = null;
  const htmlConta = () => (window.SerufoConta && window.SerufoConta.htmlJogo ? window.SerufoConta.htmlJogo() : '');
  const podeCompartilhar = () => !!(window.SerufoMural && window.SerufoMural.compartilhar);
  function compartilharMural(r, posicao) {
    if (!podeCompartilhar() || !r || !posicao) return;
    window.SerufoMural.compartilhar({ jogo: MURAL_JOGO, nome: 'Patrulha Antidengue 2', posicao, semana: r.semana, pontos: r.pontos, url: URL_MURAL });
  }
  function fimArcade(motivo) {
    const novo = pontos > recordeArcade;
    if (novo) { recordeArcade = pontos; try { localStorage.setItem('patrulha-antidengue-2-recorde-arcade', String(recordeArcade)); } catch (e) {} }
    placarFinal = { venceu: false, motivo, novo }; posicaoMural = null;
    resultadoArcade = { jogo: MURAL_JOGO, semana: onda, pontos, duracao: Math.round(tempoJogo), focos: focosTotal, mosquitos: mortosTotal, versao: 'v2-arcade-1', rodada };
    const temMural = !!window.SerufoDados;
    mostrar(`<div class="jc-cartao">${window.CartaoDengue ? window.CartaoDengue.botao() : ''}
        <p class="jc-selo">Fim do arcade</p>
        <h3>Você chegou à semana ${onda}!</h3>
        <p class="jc-resumo">${motivo}</p>
        <p class="jc-pontos">${pontos.toLocaleString('pt-BR')} pontos${novo ? ' · novo recorde!' : ' · recorde ' + recordeArcade.toLocaleString('pt-BR')}</p>
        <p class="jc-resumo">${focosTotal} focos eliminados · ${mortosTotal} mosquitos derrubados</p>
        ${temMural ? htmlConta() + '<p class="jc-resumo" id="jcMural" aria-live="polite"></p>' : ''}
        <div class="jc-botoes">${temMural ? '<button type="button" class="jc-botao" data-acao="mural">Gravar no mural</button>' : ''}
        <button type="button" class="jc-botao ${temMural ? 'sec' : ''}" data-acao="jogar">Jogar de novo</button></div></div>`);
    if (temMural) { const u = window.SerufoDados.usuario(); if (u && u.apelido) gravarNoMural(); }
  }
  function textoMural(t) { const el = document.getElementById('jcMural'); if (el) el.textContent = t; }
  async function gravarNoMural(r) {
    r = r || resultadoArcade; if (!r || !window.SerufoDados) return;
    const D = window.SerufoDados, C = window.SerufoConta;
    const enviar = async () => {
      textoMural('Gravando no mural...');
      try {
        const res = await D.registrarPartida(r);
        try { localStorage.removeItem(PENDENTE); } catch (e) {}
        const msg = res && res.no_mural ? 'Gravado! Você está em ' + res.posicao + 'º lugar no mural.' : 'Partida gravada, mas ela não entrou no mural porque o placar não bateu com as regras do jogo.';
        textoMural(msg);
        const b = camada.querySelector('[data-acao="mural"]'); if (b) { b.disabled = true; b.textContent = 'No mural'; }
        if (res && res.no_mural && podeCompartilhar() && r === resultadoArcade && !camada.querySelector('[data-acao="compartilhar-mural"]')) {
          posicaoMural = res.posicao;
          const caixa = camada.querySelector('.jc-botoes');
          if (caixa) caixa.insertAdjacentHTML('afterbegin', '<button type="button" class="jc-botao jc-botao-arcade" data-acao="compartilhar-mural"><i class="fas fa-share-nodes" aria-hidden="true"></i> Compartilhar minha posição</button>');
        }
        if (window.SerufoMural) window.SerufoMural.atualizar();
        if (window.gtag) gtag('event', 'mural_arcade', { semana: r.semana, jogo: MURAL_JOGO });
        return msg;
      } catch (e) { textoMural(e.message); return e.message; }
    };
    try { localStorage.setItem(PENDENTE, JSON.stringify({ ...r, em: Date.now() })); } catch (e) {} // se o login sair da página
    if (C) C.exigir(enviar, 'Entre para gravar sua semana ' + r.semana + ' no mural.'); else enviar();
  }
  // Volta do login com uma partida guardada: grava e avisa embaixo do jogo
  if (window.SerufoDados) window.SerufoDados.pronto.then(() => {
    let r = null; try { r = JSON.parse(localStorage.getItem(PENDENTE)); } catch (e) {}
    if (!r || Date.now() - r.em > 7 * 864e5) { try { localStorage.removeItem(PENDENTE); } catch (e) {} return; }
    const u = window.SerufoDados.usuario(); if (!u || !u.apelido || resultadoArcade) return; // partida desta visita: quem grava é o próprio fim de jogo
    delete r.em;
    window.SerufoDados.registrarPartida(r).then(res => {
      try { localStorage.removeItem(PENDENTE); } catch (e) {}
      const el = document.getElementById('muralAviso');
      if (el) {
        el.hidden = false;
        el.textContent = res && res.no_mural ? 'Sua semana ' + r.semana + ' foi gravada: ' + res.posicao + 'º lugar no mural. ' : 'Sua partida foi gravada, mas não entrou no mural.';
        if (res && res.no_mural && podeCompartilhar()) {
          const b = document.createElement('button');
          b.type = 'button'; b.className = 'sd-btn pri'; b.dataset.acao = 'compartilhar-mural';
          b.innerHTML = '<i class="fas fa-share-nodes" aria-hidden="true"></i> Compartilhar minha posição';
          b.addEventListener('click', () => compartilharMural(r, res.posicao));
          el.appendChild(b);
        }
      }
      if (window.SerufoMural) window.SerufoMural.atualizar();
    }).catch(() => {});
  });

  // ---------- Telas ----------
  let passoHistoria = 0, placarFinal = null;
  function dadosPlacar() {
    const p = placarFinal || {}, n = pontos.toLocaleString('pt-BR'), link = 'https://serufo.github.io/praticas/patrulha-antidengue-2.html';
    return { tipo: 'placar', venceu: !!p.venceu, recorde: !!p.novo, jogo: 'PATRULHA ANTIDENGUE 2', url: 'serufo.github.io/praticas/patrulha-antidengue-2.html', link,
      selo: p.venceu ? 'MISSÃO CUMPRIDA' : arcade ? 'MODO ARCADE' : 'MEU PLACAR', titulo: p.venceu ? 'Bairro livre da dengue!' : 'Cheguei à semana ' + onda + (arcade ? ' no arcade!' : '!'),
      subtitulo: p.venceu ? 'Venci as ' + ONDAS + ' semanas contra o mosquito da dengue' + (p.novo ? ' e bati meu recorde.' : '.') : 'Fiz ' + n + ' pontos' + (p.novo ? ', meu novo recorde.' : '.') + ' Você chega mais longe?',
      numeros: [[n, 'pontos'], [focosTotal, 'focos'], [mortosTotal, 'mosquitos']], semana: onda, nivel: arcade ? 'Arcade · semana ' + onda : 'Semana ' + onda + ' de ' + ONDAS,
      fato: 'O fumacê só pega o mosquito que voa na hora. O que resolve é a ronda de 10 minutos por semana em casa.',
      texto: (p.venceu ? 'Livrei o bairro da dengue' : 'Fiz ' + n + ' pontos') + ' no Patrulha Antidengue 2, o jogo contra o mosquito da dengue. Consegue me superar? Jogue grátis: ' + link,
      arquivo: 'patrulha-antidengue-2-placar.png' };
  }
  function mostrar(html) {
    if (!html) { camada.innerHTML = ''; camada.classList.remove('ativa'); return; }
    camada.innerHTML = html; camada.classList.add('ativa');
    const b = camada.querySelector('button'); if (b) b.focus({ preventScroll: true });
  }
  function telaInicio() {
    estado = 'inicio';
    mostrar(`<div class="jc-cartao jc-inicio">
        <p class="jc-selo">Versão 2 · vista de cima</p>
        <h3>Patrulha Antidengue 2</h3>
        <p>O bairro inteiro, visto de cima. Ache os focos pelo mapa e use o caminhão do fumacê nos surtos.</p>
        <p class="jc-teclas">Teclado: setas ou WASD andar · Espaço fumacê · K bomba · E caminhão · P pausa</p>
        ${recorde ? `<p class="jc-resumo">Seu recorde: ${recorde.toLocaleString('pt-BR')} pontos</p>` : ''}
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="historia">Começar</button>
        <button type="button" class="jc-botao sec" data-acao="pular">Pular a história</button></div>
        <div class="jc-arcade"><p><strong>Modo arcade:</strong> semanas sem fim, cada uma um pouco mais difícil. Quem for mais longe entra no mural.${recordeArcade ? ' Seu recorde: ' + recordeArcade.toLocaleString('pt-BR') + ' pontos.' : ''}</p>
        ${htmlConta()}
        <button type="button" class="jc-botao jc-botao-arcade" data-acao="arcade"><i class="fas fa-infinity" aria-hidden="true"></i> Jogar o arcade</button></div></div>`);
  }
  function telaHistoria() {
    estado = 'historia';
    const h = HISTORIA[passoHistoria], ult = passoHistoria === HISTORIA.length - 1;
    mostrar(`<div class="jc-cartao"><p class="jc-selo">${passoHistoria + 1} de ${HISTORIA.length}</p><h3>${h.titulo}</h3><p>${h.texto}</p>
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="${ult ? 'jogar' : 'avancar'}">${ult ? 'Jogar' : 'Continuar'}</button>
        ${ult ? '' : '<button type="button" class="jc-botao sec" data-acao="pular">Pular</button>'}</div></div>`);
  }
  function pausar(sim) {
    if (sim && estado === 'jogando') {
      estado = 'pausa'; chiar(false); jog.borrifa = false; soltarTudo();
      mostrar(`<div class="jc-cartao"><p class="jc-selo">Pausa</p><h3>Jogo pausado</h3>
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="continuar">Continuar</button>
        <button type="button" class="jc-botao sec" data-acao="reiniciar">Recomeçar</button></div></div>`);
    } else if (!sim && estado === 'pausa') { estado = 'jogando'; mostrar(null); }
    atualizarBotaoPausa();
  }
  camada.addEventListener('click', e => {
    const b = e.target.closest('button[data-acao]'); if (!b) return;
    iniciarAudio(); const a = b.dataset.acao;
    if (a === 'historia') { arcade = false; passoHistoria = 0; telaHistoria(); }
    else if (a === 'arcade') { arcade = true; novoJogo(); }
    else if (a === 'mural') { gravarNoMural(); return; }
    else if (a === 'compartilhar-mural') { compartilharMural(resultadoArcade, posicaoMural); return; }
    else if (a === 'avancar') { passoHistoria++; telaHistoria(); }
    else if (a === 'pular') { arcade = false; novoJogo(); }
    else if (a === 'jogar' || a === 'reiniciar') novoJogo();
    else if (a === 'proxima') { onda++; iniciarOnda(); }
    else if (a === 'continuar') pausar(false);
    else if (a === 'encerrar') { if (arcade && estado !== 'fim') fimJogo(false, 'Você encerrou o arcade na semana ' + onda + '.'); }
    else if (a === 'card' && window.CartaoDengue) { window.CartaoDengue.abrir(area, dadosPlacar()); return; }
    atualizarBotaoPausa();
  });
  function iconeDica(tipo) {
    const svg = {
      pneu: '<ellipse cx="32" cy="38" rx="24" ry="10" fill="#222"/><ellipse cx="32" cy="32" rx="24" ry="10" fill="#333"/><ellipse cx="32" cy="32" rx="12" ry="4.5" fill="#7cc8f0"/>',
      vaso: '<ellipse cx="32" cy="50" rx="22" ry="5" fill="#d6b48a"/><path d="M18 22h28l-4 26H22z" fill="#c8693a"/><path d="M32 22c-6-12-14-8-16-14 8 0 14 4 16 12 2-8 8-12 16-12-2 6-10 2-16 14z" fill="#3f9b4b"/>',
      caixa: '<rect x="12" y="20" width="40" height="34" rx="4" fill="#2f7fd1"/><ellipse cx="32" cy="20" rx="20" ry="6" fill="#1f5fa8"/><ellipse cx="32" cy="17" rx="22" ry="6" fill="#174a85"/>',
      lata: '<rect x="18" y="22" width="28" height="32" rx="3" fill="#15803d"/><rect x="14" y="16" width="36" height="8" rx="2" fill="#166534"/>',
      fumaca: '<rect x="6" y="30" width="34" height="18" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="2"/><rect x="40" y="34" width="14" height="14" rx="3" fill="#15803d"/><circle cx="14" cy="50" r="5" fill="#334155"/><circle cx="46" cy="50" r="5" fill="#334155"/><circle cx="8" cy="22" r="7" fill="#cbd5e1"/><circle cx="18" cy="16" r="8" fill="#e2e8f0"/>'
    }[tipo] || '';
    return `<svg class="jc-icone" viewBox="0 0 64 64" aria-hidden="true">${svg}</svg>`;
  }

  // ---------- Atualização ----------
  function entrada() {
    let mx = (teclas.dir ? 1 : 0) - (teclas.esq ? 1 : 0), my = (teclas.baixo ? 1 : 0) - (teclas.cima ? 1 : 0);
    if (joy.ativo && Math.hypot(joy.dx, joy.dy) > 0.15) { mx = joy.dx; my = joy.dy; }
    const n = Math.hypot(mx, my); if (n > 1) { mx /= n; my /= n; }
    return [mx, my];
  }
  function atualizar(dt) {
    relogio += dt;
    for (const p of parts) { p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.vx *= 0.96; p.vy *= 0.96; }
    parts = parts.filter(p => p.t < p.vida);
    for (const t of textos) t.t += dt; textos = textos.filter(t => t.t < t.vida);
    if (abalo > 0) abalo = Math.max(0, abalo - dt * 3);
    if (chovendo > 0) { chovendo -= dt; for (let i = 0; i < 10; i++) chuva.push({ x: rnd(-40, W), y: rnd(-40, 0), v: rnd(620, 820) }); }
    for (const g of chuva) { g.y += g.v * dt; g.x += g.v * 0.18 * dt; } chuva = chuva.filter(g => g.y < H + 10);
    if (estado !== 'jogando') {
      if ((estado === 'inicio' || estado === 'historia') && !reduzMov) {
        for (const m of mosquitos) { m.fase += dt * 9; m.x += Math.sin(m.fase * 0.2) * 60 * dt; m.y += Math.cos(m.fase * 0.27) * 45 * dt; }
        CAM.x = 360 + Math.sin(relogio * 0.08) * 300; CAM.y = 300 + Math.sin(relogio * 0.05) * 200;
      }
      return;
    }
    const c = conf();
    tempoOnda -= dt; tempoJogo += dt;
    while (proxEnchente < fila.length && c.tempo - tempoOnda >= fila[proxEnchente]) {
      let livres = slots.filter(s => s.estado === 'seco' && s.onda <= onda);
      // Arcade: sem quintal seco sobrando, a chuva volta a encher o que foi limpo há algum tempo (nada de esperar a semana acabar)
      if (!livres.length && arcade) {
        livres = slots.filter(s => s.estado === 'limpo' && relogio - (s.limpoEm || 0) > 8);
        if (livres.length) flutuar('A chuva voltou a encher os quintais!', W / 2, 150, '#1d4ed8', 2.4, 15, true);
      }
      if (livres.length) encher(livres[Math.floor(Math.random() * livres.length)]);
      if (proxEnchente > 2 && proxEnchente % 4 === 0) chovendo = 2;
      proxEnchente++;
    }
    // Arcade: com o bairro limpo entre uma chuva e outra, chegam mosquitos de bairros vizinhos
    const voando = mosquitos.filter(m => m.estado !== 'morto').length;
    if (arcade && onda > 3 && proxEnchente < fila.length && !slots.some(ativo) && voando < 1 + Math.floor(onda / 8)) {
      visita -= dt;
      if (visita <= 0) {
        // entra pela borda do mapa mais perto do agente, a uns 400 px dele
        const a = rnd(0, 6.28);
        novoMosquito(clamp(jog.x + Math.cos(a) * 420, 20, MW - 20), clamp(jog.y + Math.sin(a) * 420, 20, MH - 20));
        visita = Math.max(3, 6 - 0.1 * (onda - 1));
        if (!tutorial.vizinho) { tutorial.vizinho = 1; flutuar('Mosquitos chegando dos bairros vizinhos!', W / 2, 170, '#b45309', 2.6, 15, true); }
      }
    } else visita = Math.min(visita, 2);
    const [mx, my] = entrada();
    jog.invul = Math.max(0, jog.invul - dt); jog.lanca = Math.max(0, jog.lanca - dt);

    if (jog.dirigindo) {
      // caminhão vira para a direção pedida e anda pela rua
      if (mx || my) {
        const alvo = Math.atan2(my, mx); let d = alvo - cam.ang; d = Math.atan2(Math.sin(d), Math.cos(d));
        cam.ang += clamp(d, -4 * dt, 4 * dt);
        cam.vel = Math.min(320, cam.vel + 500 * dt);
      } else cam.vel = Math.max(0, cam.vel - 600 * dt);
      const nx = cam.x + Math.cos(cam.ang) * cam.vel * dt, ny = cam.y + Math.sin(cam.ang) * cam.vel * dt;
      if (naRua(nx, ny)) { cam.x = nx; cam.y = ny; }
      else if (naRua(nx, cam.y)) cam.x = nx; else if (naRua(cam.x, ny)) cam.y = ny; else cam.vel *= 0.3;
      jog.x = cam.x; jog.y = cam.y; jog.ang = cam.ang;
      const solta = surto && cam.tanque > 0 && cam.vel > 40;
      if (solta) {
        cam.tanque = Math.max(0, cam.tanque - 7 * dt); cam.emitir -= dt;
        while (cam.emitir <= 0) {
          cam.emitir += 0.03; const tx = cam.x - Math.cos(cam.ang) * 34, ty = cam.y - Math.sin(cam.ang) * 34, la = cam.ang + Math.PI + rnd(-0.9, 0.9);
          fumaca.push({ x: tx, y: ty, vx: Math.cos(la) * rnd(30, 110), vy: Math.sin(la) * rnd(30, 110), t: 0, vida: rnd(2, 2.8), r: 16, cresce: 34 });
        }
        if (cam.tanque <= 0) flutuar('Tanque do caminhão vazio', W / 2, 120, '#b91c1c', 1.6, 15, true);
      }
      chiar(solta, true);
    } else {
      jog.vx = mx * 220; jog.vy = my * 220;
      if (mx || my) { jog.ang = Math.atan2(my, mx); jog.passo += dt * 12; }
      const nx = clamp(jog.x + jog.vx * dt, 16, MW - 16), ny = clamp(jog.y + jog.vy * dt, 16, MH - 16);
      if (!bateCasa(nx, jog.y, 13)) jog.x = nx;
      if (!bateCasa(jog.x, ny, 13)) jog.y = ny;
      cam.tanque = Math.min(100, cam.tanque + 3 * dt);
      // fumacê costal
      jog.borrifa = teclas.fumaca && !jog.bloqueado && jog.tanque > 0;
      if (jog.borrifa) {
        jog.tanque = Math.max(0, jog.tanque - 30 * dt); jog.semUso = 0;
        if (jog.tanque <= 0) { jog.bloqueado = true; flutuar('Tanque vazio! Espere recarregar', jog.x, jog.y - 40, '#b91c1c', 1.4); }
        jog.emitir -= dt;
        while (jog.emitir <= 0) {
          jog.emitir += 0.028; const a = jog.ang + rnd(-0.35, 0.35), v = rnd(140, 340);
          fumaca.push({ x: jog.x + Math.cos(jog.ang) * 22, y: jog.y + Math.sin(jog.ang) * 22, vx: Math.cos(a) * v + jog.vx * 0.4, vy: Math.sin(a) * v + jog.vy * 0.4, t: 0, vida: rnd(1.1, 1.4), r: 11, cresce: 46 });
        }
      } else {
        jog.semUso += dt; if (jog.semUso > 0.35) jog.tanque = Math.min(100, jog.tanque + 22 * dt);
        if (jog.bloqueado && jog.tanque >= 30) jog.bloqueado = false;
      }
      chiar(jog.borrifa, false);
    }
    // caminhão perto?
    const perto = !jog.dirigindo && dist(jog.x, jog.y, cam.x, cam.y) < 80;
    palco.classList.toggle('pode-dirigir', perto || jog.dirigindo);
    if (perto && !tutorial.cam) { tutorial.cam = 1; flutuar(surto ? 'Aperte E (ou Caminhão) para dirigir' : 'O caminhão do fumacê só sai em surto', cam.x, cam.y - 40, '#0f172a', 2.4); }

    for (const f of fumaca) { f.t += dt; const k = Math.exp(-2.2 * dt); f.vx *= k; f.vy *= k; f.x += f.vx * dt; f.y += f.vy * dt; f.rr = f.r + f.t * f.cresce; }
    fumaca = fumaca.filter(f => f.t < f.vida);
    avisoFumaca -= dt;
    if (avisoFumaca <= 0) for (const f of fumaca) {
      if (f.t > 0.9) continue;
      const s = slots.find(s => ativo(s) && dist(f.x, f.y, s.x, s.y) < f.rr);
      if (s) { flutuar('A fumaça não mata larvas: use a bomba!', s.x, s.y - 50, '#b45309', 2.2); avisoFumaca = 7; break; }
    }
    if (jog.bombas < 3) { jog.recarga += dt; if (jog.recarga >= 4.5) { jog.recarga = 0; jog.bombas++; } }
    for (const b of bombas) {
      b.t += dt; const k = Math.min(1, b.t / b.dur);
      b.x = b.x0 + (b.x1 - b.x0) * k; b.y = b.y0 + (b.y1 - b.y0) * k; b.alt = b.altMax * 4 * k * (1 - k); b.giro += dt * 12;
      if (k >= 1) { b.fim = true; explodir(b); }
    }
    bombas = bombas.filter(b => !b.fim);

    let criadouros = 0, larvas = 0;
    for (const s of slots) {
      if (s.brilho > 0) s.brilho -= dt;
      if (!ativo(s)) continue;
      s.t += dt;
      if (s.estado === 'agua' && s.t >= c.estagio) { s.estado = 'larvas'; s.t = 0; if (!tutorial.larvas) { tutorial.larvas = 1; flutuar('Os ovos viraram larvas!', s.x, s.y - 40, '#b45309', 2.4); } }
      else if (s.estado === 'larvas' && s.t >= c.estagio) { s.estado = 'criadouro'; s.t = 0; s.cria = 0.6; SOM.alerta(); flutuar('Mosquitos!', s.x, s.y - 40, '#b91c1c', 2); }
      if (s.estado === 'criadouro') { criadouros++; s.cria -= dt; if (s.cria <= 0) { s.cria = c.cria * rnd(0.85, 1.2); novoMosquito(s.x + rnd(-8, 8), s.y + rnd(-8, 8)); } }
      else if (s.estado === 'larvas') larvas++;
    }

    let vivos = 0;
    for (const m of mosquitos) {
      m.t += dt; m.fase += dt * 9;
      if (m.estado === 'morto') { m.gira += dt * 6; if (m.t > 0.8) m.a = Math.max(0, m.a - dt * 2); continue; }
      if (m.t > m.vive && m.estado === 'voa') { m.estado = 'morto'; m.t = 0; continue; } // morre de velho
      vivos++;
      let ax, ay;
      if (m.estado === 'foge') { ax = m.x + (m.x - jog.x) * 3; ay = m.y + (m.y - jog.y) * 3; if (m.t > 1.6) { m.estado = 'voa'; m.vive -= m.t; m.t = 0; } }
      else {
        m.caca -= dt; if (m.caca < -rnd(2.5, 4.5)) m.caca = rnd(3, 6) + onda * 0.5;
        if (m.caca > 0 && dist(m.x, m.y, jog.x, jog.y) < 380) { ax = jog.x + Math.sin(m.fase * 0.23) * 30; ay = jog.y + Math.cos(m.fase * 0.31) * 30; }
        else { m.troca -= dt; if (m.troca <= 0) { m.troca = rnd(1, 3); m.ax = m.cx + rnd(-180, 180); m.ay = m.cy + rnd(-180, 180); } ax = m.ax; ay = m.ay; }
      }
      const dx = ax - m.x, dy = ay - m.y, dd = Math.hypot(dx, dy) || 1;
      m.vx += (dx / dd * m.vel * 2.4 + rnd(-90, 90)) * dt; m.vy += (dy / dd * m.vel * 2.4 + rnd(-90, 90)) * dt;
      const sp = Math.hypot(m.vx, m.vy), lim = m.estado === 'foge' ? m.vel * 1.6 : m.vel;
      if (sp > lim) { m.vx *= lim / sp; m.vy *= lim / sp; }
      m.x = clamp(m.x + m.vx * dt, 5, MW - 5); m.y = clamp(m.y + m.vy * dt, 5, MH - 5);
      if (!jog.dirigindo && m.estado === 'voa' && jog.invul <= 0 && dist(m.x, m.y, jog.x, jog.y) < 20) {
        jog.vida--; jog.invul = 1.3; picadasOnda++; m.estado = 'foge'; m.t = 0; abalo = 1;
        SOM.pica(); flutuar('Picada! -1', jog.x, jog.y - 36, '#b91c1c', 1.1, 17);
        if (jog.vida <= 0) { fimJogo(false, 'O agente levou picadas demais'); return; }
      }
      for (const f of fumaca) if (f.t < f.vida * 0.85 && dist(m.x, m.y, f.x, f.y) < f.rr * 0.92) { matar(m); break; }
    }
    mosquitos = mosquitos.filter(m => m.a > 0);

    risco = clamp(vivos * 1.7 + criadouros * 8 + larvas * 2, 0, 100);
    if (!surto && risco >= 40) { surto = true; SOM.sirene(); flutuar('Surto! O caminhão do fumacê foi liberado', W / 2, 110, '#b91c1c', 3, 18, true); }
    else if (surto && risco < 15) { surto = false; flutuar('Surto controlado: o caminhão para de soltar fumaça', W / 2, 110, '#15803d', 3, 16, true); }
    if (risco >= 100) { fimJogo(false, 'O bairro foi tomado pelo mosquito'); return; }
    if (!slots.some(ativo) && vivos === 0 && proxEnchente >= fila.length && bombas.length === 0) { fimOnda(true); return; }
    if (tempoOnda <= 0) { tempoOnda = 0; fimOnda(false); }

    CAM.x = clamp(jog.x - W / 2, 0, MW - W); CAM.y = clamp(jog.y - H / 2, 0, MH - H);
  }

  function lancar() {
    if (estado !== 'jogando') return;
    if (jog.dirigindo) { flutuar('Saia do caminhão para limpar o foco', jog.x, jog.y - 40, '#b45309', 1.6); return; }
    if (jog.bombas <= 0) { flutuar('Sem bombas: espere recarregar', jog.x, jog.y - 40, '#b91c1c', 1); SOM.erra(); return; }
    jog.bombas--; jog.lanca = 0.35;
    const ALC = 400, peso = { criadouro: 0, larvas: 50, agua: 100 };
    let alvo = null, melhor = 1e9;
    for (const s of slots) {
      if (!ativo(s) || bombas.some(b => b.alvo === s)) continue;
      const d = dist(s.x, s.y, jog.x, jog.y); if (d > ALC) continue;
      let da = Math.atan2(s.y - jog.y, s.x - jog.x) - jog.ang; da = Math.abs(Math.atan2(Math.sin(da), Math.cos(da)));
      const v = d + (da > Math.PI / 2 ? 220 : 0) + peso[s.estado];
      if (v < melhor) { melhor = v; alvo = s; }
    }
    const x0 = jog.x, y0 = jog.y; let x1, y1;
    if (alvo) { x1 = alvo.x; y1 = alvo.y; jog.ang = Math.atan2(y1 - y0, x1 - x0); }
    else { x1 = clamp(jog.x + Math.cos(jog.ang) * 200, 10, MW - 10); y1 = clamp(jog.y + Math.sin(jog.ang) * 200, 10, MH - 10); }
    const d = Math.hypot(x1 - x0, y1 - y0);
    bombas.push({ x: x0, y: y0, x0, y0, x1, y1, t: 0, dur: 0.45 + d / 1100, altMax: 40 + d * 0.3, alt: 0, giro: 0, alvo });
    SOM.joga();
  }
  function explodir(b) {
    abalo = Math.max(abalo, 0.5);
    for (let i = 0; i < 24; i++) { const a = rnd(0, 6.28), v = rnd(60, 200); parts.push({ x: b.x1, y: b.y1, vx: Math.cos(a) * v, vy: Math.sin(a) * v, vida: rnd(0.5, 0.9), t: 0, r: rnd(3, 7), cor: i % 3 ? 'rgba(125,200,240,.9)' : 'rgba(255,255,255,.95)' }); }
    parts.push({ anel: true, x: b.x1, y: b.y1, vx: 0, vy: 0, vida: 0.45, t: 0, r: 64 });
    for (const m of mosquitos) if (m.estado !== 'morto' && dist(m.x, m.y, b.x1, b.y1) < 70) matar(m);
    const s = slots.find(s => ativo(s) && dist(s.x, s.y, b.x1, b.y1) < 40);
    if (s) limpar(s); else { SOM.erra(); if (!b.alvo) flutuar('Nenhum foco ao alcance', b.x1, b.y1 - 30, '#475569', 1); }
  }
  function caminhao() {
    if (estado !== 'jogando') return;
    if (jog.dirigindo) {
      // sai pelo lado
      for (const k of [1, -1, 2, -2]) {
        const a = cam.ang + k * Math.PI / 2, x = cam.x + Math.cos(a) * 40, y = cam.y + Math.sin(a) * 40;
        if (!bateCasa(x, y, 13)) { jog.x = x; jog.y = y; break; }
      }
      jog.dirigindo = false; cam.vel = 0; chiar(false); return;
    }
    if (dist(jog.x, jog.y, cam.x, cam.y) > 80) { flutuar('Chegue perto do caminhão', jog.x, jog.y - 40, '#475569', 1.2); return; }
    if (!surto) { flutuar('O caminhão do fumacê só sai em surto (risco acima de 40%)', jog.x, jog.y - 44, '#b45309', 2.4); return; }
    jog.dirigindo = true; jog.borrifa = false; chiar(false);
    flutuar('Dirigindo: o fumacê sai por trás', cam.x, cam.y - 40, '#0f172a', 1.8);
  }

  // ---------- Desenho do que muda ----------
  function agua(g, x, y, rx, ry, s) {
    elip(g, x, y, rx, ry, s.estado === 'criadouro' ? '#4f9e8f' : '#58b6ea');
    g.strokeStyle = 'rgba(255,255,255,.75)'; g.lineWidth = 1.2; const o = Math.sin(relogio * 3 + s.id) * rx * 0.3;
    g.beginPath(); g.moveTo(x - rx * 0.4 + o, y - ry * 0.3); g.lineTo(x + o, y - ry * 0.3); g.stroke();
    if (s.estado !== 'agua') {
      g.strokeStyle = '#1f2937'; g.lineWidth = 1.2;
      for (let i = 0; i < 3; i++) { const lx = x + (i - 1) * rx * 0.45, ly = y + Math.sin(relogio * 7 + i * 2) * ry * 0.3;
        g.beginPath(); g.moveTo(lx, ly - 2); g.quadraticCurveTo(lx + 2 * Math.sin(relogio * 12 + i), ly, lx, ly + 2); g.stroke(); }
    }
  }
  function selo(g, x, y) { elip(g, x, y, 9, 9, '#16a34a'); g.strokeStyle = '#fff'; g.lineWidth = 2.4; g.beginPath(); g.moveTo(x - 4, y); g.lineTo(x - 1, y + 3); g.lineTo(x + 4.5, y - 3.5); g.stroke(); }
  function desenharSlot(g, s) {
    if (s.onda > onda && s.estado === 'seco' && estado !== 'inicio' && estado !== 'historia') return;
    const { x, y } = s, at = ativo(s), lp = s.estado === 'limpo';
    g.save(); if (s.brilho > 0) { g.shadowColor = 'rgba(134,239,172,.9)'; g.shadowBlur = 18 * s.brilho; }
    switch (s.tipo) {
      case 'pneu':
        if (lp) { selo(g, x, y); break; }
        elip(g, x + 3, y + 3, 18, 18, 'rgba(0,0,0,.2)'); elip(g, x, y, 18, 18, s.cor || '#2b2c31'); elip(g, x, y, 9, 9, '#151518');
        g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = 2; g.beginPath(); g.arc(x, y, 14, 3.5, 5); g.stroke();
        if (at) agua(g, x, y, 8, 8, s); break;
      case 'balde':
        elip(g, x + 3, y + 3, 13, 13, 'rgba(0,0,0,.2)'); elip(g, x, y, 13, 13, '#e04848');
        if (lp) { elip(g, x, y, 9, 9, '#c23c3c'); break; }
        elip(g, x, y, 10.5, 10.5, '#b93434'); if (at) agua(g, x, y, 9.5, 9.5, s);
        g.strokeStyle = '#9ca3af'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(x - 13, y); g.quadraticCurveTo(x, y + 20, x + 13, y); g.stroke(); break;
      case 'vaso':
        elip(g, x, y, 18, 18, lp ? '#e8d3a2' : '#c4703f'); if (at) { g.lineWidth = 5; g.strokeStyle = s.estado === 'criadouro' ? '#4f9e8f' : '#58b6ea'; g.beginPath(); g.arc(x, y, 15, 0, 6.29); g.stroke(); }
        elip(g, x, y, 12, 12, '#c8693a'); g.fillStyle = '#3f9b4b';
        for (let k = 0; k < 6; k++) { g.save(); g.translate(x, y); g.rotate(k * 1.05); elip(g, 6, 0, 8, 3.2); g.fill(); g.restore(); }
        break;
      case 'garrafa':
        if (lp) { selo(g, x, y); break; }
        g.save(); g.translate(x, y); g.rotate(0.6); g.fillStyle = 'rgba(70,160,100,.9)'; retR(g, -6, -11, 12, 22, 4); g.fill(); g.fillRect(-3, -16, 6, 6); g.restore();
        if (at) agua(g, x - 5, y - 9, 3, 3, s); break;
      case 'lata':
        if (lp) { g.fillStyle = '#15803d'; retR(g, x - 12, y - 12, 24, 24, 4); g.fill(); g.fillStyle = '#166534'; g.fillRect(x - 12, y - 3, 24, 6); break; }
        elip(g, x + 2, y + 2, 9, 9, 'rgba(0,0,0,.2)'); elip(g, x, y, 9, 9, '#b8bcc4'); elip(g, x, y, 7, 7, '#8c919a'); if (at) agua(g, x, y, 6.5, 6.5, s);
        elip(g, x + 16, y + 6, 6, 6, '#b8bcc4'); break;
      case 'lona':
        g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(x - 30, y - 20, 64, 44);
        g.fillStyle = lp ? '#3b82c4' : '#4a8fd0'; g.fillRect(x - 32, y - 22, 64, 44);
        if (lp) { g.strokeStyle = '#d4b483'; g.lineWidth = 1.5; [[-32, -22], [32, -22], [-32, 22], [32, 22]].forEach(([a, b]) => { g.beginPath(); g.moveTo(x + a, y + b); g.lineTo(x + a * 1.25, y + b * 1.3); g.stroke(); }); }
        else { g.fillStyle = 'rgba(0,0,0,.12)'; elip(g, x, y, 22, 14); g.fill(); if (at) agua(g, x, y, 17, 10, s); }
        break;
      case 'caixa':
        elip(g, x + 4, y + 4, 20, 20, 'rgba(0,0,0,.22)'); elip(g, x, y, 20, 20, '#2f7fd1');
        if (lp) { elip(g, x, y, 18, 18, '#174a85'); elip(g, x, y, 6, 6, '#123b6b'); }
        else { if (at) agua(g, x, y, 16, 16, s); else elip(g, x, y, 16, 16, '#1d5ea3'); elip(g, x + 24, y + 14, 14, 14, '#174a85'); }
        break;
      case 'calha': {
        const L = s.larg || 100; g.fillStyle = '#9aa1aa'; g.fillRect(x - L / 2, y - 4, L, 8);
        if (at) { g.fillStyle = s.estado === 'criadouro' ? '#4f9e8f' : '#58b6ea'; g.fillRect(x - L / 2 + 4, y - 2, L - 8, 4);
          [[-0.35, '#8a6a3a'], [-0.1, '#6b8e3a'], [0.2, '#9a7a3a'], [0.38, '#5f8b37']].forEach(([k, c]) => { elip(g, x + k * L, y, 6, 3.5, c); }); }
        else if (!lp) [[-0.2, '#8a6a3a'], [0.25, '#6b8e3a']].forEach(([k, c]) => elip(g, x + k * L, y, 5, 3, c));
        break;
      }
      case 'piscina':
        g.fillStyle = '#e5e7eb'; retR(g, x - 32, y - 20, 64, 40, 9); g.fill();
        g.fillStyle = at ? (s.estado === 'criadouro' ? '#4d7c4a' : '#6aa86a') : '#5cc2ec'; retR(g, x - 27, y - 15, 54, 30, 6); g.fill();
        if (at) agua(g, x, y, 16, 7, s);
        else { g.strokeStyle = 'rgba(255,255,255,.6)'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(x - 20, y - 4); g.quadraticCurveTo(x - 10, y - 9, x, y - 4); g.stroke(); }
        break;
    }
    g.restore();
    if (at) marcador(g, s);
  }
  function corEstado(s) { return s.estado === 'agua' ? '#2563eb' : s.estado === 'larvas' ? '#d97706' : '#dc2626'; }
  function iconeMarcador(g, s) {
    g.strokeStyle = '#fff'; g.lineWidth = 2; g.fillStyle = '#fff';
    if (s.estado === 'agua') { g.beginPath(); g.moveTo(0, -7); g.quadraticCurveTo(7, 2, 0, 7); g.quadraticCurveTo(-7, 2, 0, -7); g.fill(); }
    else if (s.estado === 'larvas') { g.beginPath(); g.moveTo(-6, -2); g.quadraticCurveTo(-3, -7, 0, -2); g.quadraticCurveTo(3, 3, 6, -2); g.stroke(); g.beginPath(); g.moveTo(-6, 4); g.quadraticCurveTo(-3, -1, 0, 4); g.quadraticCurveTo(3, 9, 6, 4); g.stroke(); }
    else { g.font = 'bold 16px Inter, system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('!', 0, 1); }
  }
  function marcador(g, s) {
    const c = conf(), mx = s.x, my = s.y - 34 + Math.sin(relogio * 4 + s.id) * 2.5, cor = corEstado(s);
    const pulso = s.estado === 'criadouro' ? 1 + Math.sin(relogio * 10) * 0.12 : 1;
    g.save(); g.translate(mx, my); g.scale(pulso, pulso); elip(g, 0, 0, 12, 12, cor); iconeMarcador(g, s); g.restore();
    if (s.estado !== 'criadouro') { g.strokeStyle = cor; g.lineWidth = 3; g.beginPath(); g.arc(mx, my, 16, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (s.t / c.estagio)); g.stroke(); }
  }
  function desenharMosquito(g, m) {
    g.save(); g.globalAlpha = m.a; g.translate(m.x, m.y);
    const ang = m.estado === 'morto' ? m.gira : Math.atan2(m.vy, m.vx); g.rotate(ang); g.scale(1.5, 1.5);
    if (m.estado !== 'morto') { elip(g, 2, 10, 7, 3, 'rgba(0,0,0,.15)'); }
    g.strokeStyle = '#111'; g.lineWidth = 0.9;
    for (const sy of [-1, 1]) for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(-1 + i * 2, 0); g.lineTo(-3 + i * 4, sy * 6); g.lineTo(-6 + i * 6, sy * 10); g.stroke(); }
    const bate = m.estado === 'morto' ? 0.3 : Math.sin(m.fase * 6);
    g.fillStyle = 'rgba(210,228,250,.6)';
    elip(g, -2, -5 - bate * 1.5, 6, 2.6); g.fill(); elip(g, -2, 5 + bate * 1.5, 6, 2.6); g.fill();
    elip(g, -7, 0, 7, 2.4, '#1d1d22'); g.fillStyle = '#f5f5f5'; [-10, -7, -4].forEach(xx => g.fillRect(xx, -2, 1, 4));
    elip(g, 1, 0, 3.2, 2.8, '#26262c'); g.fillStyle = '#fff'; g.fillRect(0, -1.6, 2.5, 0.8); g.fillRect(0, 0.8, 2.5, 0.8);
    elip(g, 4.6, 0, 1.9, 1.9, '#1d1d22'); g.strokeStyle = '#1d1d22'; g.beginPath(); g.moveTo(6, 0); g.lineTo(10, 0); g.stroke();
    g.restore();
  }
  function desenharJogador(g) {
    if (jog.dirigindo) return;
    g.save();
    if (jog.invul > 0 && Math.floor(jog.invul * 12) % 2 === 0) g.globalAlpha = 0.45;
    g.translate(jog.x, jog.y); g.scale(1.3, 1.3); elip(g, 3, 4, 16, 14, 'rgba(0,0,0,.22)'); g.rotate(jog.ang);
    const p = Math.sin(jog.passo) * ((jog.vx || jog.vy) ? 6 : 0);
    elip(g, p, -6, 6, 3.5, '#111'); elip(g, -p, 6, 6, 3.5, '#111');
    g.fillStyle = '#e8b422'; retR(g, -19, -8, 10, 16, 3); g.fill(); g.fillStyle = '#c99812'; g.fillRect(-19, -1, 10, 2);
    elip(g, 0, 0, 10, 14, '#1c1c20'); g.fillStyle = '#34343b'; g.fillRect(-2, -12, 4, 24);
    g.strokeStyle = '#b8bcc4'; g.lineWidth = 1; g.beginPath(); g.moveTo(3, -11); g.lineTo(3, 11); g.stroke();
    if (jog.lanca > 0) { elip(g, 8, -12, 4.5, 4.5, '#d9a77e'); }
    else { elip(g, 8, 8, 4.5, 4, '#d9a77e'); g.fillStyle = '#6b7280'; g.fillRect(9, 6, 16, 4); g.fillStyle = '#374151'; g.fillRect(24, 5, 4, 6);
      g.strokeStyle = '#3a3a3a'; g.lineWidth = 2; g.beginPath(); g.moveTo(-12, 4); g.quadraticCurveTo(-4, 14, 9, 9); g.stroke(); }
    elip(g, 1, 0, 8, 8, '#e0b48c');
    g.fillStyle = '#5b3a24'; g.beginPath(); g.arc(0, 0, 8.4, Math.PI * 0.5, Math.PI * 1.5); g.fill(); elip(g, -1, 0, 6, 7.5, '#5b3a24');
    g.fillStyle = '#1b1d22'; retR(g, 5, -6, 4, 12, 2); g.fill(); g.fillStyle = 'rgba(160,210,255,.6)'; g.fillRect(6.5, -4.5, 1.2, 3);
    g.restore();
  }
  function desenharCaminhao(g) {
    g.save(); g.translate(cam.x, cam.y); elip(g, 4, 5, 38, 20, 'rgba(0,0,0,.22)'); g.rotate(cam.ang);
    g.fillStyle = '#f8fafc'; retR(g, -36, -16, 72, 32, 6); g.fill();
    g.fillStyle = '#15803d'; g.fillRect(-36, -16, 72, 5); g.fillRect(-36, 11, 72, 5);
    g.fillStyle = '#e2e8f0'; retR(g, 10, -14, 24, 28, 5); g.fill();
    g.fillStyle = '#1e3a5f'; retR(g, 22, -12, 9, 24, 3); g.fill();
    g.fillStyle = '#64748b'; retR(g, -30, -10, 32, 20, 3); g.fill(); g.fillStyle = '#94a3b8'; g.fillRect(-26, -6, 22, 4);
    g.fillStyle = '#374151'; g.fillRect(-40, -3, 6, 6);
    const pisca = surto && Math.sin(relogio * 12) > 0;
    elip(g, 16, 0, 4, 6, pisca ? '#f59e0b' : '#9a6a12');
    if (jog.dirigindo) { elip(g, 18, 0, 5, 5, '#5b3a24'); }
    g.restore();
  }

  function desenharHUD(g) {
    g.save(); g.font = '600 13px Inter, system-ui, sans-serif'; g.textBaseline = 'middle'; g.textAlign = 'left';
    g.fillStyle = 'rgba(15,23,42,.62)'; retR(g, 10, 10, 214, 82, 12); g.fill();
    g.fillStyle = '#fff'; g.fillText('Saúde', 22, 28);
    for (let i = 0; i < 5; i++) coracao(g, 84 + i * 26, 29, 1.35, i < jog.vida ? '#f43f5e' : 'rgba(255,255,255,.22)');
    g.fillStyle = '#fff'; g.fillText(jog.dirigindo ? 'Caminhão' : 'Fumacê', 22, 52);
    const tq = jog.dirigindo ? cam.tanque : jog.tanque;
    g.fillStyle = 'rgba(255,255,255,.2)'; retR(g, 92, 45, 120, 13, 6); g.fill();
    g.fillStyle = jog.dirigindo ? '#86efac' : jog.bloqueado ? '#f87171' : '#e2e8f0'; retR(g, 92, 45, Math.max(6, 120 * tq / 100), 13, 6); g.fill();
    g.fillStyle = '#fff'; g.fillText('Bombas', 22, 76);
    for (let i = 0; i < 3; i++) {
      const bx = 102 + i * 30, cheia = i < jog.bombas;
      elip(g, bx, 76, 9, 9, cheia ? '#22c55e' : 'rgba(255,255,255,.18)'); if (cheia) { g.fillStyle = '#60a5fa'; g.fillRect(bx - 3, 64, 6, 5); }
      if (i === jog.bombas) { g.strokeStyle = '#86efac'; g.lineWidth = 2.5; g.beginPath(); g.arc(bx, 76, 11, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (jog.recarga / 4.5)); g.stroke(); }
    }
    const c = conf();
    g.fillStyle = 'rgba(15,23,42,.62)'; retR(g, 380, 10, 200, 44, 12); g.fill();
    g.fillStyle = '#fff'; g.textAlign = 'center'; g.font = '700 14px Inter, system-ui, sans-serif'; g.fillText(arcade ? 'Arcade · semana ' + onda : 'Semana ' + onda + ' de ' + ONDAS, 480, 25);
    g.fillStyle = 'rgba(255,255,255,.2)'; retR(g, 396, 38, 168, 8, 4); g.fill();
    g.fillStyle = '#facc15'; retR(g, 396, 38, Math.max(4, 168 * tempoOnda / c.tempo), 8, 4); g.fill();
    if (surto) { g.fillStyle = Math.sin(relogio * 6) > 0 ? '#dc2626' : '#b91c1c'; retR(g, 405, 60, 150, 22, 11); g.fill(); g.fillStyle = '#fff'; g.font = '700 12px Inter, system-ui, sans-serif'; g.fillText('SURTO: caminhão liberado', 480, 71.5); }
    g.fillStyle = 'rgba(15,23,42,.62)'; retR(g, 736, 10, 214, 60, 12); g.fill();
    g.textAlign = 'left'; g.font = '600 13px Inter, system-ui, sans-serif'; g.fillStyle = '#fff'; g.fillText('Pontos', 748, 28);
    g.textAlign = 'right'; g.font = '700 17px Inter, system-ui, sans-serif'; g.fillText(pontos.toLocaleString('pt-BR'), 938, 28);
    g.textAlign = 'left'; g.font = '600 13px Inter, system-ui, sans-serif'; g.fillText('Risco', 748, 52);
    g.fillStyle = 'rgba(255,255,255,.2)'; retR(g, 796, 45, 142, 13, 6); g.fill();
    g.fillStyle = risco < 40 ? '#4ade80' : risco < 75 ? '#facc15' : '#f87171'; retR(g, 796, 45, Math.max(6, 142 * risco / 100), 13, 6); g.fill();
    g.fillStyle = '#fff'; g.fillRect(796 + 142 * 0.4, 43, 2, 17);
    // mapa
    g.fillStyle = 'rgba(15,23,42,.7)'; retR(g, MINI.x - 6, MINI.y - 6, MINI.w + 12, MINI.h + 12, 10); g.fill();
    if (miniBase) g.drawImage(miniBase, MINI.x, MINI.y, MINI.w, MINI.h);
    const sx = MINI.w / MW, sy = MINI.h / MH;
    g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = 1; g.strokeRect(MINI.x + CAM.x * sx, MINI.y + CAM.y * sy, W * sx, H * sy);
    for (const s of slots) if (ativo(s)) { elip(g, MINI.x + s.x * sx, MINI.y + s.y * sy, 3.2, 3.2, corEstado(s)); }
    g.fillStyle = '#f8fafc'; g.fillRect(MINI.x + cam.x * sx - 3, MINI.y + cam.y * sy - 2, 6, 4);
    elip(g, MINI.x + jog.x * sx, MINI.y + jog.y * sy, 3.5, 3.5, '#facc15'); g.strokeStyle = '#0f172a'; g.lineWidth = 1; g.stroke();
    g.restore();
  }
  function setas(g) { // focos fora da tela
    for (const s of slots) {
      if (!ativo(s)) continue;
      const sx = s.x - CAM.x, sy = s.y - CAM.y;
      if (sx > 0 && sx < W && sy > 0 && sy < H) continue;
      const cx = W / 2, cy = H / 2, a = Math.atan2(sy - cy, sx - cx);
      const k = Math.min((W / 2 - 34) / Math.abs(Math.cos(a) || 1e-6), (H / 2 - 34) / Math.abs(Math.sin(a) || 1e-6));
      const px = cx + Math.cos(a) * k, py = cy + Math.sin(a) * k;
      g.save(); g.translate(px, py); g.globalAlpha = 0.9;
      elip(g, 0, 0, 12, 12, corEstado(s)); iconeMarcador(g, s);
      g.rotate(a); g.fillStyle = corEstado(s); g.beginPath(); g.moveTo(20, 0); g.lineTo(13, -6); g.lineTo(13, 6); g.fill(); g.restore();
    }
  }

  function desenhar() {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    const k = escala * dpr, ab = reduzMov ? 0 : abalo * 4;
    const ox = ab ? rnd(-ab, ab) : 0, oy = ab ? rnd(-ab, ab) : 0;
    if (mundo) {
      ctx.imageSmoothingEnabled = true;
      ctx.drawImage(mundo, (CAM.x + ox) * kMundo, (CAM.y + oy) * kMundo, W * kMundo, H * kMundo, 0, 0, tela.width, tela.height);
    }
    const g = ctx;
    g.setTransform(k, 0, 0, k, -(CAM.x + ox) * k, -(CAM.y + oy) * k);
    const vis = (x, y, m) => x > CAM.x - m && x < CAM.x + W + m && y > CAM.y - m && y < CAM.y + H + m;
    for (const s of slots) if (vis(s.x, s.y, 80)) desenharSlot(g, s);
    for (const m of mosquitos) if (m.estado === 'morto' && vis(m.x, m.y, 20)) desenharMosquito(g, m);
    desenharCaminhao(g); desenharJogador(g);
    for (const f of fumaca) { if (!vis(f.x, f.y, 80)) continue; const a = 0.5 * (1 - f.t / f.vida); g.fillStyle = 'rgba(236,238,242,' + a.toFixed(3) + ')'; elip(g, f.x, f.y, f.rr, f.rr); g.fill(); }
    for (const m of mosquitos) if (m.estado !== 'morto' && vis(m.x, m.y, 20)) desenharMosquito(g, m);
    for (const b of bombas) {
      elip(g, b.x, b.y, 7, 4, 'rgba(0,0,0,.25)');
      g.save(); g.translate(b.x, b.y - b.alt); g.rotate(b.giro); const sc = 1 + b.alt / 120; g.scale(sc, sc);
      elip(g, 0, 0, 7, 7, '#16a34a'); g.fillStyle = '#60a5fa'; g.fillRect(-3, -10, 6, 4); g.restore();
    }
    for (const p of parts) {
      const a = 1 - p.t / p.vida;
      if (p.anel) { g.strokeStyle = 'rgba(125,200,240,' + a + ')'; g.lineWidth = 4; g.beginPath(); g.arc(p.x, p.y, p.r * (p.t / p.vida), 0, Math.PI * 2); g.stroke(); continue; }
      g.globalAlpha = Math.max(0, a); elip(g, p.x, p.y, p.r, p.r, p.cor); g.globalAlpha = 1;
    }
    g.textAlign = 'center'; g.textBaseline = 'middle';
    const texto = t => {
      const a = Math.min(1, (t.vida - t.t) * 3), yy = t.y - t.t * 22;
      g.globalAlpha = Math.max(0, a); g.font = '700 ' + t.tam + 'px Inter, system-ui, sans-serif';
      g.lineWidth = 4; g.strokeStyle = 'rgba(255,255,255,.9)'; g.strokeText(t.txt, t.x, yy); g.fillStyle = t.cor; g.fillText(t.txt, t.x, yy); g.globalAlpha = 1;
    };
    for (const t of textos) if (!t.tela) texto(t);
    g.setTransform(k, 0, 0, k, 0, 0);
    if (chuva.length) {
      g.fillStyle = 'rgba(40,60,90,' + Math.min(0.2, chuva.length / 1000) + ')'; g.fillRect(0, 0, W, H);
      g.strokeStyle = 'rgba(200,225,255,.6)'; g.lineWidth = 1.4; g.beginPath();
      for (const c of chuva) { g.moveTo(c.x, c.y); g.lineTo(c.x - 3, c.y - 14); } g.stroke();
    }
    if (estado === 'jogando') setas(g);
    g.textAlign = 'center'; g.textBaseline = 'middle';
    for (const t of textos) if (t.tela) texto(t);
    if (estado === 'jogando' || estado === 'pausa' || estado === 'entreOndas') desenharHUD(g);
  }

  // ---------- Laço ----------
  let ultimo = 0, visivel = true, rodando = false;
  function quadro(t) {
    if (!visivel || document.hidden) { rodando = false; return; }
    const dt = Math.min(0.05, (t - ultimo) / 1000 || 0.016); ultimo = t;
    atualizar(dt); desenhar(); requestAnimationFrame(quadro);
  }
  function ligar() { if (!rodando) { rodando = true; ultimo = performance.now(); requestAnimationFrame(quadro); } }
  new IntersectionObserver(([e]) => { visivel = e.isIntersecting; if (!visivel) pausar(true); else ligar(); }, { threshold: 0.15 }).observe(palco);
  document.addEventListener('visibilitychange', () => { if (document.hidden) pausar(true); else ligar(); });

  // ---------- Teclado ----------
  function soltarTudo() {
    Object.keys(teclas).forEach(k => { teclas[k] = false; }); joy.ativo = false; joy.dx = joy.dy = 0; posicionarBotao(0, 0);
    document.querySelectorAll('.jt-botao.ativo').forEach(b => b.classList.remove('ativo'));
  }
  const MAPA = { ArrowLeft: 'esq', KeyA: 'esq', ArrowRight: 'dir', KeyD: 'dir', ArrowUp: 'cima', KeyW: 'cima', ArrowDown: 'baixo', KeyS: 'baixo', Space: 'fumaca', KeyJ: 'fumaca', KeyF: 'fumaca' };
  document.addEventListener('keydown', e => {
    if (e.target.closest && e.target.closest('input, textarea, select')) return;
    const emJogo = estado === 'jogando' && visivel;
    if (MAPA[e.code] && emJogo) { teclas[MAPA[e.code]] = true; e.preventDefault(); iniciarAudio(); }
    else if ((e.code === 'KeyK' || e.code === 'KeyB' || e.code === 'KeyL') && emJogo) { if (!e.repeat) lancar(); e.preventDefault(); }
    else if ((e.code === 'KeyE' || e.code === 'Enter') && emJogo) { if (!e.repeat) caminhao(); e.preventDefault(); }
    else if ((e.code === 'KeyP' || e.code === 'Escape') && (estado === 'jogando' || estado === 'pausa')) { pausar(estado === 'jogando'); e.preventDefault(); }
    else if (e.code === 'KeyM' && visivel) alternarSom();
  });
  document.addEventListener('keyup', e => { if (MAPA[e.code]) teclas[MAPA[e.code]] = false; });
  window.addEventListener('blur', soltarTudo);

  // ---------- Toque: joystick e botões ----------
  const base = document.getElementById('jtJoy'), botaoJoy = document.getElementById('jtJoyBotao');
  function posicionarBotao(dx, dy) { if (botaoJoy) botaoJoy.style.transform = `translate(calc(-50% + ${dx * 34}%), calc(-50% + ${dy * 34}%))`; }
  if (base) {
    let id = null;
    const mover = e => {
      const r = base.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, raio = r.width / 2;
      let dx = (e.clientX - cx) / raio, dy = (e.clientY - cy) / raio; const n = Math.hypot(dx, dy); if (n > 1) { dx /= n; dy /= n; }
      joy.dx = dx; joy.dy = dy; posicionarBotao(dx, dy);
    };
    base.addEventListener('pointerdown', e => { e.preventDefault(); iniciarAudio(); id = e.pointerId; joy.ativo = true; try { base.setPointerCapture(id); } catch (er) {} mover(e); });
    base.addEventListener('pointermove', e => { if (e.pointerId === id) mover(e); });
    const fim = e => { if (e.pointerId !== id) return; id = null; joy.ativo = false; joy.dx = joy.dy = 0; posicionarBotao(0, 0); };
    base.addEventListener('pointerup', fim); base.addEventListener('pointercancel', fim);
  }
  document.querySelectorAll('.jt-botao').forEach(b => {
    const acao = b.dataset.tecla;
    const solta = () => { b.classList.remove('ativo'); if (acao === 'fumaca') teclas.fumaca = false; };
    b.addEventListener('pointerdown', e => {
      e.preventDefault(); iniciarAudio(); b.classList.add('ativo'); try { b.setPointerCapture(e.pointerId); } catch (er) {}
      if (acao === 'bomba') lancar(); else if (acao === 'caminhao') caminhao(); else teclas.fumaca = true;
    });
    b.addEventListener('pointerup', solta); b.addEventListener('pointercancel', solta); b.addEventListener('lostpointercapture', solta);
    b.addEventListener('contextmenu', e => e.preventDefault());
  });

  // ---------- Barra ----------
  // ---------- Arcade: fechar no canto e gravar no mural ao fim de cada semana ----------
  let rodada = null;
  const VERSAO_ARCADE = 'v2-arcade-1';
  function novaRodada() {
    if (window.SerufoDados && window.SerufoDados.novaRodada) return window.SerufoDados.novaRodada();
    return 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, () => (Math.random() * 16 | 0).toString(16));
  }
  function salvarSemana() {
    const D = window.SerufoDados; if (!D || !rodada) return;
    const r = { jogo: MURAL_JOGO, semana: onda, pontos, duracao: Math.max(1, Math.round(tempoJogo)), focos: focosTotal, mosquitos: mortosTotal, versao: VERSAO_ARCADE, rodada };
    const guardar = () => { try { localStorage.setItem(PENDENTE, JSON.stringify({ ...r, em: Date.now() })); } catch (e) {} };
    const aviso = t => { const el = document.getElementById('jcSalvo'); if (el) el.textContent = t; };
    const u = D.usuario();
    if (!u || !u.apelido) { guardar(); aviso('Entre para a sua semana ' + r.semana + ' ficar no mural.'); return; }
    aviso('Gravando a semana ' + r.semana + ' no mural...');
    D.registrarPartida(r).then(res => {
      try { localStorage.removeItem(PENDENTE); } catch (e) {}
      aviso(res && res.no_mural ? 'Semana ' + r.semana + ' gravada no mural: ' + res.posicao + 'º lugar.' : 'A semana foi gravada, mas não entrou no mural.');
      if (window.SerufoMural) window.SerufoMural.atualizar();
    }).catch(e => { guardar(); aviso('Não deu para gravar agora; tento de novo na próxima semana.'); });
  }
  const btFechar = document.getElementById('jbFechar');
  if (btFechar) {
    btFechar.addEventListener('click', () => {
      if (!arcade || !(estado === 'jogando' || estado === 'pausa')) return;
      if (estado === 'jogando') pausar(true);
      const u = window.SerufoDados && window.SerufoDados.usuario();
      mostrar(`<div class="jc-cartao"><p class="jc-selo">Modo arcade</p><h3>Encerrar o arcade?</h3>
        <p class="jc-resumo">Você está na semana ${onda}, com ${pontos.toLocaleString('pt-BR')} pontos. ${u && u.apelido ? 'A partida vai para o mural.' : 'Entre com a sua conta para a partida ir para o mural.'}</p>
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="encerrar">Encerrar</button>
        <button type="button" class="jc-botao sec" data-acao="continuar">Continuar jogando</button></div></div>`);
      atualizarBotaoPausa();
    });
    setInterval(() => { const v = arcade && (estado === 'jogando' || estado === 'pausa'); if (btFechar.hidden === v) btFechar.hidden = !v; }, 250);
  }
  const btPausa = document.getElementById('jbPausa'), btSom = document.getElementById('jbSom'), btTela = document.getElementById('jbTela');
  function atualizarBotaoPausa() {
    const p = estado === 'pausa';
    btPausa.innerHTML = '<i class="fas ' + (p ? 'fa-play' : 'fa-pause') + '" aria-hidden="true"></i>';
    btPausa.setAttribute('aria-label', p ? 'Continuar' : 'Pausar'); btPausa.disabled = !(estado === 'jogando' || estado === 'pausa');
  }
  function alternarSom() {
    mudo = !mudo; try { localStorage.setItem('patrulha-antidengue-mudo', mudo ? '1' : '0'); } catch (e) {}
    if (mudo) chiar(false); else iniciarAudio();
    btSom.innerHTML = '<i class="fas ' + (mudo ? 'fa-volume-xmark' : 'fa-volume-high') + '" aria-hidden="true"></i>';
    btSom.setAttribute('aria-label', mudo ? 'Ligar o som' : 'Desligar o som');
  }
  btPausa.addEventListener('click', () => pausar(estado === 'jogando'));
  btSom.addEventListener('click', () => alternarSom());
  mudo = !mudo; alternarSom();
  const emTelaCheia = () => !!(document.fullscreenElement || document.webkitFullscreenElement) || palco.classList.contains('jogo-cheio');
  function iconeTela() {
    const c = emTelaCheia();
    btTela.innerHTML = '<i class="fas ' + (c ? 'fa-compress' : 'fa-expand') + '" aria-hidden="true"></i>';
    btTela.setAttribute('aria-label', c ? 'Sair da tela cheia' : 'Tela cheia'); setTimeout(ajustar, 60);
  }
  btTela.addEventListener('click', async () => {
    iniciarAudio();
    if (palco.classList.contains('jogo-cheio')) { palco.classList.remove('jogo-cheio'); document.body.style.overflow = ''; iconeTela(); return; }
    if (document.fullscreenElement || document.webkitFullscreenElement) { (document.exitFullscreen || document.webkitExitFullscreen).call(document); return; }
    const pedir = palco.requestFullscreen || palco.webkitRequestFullscreen;
    try { if (!pedir) throw new Error('sem tela cheia'); await pedir.call(palco); if (screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').catch(() => {}); }
    catch (e) { palco.classList.add('jogo-cheio'); document.body.style.overflow = 'hidden'; }
    iconeTela();
  });
  document.addEventListener('fullscreenchange', iconeTela); document.addEventListener('webkitfullscreenchange', iconeTela);

  // ---------- Começo ----------
  slots = novosSlots();
  slots.forEach((s, i) => { if (s.onda === 1 && i % 3 === 0) s.estado = i % 2 ? 'larvas' : 'agua'; });
  for (let i = 0; i < 6; i++) novoMosquito(rnd(300, 1200), rnd(200, 800));
  ajustar(); telaInicio(); atualizarBotaoPausa(); ligar();
  if (window.__testeJogo) window.__testeJogo({ jog, cam, mosquitos: () => mosquitos, slots: () => slots, estado: () => estado, surto: () => surto,
    arcade: (v) => { arcade = v; }, info: () => ({ onda, pontos, tempoJogo, focosTotal, mortosTotal, arcade, risco, tempoOnda, proxEnchente, fila: fila.length, c: conf() }) });
})();
