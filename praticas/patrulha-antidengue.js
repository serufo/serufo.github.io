/* Patrulha Antidengue: jogo 2D em canvas, sem bibliotecas.
   Serufo · serufo.github.io · Desenhado todo em código. */
(() => {
  'use strict';

  // ---------- Medidas do mundo (coordenadas lógicas) ----------
  const W = 960, H = 540, CHAO = 505, ONDAS = 5;
  const palco = document.getElementById('jogo');
  const area = document.getElementById('jogoArea');
  const tela = document.getElementById('jogoTela');
  const ctx = tela.getContext('2d');
  const camada = document.getElementById('jogoCamada');
  const reduzMov = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const rnd = (a, b) => a + Math.random() * (b - a);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const dist = (ax, ay, bx, by) => Math.hypot(ax - bx, ay - by);

  // ---------- Focos possíveis (posição da água) ----------
  const SLOTS_BASE = [
    { tipo: 'pneu', x: 62, y: 436, onda: 1 },
    { tipo: 'vaso', x: 152, y: 438, onda: 2 },
    { tipo: 'calha', x: 222, y: 244, onda: 3 },
    { tipo: 'balde', x: 292, y: 436, onda: 1 },
    { tipo: 'caixa', x: 402, y: 180, onda: 3 },
    { tipo: 'garrafa', x: 446, y: 412, onda: 2 },
    { tipo: 'calha', x: 508, y: 244, onda: 3 },
    { tipo: 'pneu', x: 566, y: 436, onda: 1 },
    { tipo: 'lona', x: 660, y: 432, onda: 4 },
    { tipo: 'lata', x: 772, y: 438, onda: 4 },
    { tipo: 'caixa', x: 862, y: 180, onda: 4 },
    { tipo: 'vaso', x: 842, y: 438, onda: 2 },
    { tipo: 'pneu', x: 916, y: 436, onda: 1 }
  ];
  const NOME = { pneu: 'pneu', vaso: 'prato do vaso', calha: 'calha', balde: 'balde', caixa: "caixa d'água",
    garrafa: 'garrafa', lona: 'lona', lata: 'lata' };
  const FEITO = { pneu: 'Pneu recolhido!', vaso: 'Areia no prato!', calha: 'Calha limpa!', balde: 'Balde virado!',
    caixa: 'Caixa tampada!', garrafa: 'Garrafa virada!', lona: 'Lona esticada!', lata: 'Lata no lixo!' };
  // Recipientes que podem voltar (lixo novo); os consertos de vez ficam limpos
  const VOLTA = { pneu: 1, lata: 1, garrafa: 1, balde: 1 };

  const CONF = [ // por semana
    null,
    { enchentes: 6, intervalo: 8, tempo: 75, vel: 62, estagio: 8.5, cria: 5.5, entram: 2 },
    { enchentes: 8, intervalo: 7, tempo: 75, vel: 72, estagio: 7.5, cria: 5, entram: 3 },
    { enchentes: 10, intervalo: 6, tempo: 80, vel: 80, estagio: 7, cria: 4.5, entram: 4 },
    { enchentes: 12, intervalo: 5.5, tempo: 85, vel: 88, estagio: 6.5, cria: 4.2, entram: 5 },
    { enchentes: 15, intervalo: 4.5, tempo: 90, vel: 98, estagio: 6, cria: 3.8, entram: 6 }
  ];

  // Modo arcade: semanas sem fim, cada uma um pouco mais difícil (a semana 1 é igual à do modo normal).
  // As mesmas fórmulas estão em supabase/esquema.sql (teto_semana) para conferir o placar no servidor.
  function confArcade(n) {
    const k = Math.exp(-(n - 1) / 10);
    return {
      enchentes: Math.round(Math.min(30, 6 + 2.2 * Math.pow(n - 1, 0.85)) + Math.max(0, n - 40) * 0.25), // arredonda o total, como no banco
      intervalo: 2.4 + 5.6 * Math.exp(-(n - 1) / 9),
      tempo: 75 + Math.min(30, 2 * (n - 1)),
      vel: 62 + 48 * (1 - k) + Math.max(0, n - 30) * 0.4,
      estagio: 4.2 + 4.3 * k,
      cria: 2.8 + 2.7 * k,
      entram: Math.min(12, 2 + Math.floor((n - 1) * 0.6))
    };
  }
  const MURAL_JOGO = 'patrulha-antidengue', PENDENTE = 'patrulha-antidengue-arcade-pendente';

  const DICAS = [
    null,
    { titulo: 'Pneus e baldes', texto: 'Pneus parados acumulam água e viram criadouro. Guarde pneus em local coberto ou leve a um ponto de descarte. Baldes ficam secos e de boca para baixo.',
      fonte: 'Agência Gov (Ministério da Saúde) e Fiocruz', icone: 'pneu' },
    { titulo: 'Pratos de vasos e garrafas', texto: 'Coloque areia nos pratos dos vasos, ou lave-os toda semana com bucha. Esvazie garrafas PET e potes e guarde de boca para baixo.',
      fonte: 'Agência Gov (Ministério da Saúde) e Fiocruz', icone: 'vaso' },
    { titulo: "Caixa d'água e calhas", texto: "Caixas d'água e tambores foram os criadouros mais comuns nos levantamentos de 2023: cerca de 4 em cada 10 locais com larvas. Caixa sempre bem vedada, calhas limpas e sem folhas.",
      fonte: 'Ministério da Saúde (via Conass) e Fiocruz', icone: 'caixa' },
    { titulo: 'Lixo, lonas e ovos', texto: 'Amarre bem os sacos de lixo e não acumule entulho. Lona só bem esticada. Os ovos medem cerca de 0,5 mm e resistem até 1 ano no seco: esfregue a parede dos recipientes com bucha.',
      fonte: 'Agência Gov, Ministério da Saúde e Fiocruz', icone: 'lata' }
  ];

  const HISTORIA = [
    { titulo: 'Verão no Jardim Esperança', texto: 'Chove todo fim de tarde. No dia seguinte sobra água parada em pneus, baldes, vasos e calhas.' },
    { titulo: 'Um inimigo pequeno', texto: 'O Aedes aegypti põe ovos junto à água parada. Do ovo ao mosquito adulto são de 7 a 10 dias. Cerca de 75% dos focos ficam dentro ou em volta das casas.' },
    { titulo: 'Patrulha Antidengue', texto: 'O Agente Serufo tem duas ferramentas. O fumacê derruba o mosquito que está voando. A bomba de larvicida acaba com o foco. A fumaça não chega às larvas: se o foco ficar, o mosquito volta.' },
    { titulo: 'Sua missão', texto: 'Aguente 5 semanas de chuva. Acabe com os focos antes que virem mosquitos e não deixe o risco do bairro chegar a 100%.' }
  ];

  // ---------- Estado ----------
  let estado = 'inicio';
  let onda = 1, tempoOnda = 0, pontos = 0, recorde = 0;
  let slots = [], mosquitos = [], fumaca = [], bombas = [], parts = [], textos = [], chuva = [];
  let fila = [], proxEnchente = 0, chovendo = 0, risco = 0, riscoMax = 0;
  let picadasOnda = 0, avisoFumaca = 0, tutorialVisto = {}, abalo = 0, relogio = 0;
  let mortosTotal = 0, focosTotal = 0, arcade = false, tempoJogo = 0, recordeArcade = 0, visita = 1.5;
  const conf = () => arcade ? confArcade(onda) : CONF[onda];
  const mult = () => arcade ? 1 + 0.1 * (onda - 1) : 1;
  const ganhar = v => { const g = Math.round(v * mult()); pontos += g; return g; };
  const jog = { x: 480, vx: 0, dir: 1, vida: 5, invul: 0, passo: 0, tanque: 100, bloqueado: false,
    semUso: 0, bombas: 3, recarga: 0, lanca: 0, borrifa: false, emitir: 0 };
  const teclas = { esq: false, dir: false, fumaca: false };
  try { recorde = +localStorage.getItem('patrulha-antidengue-recorde') || 0; recordeArcade = +localStorage.getItem('patrulha-antidengue-recorde-arcade') || 0; } catch (e) {}

  // ---------- Som (WebAudio, só depois de um toque) ----------
  let audio = null, mudo = false, ruido = null, chiado = null;
  try { mudo = localStorage.getItem('patrulha-antidengue-mudo') === '1'; } catch (e) {}
  function iniciarAudio() {
    if (audio || mudo) return;
    try {
      audio = new (window.AudioContext || window.webkitAudioContext)();
      ruido = audio.createBuffer(1, audio.sampleRate, audio.sampleRate);
      const d = ruido.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    } catch (e) { audio = null; }
  }
  function tom(freq, dur, tipo = 'sine', vol = 0.12, ate = null) {
    if (!audio || mudo) return;
    const t = audio.currentTime, o = audio.createOscillator(), g = audio.createGain();
    o.type = tipo; o.frequency.setValueAtTime(freq, t);
    if (ate) o.frequency.exponentialRampToValueAtTime(ate, t + dur);
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
    o.connect(g).connect(audio.destination); o.start(t); o.stop(t + dur + 0.02);
  }
  function estouro(dur, freq, vol = 0.2) {
    if (!audio || mudo) return;
    const t = audio.currentTime, s = audio.createBufferSource(), f = audio.createBiquadFilter(), g = audio.createGain();
    s.buffer = ruido; f.type = 'lowpass'; f.frequency.value = freq;
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
    s.connect(f).connect(g).connect(audio.destination); s.start(t); s.stop(t + dur + 0.02);
  }
  function chiar(ligado) {
    if (!audio || mudo) { if (chiado) { chiado.s.stop(); chiado = null; } return; }
    if (ligado && !chiado) {
      const s = audio.createBufferSource(), f = audio.createBiquadFilter(), g = audio.createGain();
      s.buffer = ruido; s.loop = true; f.type = 'bandpass'; f.frequency.value = 2600; f.Q.value = 0.7;
      g.gain.value = 0.05; s.connect(f).connect(g).connect(audio.destination); s.start();
      chiado = { s, g };
    } else if (!ligado && chiado) { try { chiado.s.stop(); } catch (e) {} chiado = null; }
  }
  const SOM = {
    mata: () => tom(880, 0.08, 'triangle', 0.08, 300),
    pica: () => { tom(180, 0.18, 'square', 0.07, 90); },
    joga: () => tom(500, 0.25, 'sine', 0.06, 900),
    limpa: () => { estouro(0.35, 1200, 0.22); tom(660, 0.12, 'sine', 0.08); setTimeout(() => tom(990, 0.15, 'sine', 0.08), 90); },
    erra: () => estouro(0.25, 600, 0.15),
    onda: () => [523, 659, 784, 1046].forEach((f, i) => setTimeout(() => tom(f, 0.18, 'triangle', 0.09), i * 110)),
    perde: () => [392, 330, 262].forEach((f, i) => setTimeout(() => tom(f, 0.3, 'triangle', 0.09), i * 180)),
    alerta: () => tom(740, 0.1, 'square', 0.05)
  };

  // ---------- Tela e escala ----------
  let escala = 1, dpr = 1, fundo = null;
  function ajustar() {
    const r = area.getBoundingClientRect();
    if (!r.width || !r.height) return;
    escala = Math.min(r.width / W, r.height / H);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    const cw = Math.floor(W * escala), ch = Math.floor(H * escala);
    tela.style.width = cw + 'px'; tela.style.height = ch + 'px';
    tela.width = Math.round(cw * dpr); tela.height = Math.round(ch * dpr);
    const fs = clamp(cw / 52, 10.5, 18) + 'px';
    [camada, document.getElementById('jogoToque'), document.getElementById('jogoBarra')].forEach(el => {
      if (!el) return; el.style.width = cw + 'px'; el.style.height = ch + 'px'; el.style.fontSize = fs;
    });
    fundo = document.createElement('canvas');
    fundo.width = tela.width; fundo.height = tela.height;
    const g = fundo.getContext('2d');
    g.setTransform(escala * dpr, 0, 0, escala * dpr, 0, 0);
    desenharFundo(g);
  }
  new ResizeObserver(ajustar).observe(area);

  // ---------- Ajudas de desenho ----------
  function retR(g, x, y, w, h, r) {
    g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
    g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
  }
  function elip(g, x, y, rx, ry, cor) { g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); if (cor) { g.fillStyle = cor; g.fill(); } }
  function coracao(g, x, y, s, cor) {
    g.save(); g.translate(x, y); g.scale(s, s); g.beginPath(); g.moveTo(0, 4);
    g.bezierCurveTo(-7, -2, -5, -9, 0, -5); g.bezierCurveTo(5, -9, 7, -2, 0, 4); g.fillStyle = cor; g.fill(); g.restore();
  }

  // ---------- Cenário fixo ----------
  function casa(g, x, w, parede, telhado, laje) {
    const topo = 244;
    g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(x + 6, topo + 6, w, 400 - topo);
    g.fillStyle = parede; g.fillRect(x, topo, w, 400 - topo);
    g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(x, topo, w, 10);
    if (laje) {
      g.fillStyle = '#b9bcc2'; g.fillRect(x - 8, topo - 18, w + 16, 20);
      g.fillStyle = '#9da1a8'; g.fillRect(x - 8, topo - 2, w + 16, 4);
    } else {
      g.beginPath(); g.moveTo(x - 16, topo + 2); g.lineTo(x + w / 2, topo - 80); g.lineTo(x + w + 16, topo + 2); g.closePath();
      g.fillStyle = telhado; g.fill();
      g.strokeStyle = 'rgba(0,0,0,.15)'; g.lineWidth = 2;
      for (let i = 1; i < 6; i++) {
        const yy = topo + 2 - i * 13, k = (topo + 2 - yy) / 82;
        g.beginPath(); g.moveTo(x - 16 + k * (w / 2 + 16), yy); g.lineTo(x + w + 16 - k * (w / 2 + 16), yy); g.stroke();
      }
    }
    // porta
    const px = x + w / 2 - 22;
    g.fillStyle = '#7a4a2a'; retR(g, px, 318, 44, 82, 4); g.fill();
    g.fillStyle = '#5e381f'; g.fillRect(px + 6, 326, 32, 30); g.fillRect(px + 6, 362, 32, 30);
    elip(g, px + 36, 362, 2.5, 2.5, '#f2c230');
    // janelas
    [x + 18, x + w - 70].forEach(jx => {
      g.fillStyle = '#ffffff'; g.fillRect(jx - 4, 276, 60, 50);
      g.fillStyle = '#9fd3f2'; g.fillRect(jx, 280, 52, 42);
      g.fillStyle = 'rgba(255,255,255,.5)'; g.beginPath(); g.moveTo(jx, 280); g.lineTo(jx + 18, 280); g.lineTo(jx, 300); g.fill();
      g.strokeStyle = '#ffffff'; g.lineWidth = 3; g.beginPath(); g.moveTo(jx + 26, 280); g.lineTo(jx + 26, 322); g.stroke();
      g.fillStyle = '#ffffff'; g.fillRect(jx - 6, 326, 64, 5);
    });
  }
  function desenharFundo(g) {
    const ceu = g.createLinearGradient(0, 0, 0, 380);
    ceu.addColorStop(0, '#7cc6f5'); ceu.addColorStop(1, '#e6f6ff');
    g.fillStyle = ceu; g.fillRect(0, 0, W, H);
    const sol = g.createRadialGradient(820, 70, 10, 820, 70, 90);
    sol.addColorStop(0, 'rgba(255,240,170,1)'); sol.addColorStop(0.35, 'rgba(255,225,120,.9)'); sol.addColorStop(1, 'rgba(255,225,120,0)');
    g.fillStyle = sol; g.fillRect(700, 0, 260, 200);
    [[140, 70, 1], [420, 46, 0.8], [640, 96, 0.9]].forEach(([cx, cy, s]) => {
      g.fillStyle = 'rgba(255,255,255,.92)';
      [[0, 0, 34], [30, -10, 28], [58, 2, 26], [-28, 6, 22]].forEach(([dx, dy, r]) => elip(g, cx + dx * s, cy + dy * s, r * s, r * s * 0.8));
      g.fill();
    });
    // morros e prédios ao longe
    g.fillStyle = '#b7dcc0';
    g.beginPath(); g.moveTo(0, 250); g.quadraticCurveTo(160, 190, 330, 240); g.quadraticCurveTo(520, 180, 700, 236); g.quadraticCurveTo(840, 200, 960, 230); g.lineTo(960, 300); g.lineTo(0, 300); g.fill();
    g.fillStyle = '#c7d6e2';
    [[300, 150, 40], [350, 170, 30], [600, 140, 36], [640, 165, 28], [90, 175, 34]].forEach(([bx, by, bw]) => g.fillRect(bx, by, bw, 120));
    g.fillStyle = 'rgba(255,255,255,.45)';
    [[300, 150, 40], [600, 140, 36]].forEach(([bx, by, bw]) => { for (let yy = by + 10; yy < 250; yy += 16) for (let xx = bx + 6; xx < bx + bw - 6; xx += 12) g.fillRect(xx, yy, 6, 8); });
    // casas
    casa(g, 24, 206, '#f6c87a', '#c4553a', false);
    casa(g, 262, 214, '#a8d8c8', '#c4553a', true);
    casa(g, 500, 206, '#f3a9a0', '#8f5aa8', false);
    casa(g, 738, 200, '#c9c0ef', '#c4553a', true);
    // canos das calhas
    g.fillStyle = '#8c939c'; g.fillRect(228, 246, 7, 150); g.fillRect(506, 246, 7, 150);
    // cerca
    g.fillStyle = '#ffffff';
    g.fillRect(0, 386, W, 6); g.fillRect(0, 404, W, 6);
    for (let x = 4; x < W; x += 16) { g.beginPath(); g.moveTo(x, 418); g.lineTo(x, 380); g.lineTo(x + 5, 374); g.lineTo(x + 10, 380); g.lineTo(x + 10, 418); g.fill(); }
    g.fillStyle = 'rgba(0,0,0,.06)'; for (let x = 4; x < W; x += 16) g.fillRect(x + 8, 380, 2, 38);
    // grama, calçada e rua
    g.fillStyle = '#7cc26a'; g.fillRect(0, 414, W, 34);
    g.fillStyle = '#69b058'; for (let x = 0; x < W; x += 9) g.fillRect(x, 414, 3, 5 + (x * 7) % 6);
    g.fillStyle = '#d9d5cc'; g.fillRect(0, 448, W, 22);
    g.strokeStyle = '#c3beb3'; g.lineWidth = 1.5; for (let x = 0; x < W; x += 40) { g.beginPath(); g.moveTo(x, 448); g.lineTo(x, 470); g.stroke(); }
    g.fillStyle = '#a9a49a'; g.fillRect(0, 470, W, 5);
    g.fillStyle = '#4b5059'; g.fillRect(0, 475, W, 65);
    g.fillStyle = '#f2c230'; for (let x = 10; x < W; x += 70) g.fillRect(x, 527, 38, 4);
    // poste
    g.fillStyle = '#6b7280'; g.fillRect(720, 300, 6, 172); g.fillRect(712, 296, 30, 6);
    elip(g, 742, 304, 8, 5, '#fff7cc');
  }

  // ---------- Focos ----------
  function novosSlots() { return SLOTS_BASE.map((s, i) => ({ ...s, id: i, estado: 'seco', t: 0, cria: 0, brilho: 0 })); }
  const ativo = s => s.estado === 'agua' || s.estado === 'larvas' || s.estado === 'criadouro';
  function encher(s) {
    s.estado = 'agua'; s.t = 0; s.cria = 1;
    for (let i = 0; i < 6; i++) parts.push({ x: s.x + rnd(-14, 14), y: s.y - 6, vx: rnd(-30, 30), vy: rnd(-90, -40), vida: 0.6, t: 0, r: 2.5, cor: '#7cc8f0', gr: 300 });
    if (!tutorialVisto.agua) { tutorialVisto.agua = 1; flutuar('Água parada! Jogue a bomba antes que vire criadouro', s.x, s.y - 60, '#1d4ed8', 3.2); }
  }
  function limpar(s, porBomba) {
    const ganho = ganhar(s.estado === 'agua' ? 60 : s.estado === 'larvas' ? 45 : 35); focosTotal++;
    s.estado = 'limpo'; s.t = 0; s.brilho = 1.2; s.limpoEm = relogio;
    flutuar(FEITO[s.tipo] + ' +' + ganho, s.x, s.y - 50, '#15803d', 1.6);
    for (let i = 0; i < 16; i++) parts.push({ x: s.x, y: s.y - 4, vx: rnd(-120, 120), vy: rnd(-160, -30), vida: 0.8, t: 0, r: rnd(2, 4), cor: i % 2 ? '#ffffff' : '#86efac', gr: 260 });
    if (porBomba) SOM.limpa();
  }

  // ---------- Mosquitos ----------
  function novoMosquito(x, y) {
    if (mosquitos.filter(m => m.estado !== 'morto').length >= 34) return;
    const c = conf();
    mosquitos.push({ x, y, vx: rnd(-40, 40), vy: rnd(-80, -40), estado: 'voa', t: 0, fase: rnd(0, 6.28),
      vel: c.vel * rnd(0.85, 1.15), caca: rnd(0, 2), alvoX: rnd(60, 900), alvoY: rnd(170, 420), troca: rnd(1, 3), gira: 0, a: 1 });
  }
  function matar(m) {
    m.estado = 'morto'; m.t = 0; m.vy = -60; m.vx *= 0.3; const g = ganhar(10); mortosTotal++;
    flutuar('+' + g, m.x, m.y - 12, '#334155', 0.8, 13);
    SOM.mata();
  }

  // ---------- Efeitos ----------
  function flutuar(txt, x, y, cor, vida = 1.2, tam = 15) {
    if (textos.some(t => t.txt === txt && t.t < t.vida * 0.7)) return;
    textos.push({ txt, x: clamp(x, 120, W - 120), y, cor, vida, t: 0, tam });
  }

  // ---------- Fluxo do jogo ----------
  function novoJogo() {
    rodada = arcade ? novaRodada() : null;
    onda = 1; pontos = 0; mortosTotal = 0; focosTotal = 0; tempoJogo = 0;
    slots = novosSlots(); mosquitos = []; fumaca = []; bombas = []; parts = []; textos = [];
    Object.assign(jog, { x: 480, vx: 0, dir: 1, vida: 5, invul: 0, tanque: 100, bloqueado: false, bombas: 3, recarga: 0 });
    tutorialVisto = {}; riscoMax = 0;
    iniciarOnda();
  }
  function iniciarOnda() {
    const c = conf();
    tempoOnda = c.tempo; picadasOnda = 0; chovendo = 3.2; avisoFumaca = 0;
    fila = []; for (let i = 0; i < c.enchentes; i++) fila.push(i === 0 ? 2.6 : i < 3 ? 2.6 + i * 1.4 : 2.6 + 2.8 + (i - 2) * c.intervalo);
    proxEnchente = 0;
    // lixo novo de vizinhos em parte do que já foi recolhido
    if (onda > 1) {
      let voltou = 0;
      slots.forEach(s => { if (s.estado === 'limpo' && VOLTA[s.tipo] && Math.random() < 0.45) { s.estado = 'seco'; voltou++; } });
      if (voltou) flutuar('Lixo novo na rua: cuidar do bairro é trabalho de todos', 480, 140, '#b45309', 3);
    }
    for (let i = 0; i < c.entram; i++) novoMosquito(Math.random() < 0.5 ? -10 : W + 10, rnd(180, 360));
    jog.bombas = 3; jog.tanque = 100; jog.bloqueado = false;
    estado = 'jogando';
    flutuar(arcade ? 'Arcade · semana ' + onda + (onda > 1 ? ' · pontos x' + mult().toFixed(1).replace('.', ',') : '') : 'Semana ' + onda + ' de ' + ONDAS, 480, 200, '#0f172a', 2.2, 26);
    mostrar(null);
  }
  function fimOnda(limpa) {
    let bonus = 0;
    if (limpa) bonus += 100 + Math.round(tempoOnda * 3);
    if (picadasOnda === 0) bonus += 100;
    bonus = bonus ? ganhar(bonus) : 0;
    if (limpa || picadasOnda === 0) SOM.onda();
    jog.vida = Math.min(5, jog.vida + 1);
    chiar(false); jog.borrifa = false;
    if (!arcade && onda >= ONDAS) { fimJogo(true); return; }
    estado = 'entreOndas';
    const d = DICAS[((onda - 1) % 4) + 1];
    const restam = slots.filter(ativo).length;
    mostrar(`
      <div class="jc-cartao">
        <p class="jc-selo">${limpa ? 'Semana limpa!' : 'Fim da semana ' + onda}</p>
        <h3>${limpa ? 'Bairro sem focos' : 'A semana acabou'}</h3>
        <p class="jc-pontos">${pontos.toLocaleString('pt-BR')} pontos${bonus ? ' · bônus +' + bonus : ''}</p>
        ${!limpa && restam ? `<p class="jc-alerta">${restam} ${restam === 1 ? 'foco continua' : 'focos continuam'} na semana que vem.</p>` : ''}
        <div class="jc-dica">${iconeDica(d.icone)}<div><strong>Na vida real: ${d.titulo}</strong><p>${d.texto}</p><small>Fonte: ${d.fonte}</small></div></div>
        ${arcade ? '<p class="jc-resumo" id="jcSalvo" aria-live="polite"></p>' + (window.SerufoConta && window.SerufoConta.htmlJogo && !(window.SerufoDados && window.SerufoDados.usuario() && window.SerufoDados.usuario().apelido) ? window.SerufoConta.htmlJogo() : '') : ''}
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="proxima">Começar a semana ${onda + 1}</button>${arcade ? '<button type="button" class="jc-botao sec" data-acao="encerrar">Encerrar o arcade</button>' : ''}</div>
      </div>`);
    if (arcade) salvarSemana();
  }
  function fimJogo(venceu, motivo) {
    estado = 'fim'; chiar(false); jog.borrifa = false;
    if (!venceu) SOM.perde();
    if (arcade) { fimArcade(motivo); return; }
    const novo = pontos > recorde;
    if (novo) { recorde = pontos; try { localStorage.setItem('patrulha-antidengue-recorde', String(recorde)); } catch (e) {} }
    placarFinal = { venceu, motivo, novo };
    mostrar(`
      <div class="jc-cartao">${window.CartaoDengue ? window.CartaoDengue.botao() : ''}
        <p class="jc-selo">${venceu ? 'Missão cumprida' : 'Fim de jogo'}</p>
        <h3>${venceu ? 'O Jardim Esperança venceu a dengue!' : motivo}</h3>
        <p class="jc-pontos">${pontos.toLocaleString('pt-BR')} pontos${novo ? ' · novo recorde!' : ' · recorde ' + recorde.toLocaleString('pt-BR')}</p>
        <p class="jc-resumo">${focosTotal} focos eliminados · ${mortosTotal} mosquitos derrubados · semana ${onda} de ${ONDAS}</p>
        <div class="jc-dica">${iconeDica('fumaca')}<div><strong>Na vida real: fumacê é reforço, não solução</strong>
          <p>O fumacê só atinge os mosquitos adultos que estão voando na hora da aplicação e fica no ar cerca de 30 minutos. Por isso é usado em surtos. O que resolve é acabar com os criadouros: 10 minutos por semana na sua casa.</p>
          <small>A bomba de larvicida é coisa de jogo. Na vida real, quem aplica larvicida são os agentes de saúde; em casa, o certo é eliminar o recipiente. Fonte: Agência Gov e Fiocruz.</small></div></div>
        <button type="button" class="jc-botao" data-acao="jogar">Jogar de novo</button>
      </div>`);
  }

  // ---------- Arcade: fim de jogo e mural ----------
  let resultadoArcade = null, ultimaPosicao = null;
  function fimArcade(motivo) {
    const novo = pontos > recordeArcade;
    if (novo) { recordeArcade = pontos; try { localStorage.setItem('patrulha-antidengue-recorde-arcade', String(recordeArcade)); } catch (e) {} }
    placarFinal = { venceu: false, motivo, novo };
    resultadoArcade = { jogo: MURAL_JOGO, semana: onda, pontos, duracao: Math.round(tempoJogo), focos: focosTotal, mosquitos: mortosTotal, versao: 'v1-arcade-1', rodada };
    const temMural = !!window.SerufoDados;
    mostrar(`
      <div class="jc-cartao">${window.CartaoDengue ? window.CartaoDengue.botao() : ''}
        <p class="jc-selo">Fim do arcade</p>
        <h3>Você chegou à semana ${onda}!</h3>
        <p class="jc-resumo">${motivo}</p>
        <p class="jc-pontos">${pontos.toLocaleString('pt-BR')} pontos${novo ? ' · novo recorde!' : ' · recorde ' + recordeArcade.toLocaleString('pt-BR')}</p>
        <p class="jc-resumo">${focosTotal} focos eliminados · ${mortosTotal} mosquitos derrubados</p>
        ${temMural ? '<p class="jc-resumo" id="jcMural" aria-live="polite"></p>' : ''}
        ${window.SerufoConta && SerufoConta.htmlJogo ? SerufoConta.htmlJogo() : ''}
        <div class="jc-botoes">${temMural ? '<button type="button" class="jc-botao" data-acao="mural">Gravar no mural</button>' : ''}
        <button type="button" class="jc-botao ${temMural ? 'sec' : ''}" data-acao="jogar">Jogar de novo</button></div>
      </div>`);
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
        if (res && res.no_mural && window.SerufoMural && SerufoMural.compartilhar && b) {
          ultimaPosicao = { jogo: MURAL_JOGO, nome: 'Patrulha Antidengue', posicao: res.posicao, semana: r.semana, pontos: r.pontos, url: 'https://serufo.github.io/praticas/patrulha-antidengue.html#mural' };
          b.insertAdjacentHTML('afterend', '<button type="button" class="jc-botao" data-acao="compartilhar-mural"><i class="fas fa-share-nodes" aria-hidden="true"></i> Compartilhar minha posição</button>');
        }
        if (window.SerufoMural) window.SerufoMural.atualizar();
        if (window.gtag) gtag('event', 'mural_arcade', { semana: r.semana });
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
    const u = window.SerufoDados.usuario(); if (!u || !u.apelido) return;
    delete r.em;
    window.SerufoDados.registrarPartida(r).then(res => {
      try { localStorage.removeItem(PENDENTE); } catch (e) {}
      const el = document.getElementById('muralAviso');
      if (el) { el.hidden = false; el.textContent = res && res.no_mural ? 'Sua semana ' + r.semana + ' foi gravada: ' + res.posicao + 'º lugar no mural.' : 'Sua partida foi gravada, mas não entrou no mural.'; }
      if (window.SerufoMural) window.SerufoMural.atualizar();
    }).catch(() => {});
  });

  // ---------- Telas sobre o jogo ----------
  let passoHistoria = 0, placarFinal = null;
  function dadosPlacar() {
    const p = placarFinal || {}, n = pontos.toLocaleString('pt-BR'), link = 'https://serufo.github.io/praticas/patrulha-antidengue.html';
    return { tipo: 'placar', venceu: !!p.venceu, recorde: !!p.novo, jogo: 'PATRULHA ANTIDENGUE', url: 'serufo.github.io/praticas/patrulha-antidengue.html', link,
      selo: p.venceu ? 'MISSÃO CUMPRIDA' : arcade ? 'MODO ARCADE' : 'MEU PLACAR', titulo: p.venceu ? 'Bairro livre da dengue!' : 'Cheguei à semana ' + onda + (arcade ? ' no arcade!' : '!'),
      subtitulo: p.venceu ? 'Venci as ' + ONDAS + ' semanas contra o mosquito da dengue' + (p.novo ? ' e bati meu recorde.' : '.') : 'Fiz ' + n + ' pontos' + (p.novo ? ', meu novo recorde.' : '.') + ' Você chega mais longe?',
      numeros: [[n, 'pontos'], [focosTotal, 'focos'], [mortosTotal, 'mosquitos']], semana: onda, nivel: arcade ? 'Arcade · semana ' + onda : 'Semana ' + onda + ' de ' + ONDAS,
      fato: 'O fumacê só pega o mosquito que voa na hora. O que resolve é a ronda de 10 minutos por semana em casa.',
      texto: (p.venceu ? 'Livrei o bairro da dengue' : 'Fiz ' + n + ' pontos') + ' no Patrulha Antidengue, o jogo contra o mosquito da dengue. Consegue me superar? Jogue grátis: ' + link,
      arquivo: 'patrulha-antidengue-placar.png' };
  }
  function mostrar(html) {
    if (!html) { camada.innerHTML = ''; camada.classList.remove('ativa'); return; }
    camada.innerHTML = html; camada.classList.add('ativa');
    const b = camada.querySelector('button'); if (b) b.focus({ preventScroll: true });
  }
  function telaInicio() {
    estado = 'inicio';
    mostrar(`
      <div class="jc-cartao jc-inicio">
        <p class="jc-selo">Jogo educativo · 5 semanas</p>
        <h3>Patrulha Antidengue</h3>
        <p>Acabe com os focos de água parada antes que virem mosquitos.</p>
        <p class="jc-teclas">Teclado: ← → andar · Espaço fumacê · ↑ bomba · P pausa</p>
        ${recorde ? `<p class="jc-resumo">Seu recorde: ${recorde.toLocaleString('pt-BR')} pontos</p>` : ''}
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="historia">Começar</button>
        <button type="button" class="jc-botao sec" data-acao="pular">Pular a história</button></div>
        <div class="jc-arcade"><p><strong>Modo arcade:</strong> semanas sem fim, cada uma um pouco mais difícil. Quem for mais longe entra no mural.${recordeArcade ? ' Seu recorde: ' + recordeArcade.toLocaleString('pt-BR') + ' pontos.' : ''}</p>
        <button type="button" class="jc-botao jc-botao-arcade" data-acao="arcade"><i class="fas fa-infinity" aria-hidden="true"></i> Jogar o arcade</button>
        ${window.SerufoConta && SerufoConta.htmlJogo ? SerufoConta.htmlJogo() : ''}</div>
      </div>`);
  }
  function telaHistoria() {
    estado = 'historia';
    const h = HISTORIA[passoHistoria], ult = passoHistoria === HISTORIA.length - 1;
    mostrar(`
      <div class="jc-cartao jc-historia">
        <p class="jc-selo">${passoHistoria + 1} de ${HISTORIA.length}</p>
        <h3>${h.titulo}</h3><p>${h.texto}</p>
        <div class="jc-botoes"><button type="button" class="jc-botao" data-acao="${ult ? 'jogar' : 'avancar'}">${ult ? 'Jogar' : 'Continuar'}</button>
        ${ult ? '' : '<button type="button" class="jc-botao sec" data-acao="pular">Pular</button>'}</div>
      </div>`);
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
    iniciarAudio();
    const a = b.dataset.acao;
    if (a === 'historia') { arcade = false; passoHistoria = 0; telaHistoria(); }
    else if (a === 'arcade') { arcade = true; novoJogo(); }
    else if (a === 'mural') { gravarNoMural(); return; }
    else if (a === 'compartilhar-mural') { if (ultimaPosicao && window.SerufoMural) SerufoMural.compartilhar(ultimaPosicao); return; }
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
    // pequenos desenhos em SVG para as dicas
    const svg = {
      pneu: '<ellipse cx="32" cy="38" rx="24" ry="10" fill="#222"/><ellipse cx="32" cy="32" rx="24" ry="10" fill="#333"/><ellipse cx="32" cy="32" rx="12" ry="4.5" fill="#7cc8f0"/><path d="M8 32v6M56 32v6" stroke="#222" stroke-width="2"/>',
      vaso: '<ellipse cx="32" cy="50" rx="22" ry="5" fill="#d6b48a"/><path d="M18 22h28l-4 26H22z" fill="#c8693a"/><path d="M32 22c-6-12-14-8-16-14 8 0 14 4 16 12 2-8 8-12 16-12-2 6-10 2-16 14z" fill="#3f9b4b"/>',
      caixa: '<rect x="12" y="20" width="40" height="34" rx="4" fill="#2f7fd1"/><ellipse cx="32" cy="20" rx="20" ry="6" fill="#1f5fa8"/><ellipse cx="32" cy="17" rx="22" ry="6" fill="#174a85"/>',
      lata: '<rect x="18" y="22" width="28" height="32" rx="3" fill="#15803d"/><rect x="14" y="16" width="36" height="8" rx="2" fill="#166534"/><path d="M26 30v18M32 30v18M38 30v18" stroke="#fff" stroke-width="2" opacity=".6"/>',
      fumaca: '<circle cx="22" cy="36" r="12" fill="#cbd5e1"/><circle cx="36" cy="28" r="14" fill="#e2e8f0"/><circle cx="46" cy="40" r="10" fill="#cbd5e1"/><path d="M10 52h44" stroke="#64748b" stroke-width="3" stroke-linecap="round"/>'
    }[tipo] || '';
    return `<svg class="jc-icone" viewBox="0 0 64 64" aria-hidden="true">${svg}</svg>`;
  }

  // ---------- Atualização ----------
  function atualizar(dt) {
    relogio += dt;
    // efeitos sempre andam
    for (const p of parts) { p.t += dt; p.vy += (p.gr || 0) * dt; p.x += p.vx * dt; p.y += p.vy * dt; }
    parts = parts.filter(p => p.t < p.vida);
    for (const t of textos) t.t += dt;
    textos = textos.filter(t => t.t < t.vida);
    if (abalo > 0) abalo = Math.max(0, abalo - dt * 3);
    atualizarChuva(dt);
    if (estado !== 'jogando') {
      jog.vx = 0;
      if ((estado === 'inicio' || estado === 'historia') && !reduzMov)
        for (const m of mosquitos) { m.fase += dt * 9; m.x += Math.sin(m.fase * 0.2) * 70 * dt; m.y += Math.cos(m.fase * 0.27) * 48 * dt; }
      return;
    }

    const c = conf();
    tempoOnda -= dt; tempoJogo += dt;
    // enchentes programadas
    while (proxEnchente < fila.length && c.tempo - tempoOnda >= fila[proxEnchente]) {
      let livres = slots.filter(s => s.estado === 'seco' && s.onda <= onda);
      // Arcade: com tudo limpo, a chuva volta a encher o que foi limpo há algum tempo (nada de esperar o dia acabar)
      if (!livres.length && arcade) {
        livres = slots.filter(s => s.estado === 'limpo' && relogio - (s.limpoEm || 0) > 8);
        if (livres.length) flutuar('A chuva voltou a encher a rua!', 480, 140, '#1d4ed8', 2.4);
      }
      if (livres.length) encher(livres[Math.floor(Math.random() * livres.length)]);
      if (proxEnchente > 2 && proxEnchente % 4 === 0) chovendo = 2;
      proxEnchente++;
    }

    // Arcade: com a rua limpa entre uma chuva e outra, chegam mosquitos de quintais vizinhos
    const voando = mosquitos.filter(m => m.estado !== 'morto').length;
    if (arcade && onda > 3 && proxEnchente < fila.length && !slots.some(ativo) && voando < 1 + Math.floor(onda / 8)) {
      visita -= dt;
      if (visita <= 0) {
        novoMosquito(Math.random() < 0.5 ? -10 : W + 10, rnd(200, 300));
        visita = Math.max(3, 6 - 0.1 * (onda - 1));
        if (!tutorialVisto.vizinho) { tutorialVisto.vizinho = 1; flutuar('Mosquitos chegando dos quintais vizinhos!', 480, 170, '#b45309', 2.6); }
      }
    } else visita = Math.min(visita, 2);

    // jogador
    const mover = (teclas.dir ? 1 : 0) - (teclas.esq ? 1 : 0);
    jog.vx = mover * 270;
    if (mover) { jog.dir = mover; jog.passo += dt * 11; } else jog.passo *= 0.8;
    jog.x = clamp(jog.x + jog.vx * dt, 34, W - 34);
    jog.invul = Math.max(0, jog.invul - dt);
    jog.lanca = Math.max(0, jog.lanca - dt);
    // fumacê
    const quer = teclas.fumaca && !jog.bloqueado;
    jog.borrifa = quer && jog.tanque > 0;
    if (jog.borrifa) {
      jog.tanque = Math.max(0, jog.tanque - 30 * dt); jog.semUso = 0;
      if (jog.tanque <= 0) { jog.bloqueado = true; flutuar('Tanque vazio! Espere recarregar', jog.x, CHAO - 150, '#b91c1c', 1.4); }
      jog.emitir -= dt;
      while (jog.emitir <= 0) {
        jog.emitir += 0.028;
        fumaca.push({ x: jog.x + jog.dir * 38, y: CHAO - 68 + rnd(-6, 6), vx: jog.dir * rnd(140, 360) + jog.vx * 0.4, vy: rnd(-130, 15), t: 0, vida: rnd(1.1, 1.5), r: 12 });
      }
    } else {
      jog.semUso += dt;
      if (jog.semUso > 0.35) jog.tanque = Math.min(100, jog.tanque + 22 * dt);
      if (jog.bloqueado && jog.tanque >= 30) jog.bloqueado = false;
    }
    chiar(jog.borrifa);
    for (const f of fumaca) {
      f.t += dt; const k = Math.exp(-2.4 * dt); f.vx *= k; f.vy = f.vy * k - 14 * dt;
      f.x += f.vx * dt; f.y += f.vy * dt; f.r = 12 + f.t * 52;
    }
    fumaca = fumaca.filter(f => f.t < f.vida);
    // fumaça encostando em foco: lição
    avisoFumaca -= dt;
    if (avisoFumaca <= 0) {
      for (const f of fumaca) {
        if (f.t > 0.9) continue;
        const s = slots.find(s => ativo(s) && dist(f.x, f.y, s.x, s.y) < f.r);
        if (s) { flutuar('A fumaça não mata larvas: use a bomba!', s.x, s.y - 70, '#b45309', 2.2); avisoFumaca = 7; break; }
      }
    }
    // bombas
    if (jog.bombas < 3) { jog.recarga += dt; if (jog.recarga >= 4.5) { jog.recarga = 0; jog.bombas++; } }
    for (const b of bombas) {
      b.t += dt; const k = Math.min(1, b.t / b.dur);
      b.x = b.x0 + (b.x1 - b.x0) * k; b.y = b.y0 + (b.y1 - b.y0) * k - b.alt * 4 * k * (1 - k); b.giro += dt * 12;
      if (k >= 1) { b.fim = true; explodir(b); }
    }
    bombas = bombas.filter(b => !b.fim);

    // focos
    let criadouros = 0, larvas = 0;
    for (const s of slots) {
      if (s.brilho > 0) s.brilho -= dt;
      if (!ativo(s)) continue;
      s.t += dt;
      if (s.estado === 'agua' && s.t >= c.estagio) {
        s.estado = 'larvas'; s.t = 0;
        if (!tutorialVisto.larvas) { tutorialVisto.larvas = 1; flutuar('Os ovos viraram larvas!', s.x, s.y - 60, '#b45309', 2.4); }
      } else if (s.estado === 'larvas' && s.t >= c.estagio) {
        s.estado = 'criadouro'; s.t = 0; s.cria = 0.6; SOM.alerta();
        flutuar(tutorialVisto.cria ? 'Mosquitos!' : 'Criadouro: nasceram mosquitos!', s.x, s.y - 60, '#b91c1c', 2);
        tutorialVisto.cria = 1;
      }
      if (s.estado === 'criadouro') {
        criadouros++; s.cria -= dt;
        if (s.cria <= 0) { s.cria = c.cria * rnd(0.85, 1.2); novoMosquito(s.x + rnd(-10, 10), s.y - 10); }
      } else if (s.estado === 'larvas') larvas++;
    }

    // mosquitos
    const cabX = jog.x, cabY = CHAO - 72;
    let vivos = 0;
    for (const m of mosquitos) {
      m.t += dt; m.fase += dt * 9;
      if (m.estado === 'morto') {
        m.vy += 520 * dt; m.x += m.vx * dt; m.y += m.vy * dt; m.gira += dt * 9;
        if (m.y > CHAO + 2) { m.y = CHAO + 2; m.vy = 0; m.vx = 0; }
        if (m.t > 1.3) m.a = Math.max(0, m.a - dt * 2);
        continue;
      }
      vivos++;
      let ax, ay;
      if (m.estado === 'foge') {
        ax = m.x + (m.x > cabX ? 200 : -200); ay = 150;
        if (m.t > 1.6) { m.estado = 'voa'; m.t = 0; }
      } else {
        m.caca -= dt;
        if (m.caca < -rnd(2.5, 4.5)) m.caca = rnd(3, 6) + onda * 0.5;
        if (m.caca > 0) { ax = cabX + Math.sin(m.fase * 0.23) * 46; ay = cabY + Math.cos(m.fase * 0.31) * 30; }
        else {
          m.troca -= dt; if (m.troca <= 0) { m.troca = rnd(1, 3); m.alvoX = rnd(60, 900); m.alvoY = rnd(170, 420); }
          ax = m.alvoX; ay = m.alvoY;
        }
      }
      const dx = ax - m.x, dy = ay - m.y, dd = Math.hypot(dx, dy) || 1;
      m.vx += (dx / dd * m.vel * 2.4 + rnd(-90, 90)) * dt;
      m.vy += (dy / dd * m.vel * 2.4 + rnd(-90, 90)) * dt;
      const sp = Math.hypot(m.vx, m.vy), lim = m.estado === 'foge' ? m.vel * 1.6 : m.vel;
      if (sp > lim) { m.vx *= lim / sp; m.vy *= lim / sp; }
      m.x = clamp(m.x + m.vx * dt, -20, W + 20); m.y = clamp(m.y + m.vy * dt, 110, CHAO - 12);
      // picada
      if (m.estado === 'voa' && jog.invul <= 0 && Math.abs(m.x - jog.x) < 24 && m.y > CHAO - 110 && m.y < CHAO - 20) {
        jog.vida--; jog.invul = 1.3; picadasOnda++; m.estado = 'foge'; m.t = 0; abalo = 1;
        SOM.pica(); flutuar('Picada! -1', jog.x, CHAO - 135, '#b91c1c', 1.1, 17);
        if (jog.vida <= 0) { fimJogo(false, 'O agente levou picadas demais'); return; }
      }
      // fumaça
      for (const f of fumaca) {
        if (f.t < 1.15 && dist(m.x, m.y, f.x, f.y) < f.r * 0.92) { matar(m); break; }
      }
    }
    mosquitos = mosquitos.filter(m => m.a > 0);

    // risco do bairro
    risco = clamp(vivos * 3.2 + criadouros * 11 + larvas * 3, 0, 100);
    riscoMax = Math.max(riscoMax, risco);
    if (risco >= 100) { fimJogo(false, 'O bairro foi tomado pelo mosquito'); return; }

    // fim da semana
    const semFocos = !slots.some(ativo) && vivos === 0 && proxEnchente >= fila.length && bombas.length === 0;
    if (semFocos) { fimOnda(true); return; }
    if (tempoOnda <= 0) { tempoOnda = 0; fimOnda(false); }
  }

  function lancar() {
    if (estado !== 'jogando') return;
    if (jog.bombas <= 0) { flutuar('Sem bombas: espere recarregar', jog.x, CHAO - 150, '#b91c1c', 1); SOM.erra(); return; }
    jog.bombas--; jog.recarga = jog.bombas < 3 ? jog.recarga : 0; jog.lanca = 0.35;
    // alvo: foco ativo ao alcance, de preferência à frente e mais adiantado no ciclo
    const ALC = 430, peso = { criadouro: 0, larvas: 60, agua: 120 };
    let alvo = null, melhor = 1e9;
    for (const s of slots) {
      if (!ativo(s) || bombas.some(b => b.alvo === s)) continue;
      const dx = s.x - jog.x;
      if (Math.abs(dx) > ALC) continue;
      const v = Math.abs(dx) + (dx * jog.dir < -20 ? 260 : 0) + peso[s.estado];
      if (v < melhor) { melhor = v; alvo = s; }
    }
    const x0 = jog.x + jog.dir * 20, y0 = CHAO - 92;
    let x1, y1;
    if (alvo) { x1 = alvo.x; y1 = alvo.y - 4; jog.dir = alvo.x >= jog.x ? 1 : -1; }
    else { x1 = clamp(jog.x + jog.dir * 230, 20, W - 20); y1 = 440; }
    const d = Math.hypot(x1 - x0, y1 - y0);
    bombas.push({ x: x0, y: y0, x0, y0, x1, y1, t: 0, dur: 0.5 + d / 1300, alt: 70 + d * 0.22 + Math.max(0, y0 - y1) * 0.3, giro: 0, alvo });
    SOM.joga();
  }
  function explodir(b) {
    abalo = Math.max(abalo, 0.5);
    for (let i = 0; i < 26; i++) {
      const a = rnd(0, Math.PI * 2), v = rnd(60, 220);
      parts.push({ x: b.x1, y: b.y1, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 60, vida: rnd(0.5, 0.9), t: 0, r: rnd(3, 7), cor: i % 3 ? 'rgba(125,200,240,.9)' : 'rgba(255,255,255,.95)', gr: 140 });
    }
    parts.push({ anel: true, x: b.x1, y: b.y1, vx: 0, vy: 0, vida: 0.45, t: 0, r: 70 });
    for (const m of mosquitos) if (m.estado !== 'morto' && dist(m.x, m.y, b.x1, b.y1) < 80) matar(m);
    const s = slots.find(s => ativo(s) && dist(s.x, s.y, b.x1, b.y1 + 4) < 48);
    if (s) limpar(s, true);
    else { SOM.erra(); if (b.alvo === null) flutuar('Nenhum foco ao alcance', b.x1, b.y1 - 40, '#64748b', 1); }
  }

  function atualizarChuva(dt) {
    if (chovendo > 0) {
      chovendo -= dt;
      for (let i = 0; i < 9; i++) chuva.push({ x: rnd(-40, W), y: rnd(-40, 0), v: rnd(620, 820) });
    }
    for (const g of chuva) { g.y += g.v * dt; g.x += g.v * 0.18 * dt; }
    chuva = chuva.filter(g => g.y < CHAO + 20);
  }

  // ---------- Desenho do que muda ----------
  function agua(g, x, y, rx, ry, s) {
    const cor = s.estado === 'criadouro' ? '#4f9e8f' : '#58b6ea';
    elip(g, x, y, rx, ry, cor);
    g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = 1.2;
    const o = Math.sin(relogio * 3 + s.id) * rx * 0.3;
    g.beginPath(); g.moveTo(x - rx * 0.5 + o, y - ry * 0.2); g.lineTo(x - rx * 0.1 + o, y - ry * 0.2); g.stroke();
    if (s.estado === 'larvas' || s.estado === 'criadouro') {
      g.strokeStyle = '#1f2937'; g.lineWidth = 1.2;
      for (let i = 0; i < 3; i++) {
        const lx = x + (i - 1) * rx * 0.45, ly = y + Math.sin(relogio * 7 + i * 2) * ry * 0.3;
        g.beginPath(); g.moveTo(lx, ly - 2); g.quadraticCurveTo(lx + 2 * Math.sin(relogio * 12 + i), ly, lx, ly + 2); g.stroke();
      }
    }
  }
  function selo(g, x, y) { // limpo de vez: plaquinha verde
    g.fillStyle = '#8b6b4a'; g.fillRect(x - 1.5, y - 24, 3, 24);
    elip(g, x, y - 30, 10, 10, '#16a34a');
    g.strokeStyle = '#fff'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x - 4.5, y - 30); g.lineTo(x - 1, y - 26); g.lineTo(x + 5, y - 34); g.stroke();
  }
  function desenharSlot(g, s) {
    if (s.onda > onda && s.estado === 'seco' && estado !== 'inicio' && estado !== 'historia') return;
    const { x, y } = s, at = ativo(s), lp = s.estado === 'limpo';
    g.save();
    if (s.brilho > 0) { g.shadowColor = 'rgba(134,239,172,.9)'; g.shadowBlur = 18 * s.brilho; }
    switch (s.tipo) {
      case 'pneu':
        if (lp) { selo(g, x, y + 10); break; }
        elip(g, x, y + 9, 27, 10, '#1f1f22'); g.fillStyle = '#1f1f22'; g.fillRect(x - 27, y, 54, 9);
        elip(g, x, y, 27, 10, '#33343a'); elip(g, x, y, 14, 4.8, '#151518');
        g.strokeStyle = '#4a4b52'; g.lineWidth = 1; for (let i = -20; i <= 20; i += 8) { g.beginPath(); g.moveTo(x + i, y + 2); g.lineTo(x + i, y + 12); g.stroke(); }
        if (at) agua(g, x, y + 0.5, 12, 4, s);
        break;
      case 'balde':
        if (lp) { // de boca para baixo
          g.fillStyle = '#e04848'; g.beginPath(); g.moveTo(x - 18, y + 12); g.lineTo(x + 18, y + 12); g.lineTo(x + 13, y - 14); g.lineTo(x - 13, y - 14); g.fill();
          g.fillStyle = '#b93434'; g.fillRect(x - 13, y - 16, 26, 4); break;
        }
        g.fillStyle = '#e04848'; g.beginPath(); g.moveTo(x - 18, y); g.lineTo(x + 18, y); g.lineTo(x + 13, y + 14); g.lineTo(x - 13, y + 14); g.fill();
        g.strokeStyle = '#999'; g.lineWidth = 1.5; g.beginPath(); g.arc(x, y, 17, Math.PI, 0); g.stroke();
        elip(g, x, y, 18, 4.5, '#b93434');
        if (at) agua(g, x, y + 0.5, 15, 3.5, s);
        break;
      case 'garrafa':
        g.save(); if (lp) { g.translate(x, y + 12); g.rotate(Math.PI); g.translate(-x, -(y + 12)); }
        g.fillStyle = 'rgba(70,160,100,.9)'; retR(g, x - 11, y + 8, 22, 26, 5); g.fill();
        g.beginPath(); g.moveTo(x - 11, y + 12); g.lineTo(x - 5, y + 2); g.lineTo(x + 5, y + 2); g.lineTo(x + 11, y + 12); g.fill();
        g.fillRect(x - 5, y - 6, 10, 9); g.fillStyle = 'rgba(255,255,255,.45)'; g.fillRect(x - 7, y + 12, 3, 18);
        g.restore();
        if (!lp && at) agua(g, x, y - 5, 4, 1.8, s);
        break;
      case 'vaso':
        elip(g, x, y + 2, 24, 6, lp ? '#d9bf8c' : '#c4703f');
        if (lp) { elip(g, x, y, 21, 4.5, '#e8d3a2'); g.fillStyle = 'rgba(0,0,0,.08)'; for (let i = -14; i < 16; i += 5) g.fillRect(x + i, y - 1, 1.5, 1.5); }
        else if (at) agua(g, x, y, 20, 4, s); else elip(g, x, y, 20, 4, '#a85a30');
        g.fillStyle = '#c8693a'; g.beginPath(); g.moveTo(x - 15, y - 28); g.lineTo(x + 15, y - 28); g.lineTo(x + 11, y - 2); g.lineTo(x - 11, y - 2); g.fill();
        g.fillStyle = '#b55d31'; g.fillRect(x - 16, y - 31, 32, 5);
        g.fillStyle = '#3f9b4b';
        [[-10, -50, -0.5], [0, -56, 0], [10, -50, 0.5], [-4, -44, -0.2], [6, -44, 0.3]].forEach(([dx, dy, r]) => {
          g.save(); g.translate(x + dx * 0.6, y - 30); g.rotate(r); elip(g, 0, (dy + 30) * 0.55, 5, 13); g.fill(); g.restore();
        });
        break;
      case 'calha':
        g.fillStyle = '#9aa1aa'; retR(g, x - 26, y - 6, 52, 11, 4); g.fill();
        g.fillStyle = '#7d848d'; g.fillRect(x - 26, y + 3, 52, 2);
        if (at) {
          agua(g, x, y - 5, 22, 2.6, s);
          [[-16, '#8a6a3a'], [-4, '#6b8e3a'], [9, '#9a7a3a'], [18, '#5f8b37']].forEach(([dx, c]) => { g.fillStyle = c; elip(g, x + dx, y - 6, 7, 3); g.fill(); });
        } else if (!lp) {
          [[-12, '#8a6a3a'], [14, '#6b8e3a']].forEach(([dx, c]) => { g.fillStyle = c; elip(g, x + dx, y - 6, 6, 2.5); g.fill(); });
        }
        break;
      case 'caixa':
        g.fillStyle = '#2f7fd1'; g.fillRect(x - 32, y, 64, 46); elip(g, x, y + 46, 32, 8, '#2a72bd');
        g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(x - 24, y + 4, 6, 40);
        elip(g, x, y, 32, 8, '#2470c0');
        if (lp) { elip(g, x, y - 3, 34, 9, '#174a85'); elip(g, x, y - 6, 10, 3, '#123b6b'); }
        else {
          if (at) agua(g, x, y, 27, 6, s); else elip(g, x, y, 27, 6, '#1d5ea3');
          g.save(); g.translate(x + 52, y + 40); g.rotate(0.25); elip(g, 0, 0, 22, 5, '#2a5f9e'); g.restore();
        }
        break;
      case 'lona':
        if (lp) {
          g.fillStyle = '#8a8f99'; g.fillRect(x - 38, y - 18, 76, 24);
          g.fillStyle = '#3b82c4'; g.beginPath(); g.moveTo(x - 42, y + 8); g.lineTo(x - 40, y - 20); g.lineTo(x + 40, y - 20); g.lineTo(x + 42, y + 8); g.fill();
          g.strokeStyle = '#d4b483'; g.lineWidth = 1.5; [-42, 42].forEach(dx => { g.beginPath(); g.moveTo(x + dx * 0.95, y - 18); g.lineTo(x + dx * 1.15, y + 10); g.stroke(); });
          break;
        }
        g.fillStyle = '#8a8f99'; g.fillRect(x - 36, y - 6, 72, 14);
        g.fillStyle = '#3b82c4'; g.beginPath(); g.moveTo(x - 42, y + 10); g.lineTo(x - 40, y - 14); g.quadraticCurveTo(x, y + 10, x + 40, y - 14); g.lineTo(x + 42, y + 10); g.fill();
        if (at) agua(g, x, y - 2, 20, 4, s);
        break;
      case 'lata':
        if (lp) { // lixeira fechada
          g.fillStyle = '#15803d'; retR(g, x - 15, y - 26, 30, 38, 3); g.fill();
          g.fillStyle = '#166534'; retR(g, x - 18, y - 31, 36, 7, 2); g.fill();
          g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 1.5; [-6, 0, 6].forEach(d => { g.beginPath(); g.moveTo(x + d, y - 20); g.lineTo(x + d, y + 6); g.stroke(); });
          break;
        }
        g.fillStyle = '#b8bcc4'; g.fillRect(x - 10, y, 20, 14); elip(g, x, y, 10, 3.5, '#8c919a');
        g.fillStyle = '#d24b3a'; g.fillRect(x - 10, y + 4, 20, 5);
        g.save(); g.translate(x + 24, y + 10); g.rotate(-1.4); g.fillStyle = '#b8bcc4'; g.fillRect(-7, -5, 14, 12); g.restore();
        if (at) agua(g, x, y, 8, 2.6, s);
        break;
    }
    g.restore();
    if (at) marcador(g, s);
  }
  function marcador(g, s) {
    const c = conf(), alto = s.y < 300;
    const mx = s.x, my = s.y - (alto ? 34 : 58) + Math.sin(relogio * 4 + s.id) * 2.5;
    const cor = s.estado === 'agua' ? '#2563eb' : s.estado === 'larvas' ? '#d97706' : '#dc2626';
    const pulso = s.estado === 'criadouro' ? 1 + Math.sin(relogio * 10) * 0.12 : 1;
    g.save(); g.translate(mx, my); g.scale(pulso, pulso);
    elip(g, 0, 0, 13, 13, cor);
    g.strokeStyle = '#fff'; g.lineWidth = 2; g.fillStyle = '#fff';
    if (s.estado === 'agua') { g.beginPath(); g.moveTo(0, -7); g.quadraticCurveTo(7, 2, 0, 7); g.quadraticCurveTo(-7, 2, 0, -7); g.fill(); }
    else if (s.estado === 'larvas') { g.beginPath(); g.moveTo(-6, -2); g.quadraticCurveTo(-3, -7, 0, -2); g.quadraticCurveTo(3, 3, 6, -2); g.stroke(); g.beginPath(); g.moveTo(-6, 4); g.quadraticCurveTo(-3, -1, 0, 4); g.quadraticCurveTo(3, 9, 6, 4); g.stroke(); }
    else { g.font = 'bold 16px Inter, system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('!', 0, 1); }
    g.restore();
    if (s.estado !== 'criadouro') {
      const k = s.t / c.estagio;
      g.strokeStyle = cor; g.lineWidth = 3; g.beginPath(); g.arc(mx, my, 17, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * k); g.stroke();
    }
  }

  function desenharMosquito(g, m) {
    g.save(); g.globalAlpha = m.a; g.translate(m.x, m.y);
    const lado = m.vx >= 0 ? 1 : -1; g.scale(lado * 1.45, 1.45);
    if (m.estado === 'morto') g.rotate(m.gira);
    // pernas listradas
    g.lineWidth = 1;
    for (let i = 0; i < 3; i++) {
      const bx = -1 + i * 2.2;
      g.strokeStyle = '#111'; g.beginPath(); g.moveTo(bx, 2); g.lineTo(bx - 3 + i * 2, 8); g.lineTo(bx - 5 + i * 3, 13); g.stroke();
      g.fillStyle = '#fff'; g.fillRect(bx - 4 + i * 2.5, 9.5, 1.3, 1.3);
    }
    // asas
    const bate = m.estado === 'morto' ? 0.2 : Math.sin(m.fase * 6) * 0.9;
    g.fillStyle = 'rgba(210,228,250,.65)';
    g.save(); g.rotate(-0.6 + bate * 0.5); elip(g, -2, -7, 3.5, 8); g.fill(); g.restore();
    g.save(); g.rotate(-0.2 - bate * 0.4); elip(g, 1, -7, 3, 7); g.fill(); g.restore();
    // abdome com listras brancas
    g.save(); g.rotate(0.35); elip(g, -7, 1, 7, 2.8, '#1d1d22');
    g.fillStyle = '#f5f5f5'; [-10, -7, -4].forEach(xx => g.fillRect(xx, -1.6, 1, 3.4)); g.restore();
    // tórax com a "lira" branca, cabeça e probóscide
    elip(g, 1, -1, 3.6, 3.2, '#26262c');
    g.fillStyle = '#fff'; g.fillRect(0, -3, 0.9, 3.5); g.fillRect(2, -3, 0.9, 3.5);
    elip(g, 5, 0, 2.1, 2.1, '#1d1d22');
    g.strokeStyle = '#1d1d22'; g.lineWidth = 0.9; g.beginPath(); g.moveTo(6.5, 0.5); g.lineTo(11, 3); g.stroke();
    if (m.estado === 'morto') { g.strokeStyle = '#fff'; g.lineWidth = 0.7; g.beginPath(); g.moveTo(4, -1.5); g.lineTo(6, 0.5); g.moveTo(6, -1.5); g.lineTo(4, 0.5); g.stroke(); }
    g.restore();
  }

  function desenharJogador(g) {
    const { x, dir } = jog;
    g.save();
    if (jog.invul > 0 && Math.floor(jog.invul * 12) % 2 === 0) g.globalAlpha = 0.45;
    elip(g, x, CHAO + 2, 30, 6, 'rgba(0,0,0,.25)');
    g.translate(x, CHAO); g.scale(dir, 1);
    const sw = Math.sin(jog.passo) * (Math.abs(jog.vx) > 0 ? 0.45 : 0);
    // pernas
    const perna = (ang, cor) => {
      g.save(); g.translate(0, -44); g.rotate(ang);
      g.fillStyle = cor; retR(g, -6, 0, 12, 42, 4); g.fill();
      g.fillStyle = '#111'; retR(g, -7, 38, 20, 8, 3); g.fill(); g.restore();
    };
    perna(-sw, '#26324a'); perna(sw, '#2f3d58');
    // tanque nas costas
    g.fillStyle = '#e8b422'; retR(g, -36, -94, 20, 40, 6); g.fill();
    g.fillStyle = '#c99812'; g.fillRect(-36, -78, 20, 4);
    g.fillStyle = '#555'; g.fillRect(-30, -100, 8, 7);
    // mangueira
    g.strokeStyle = '#3a3a3a'; g.lineWidth = 3; g.beginPath(); g.moveTo(-26, -58); g.quadraticCurveTo(-6, -40, 18, -62); g.stroke();
    // corpo: camiseta preta e jaqueta de couro
    g.fillStyle = '#121215'; retR(g, -16, -96, 32, 54, 8); g.fill();
    g.fillStyle = '#1e1e22'; g.beginPath(); g.moveTo(-18, -96); g.lineTo(-2, -96); g.lineTo(-6, -42); g.lineTo(-19, -44); g.closePath(); g.fill();
    g.beginPath(); g.moveTo(18, -96); g.lineTo(4, -96); g.lineTo(8, -42); g.lineTo(19, -44); g.closePath(); g.fill();
    g.fillStyle = '#34343b'; g.beginPath(); g.moveTo(-2, -96); g.lineTo(-10, -84); g.lineTo(-4, -80); g.closePath(); g.fill();
    g.beginPath(); g.moveTo(4, -96); g.lineTo(12, -84); g.lineTo(6, -80); g.closePath(); g.fill();
    g.strokeStyle = '#b8bcc4'; g.lineWidth = 1.2; g.beginPath(); g.moveTo(6, -80); g.lineTo(8, -44); g.stroke();
    g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(-15, -90, 3, 40);
    // braço com o bico do fumacê (ou lançando)
    if (jog.lanca > 0) {
      g.save(); g.translate(4, -90); g.rotate(-2.2 + (0.35 - jog.lanca) * 6);
      g.fillStyle = '#1e1e22'; retR(g, -5, 0, 11, 30, 5); g.fill(); elip(g, 0, 32, 5.5, 5.5, '#d9a77e'); g.restore();
    } else {
      g.fillStyle = '#1e1e22'; retR(g, -2, -90, 12, 28, 5); g.fill();
      g.save(); g.translate(4, -64); g.rotate(-0.25);
      g.fillStyle = '#1e1e22'; retR(g, -2, -6, 26, 11, 5); g.fill(); g.restore();
      elip(g, 26, -70, 5.5, 5, '#d9a77e');
      g.fillStyle = '#6b7280'; g.fillRect(20, -76, 30, 6); g.fillStyle = '#374151'; g.fillRect(46, -78, 6, 10);
    }
    // cabeça
    g.fillStyle = '#d9a77e'; g.fillRect(-5, -104, 10, 10);
    elip(g, 0, -118, 15, 17, '#e0b48c');
    elip(g, -11, -117, 3.5, 5, '#d39e76');
    // barba rala
    g.fillStyle = 'rgba(90,60,40,.35)'; g.beginPath(); g.ellipse(2, -110, 13, 9, 0, 0, Math.PI); g.fill();
    // cabelo castanho com topete
    g.fillStyle = '#5b3a24'; g.beginPath(); g.moveTo(-15, -118); g.quadraticCurveTo(-16, -138, 0, -138); g.quadraticCurveTo(14, -140, 17, -126);
    g.quadraticCurveTo(10, -131, 4, -128); g.quadraticCurveTo(-4, -130, -9, -124); g.quadraticCurveTo(-12, -121, -15, -118); g.fill();
    // óculos aviador
    g.fillStyle = '#1b1d22';
    g.beginPath(); g.moveTo(1, -122); g.quadraticCurveTo(8, -124, 15, -122); g.quadraticCurveTo(15, -112, 8, -111); g.quadraticCurveTo(1, -113, 1, -122); g.fill();
    g.beginPath(); g.moveTo(-9, -122); g.quadraticCurveTo(-4, -123, -1, -122); g.quadraticCurveTo(-1, -113, -5, -112); g.quadraticCurveTo(-10, -114, -9, -122); g.fill();
    g.strokeStyle = '#c9a227'; g.lineWidth = 1.2; g.beginPath(); g.moveTo(-1, -121); g.lineTo(1, -121); g.moveTo(-9, -121); g.lineTo(-13, -119); g.stroke();
    g.fillStyle = 'rgba(160,210,255,.55)'; g.beginPath(); g.moveTo(4, -120); g.lineTo(8, -120); g.lineTo(5, -115); g.fill();
    // sorriso
    g.strokeStyle = '#7a4a34'; g.lineWidth = 1.5; g.beginPath(); g.arc(6, -107, 4, 0.2, Math.PI * 0.8); g.stroke();
    g.restore();
  }

  function desenharHUD(g) {
    g.save();
    g.font = '600 13px Inter, system-ui, sans-serif'; g.textBaseline = 'middle'; g.textAlign = 'left';
    // esquerda: saúde, fumacê e bombas
    g.fillStyle = 'rgba(15,23,42,.62)'; retR(g, 10, 10, 214, 82, 12); g.fill();
    g.fillStyle = '#fff'; g.fillText('Saúde', 22, 28);
    for (let i = 0; i < 5; i++) coracao(g, 84 + i * 26, 29, 1.35, i < jog.vida ? '#f43f5e' : 'rgba(255,255,255,.22)');
    g.fillStyle = '#fff'; g.fillText('Fumacê', 22, 52);
    g.fillStyle = 'rgba(255,255,255,.2)'; retR(g, 84, 45, 128, 13, 6); g.fill();
    g.fillStyle = jog.bloqueado ? '#f87171' : '#e2e8f0'; retR(g, 84, 45, Math.max(6, 128 * jog.tanque / 100), 13, 6); g.fill();
    g.fillStyle = '#fff'; g.fillText('Bombas', 22, 76);
    for (let i = 0; i < 3; i++) {
      const bx = 94 + i * 30, cheia = i < jog.bombas;
      elip(g, bx, 76, 9, 9, cheia ? '#22c55e' : 'rgba(255,255,255,.18)');
      if (cheia) { g.fillStyle = '#60a5fa'; g.fillRect(bx - 3, 64, 6, 5); }
      if (i === jog.bombas) { g.strokeStyle = '#86efac'; g.lineWidth = 2.5; g.beginPath(); g.arc(bx, 76, 11, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (jog.recarga / 4.5)); g.stroke(); }
    }
    // centro: semana e tempo
    const c = conf();
    g.fillStyle = 'rgba(15,23,42,.62)'; retR(g, 380, 10, 200, 44, 12); g.fill();
    g.fillStyle = '#fff'; g.textAlign = 'center'; g.font = '700 14px Inter, system-ui, sans-serif';
    g.fillText(arcade ? 'Arcade · semana ' + onda : 'Semana ' + onda + ' de ' + ONDAS, 480, 25);
    g.fillStyle = 'rgba(255,255,255,.2)'; retR(g, 396, 38, 168, 8, 4); g.fill();
    g.fillStyle = '#facc15'; retR(g, 396, 38, Math.max(4, 168 * tempoOnda / c.tempo), 8, 4); g.fill();
    // direita: pontos e risco
    g.fillStyle = 'rgba(15,23,42,.62)'; retR(g, 736, 10, 214, 60, 12); g.fill();
    g.textAlign = 'left'; g.font = '600 13px Inter, system-ui, sans-serif'; g.fillStyle = '#fff';
    g.fillText('Pontos', 748, 28);
    g.textAlign = 'right'; g.font = '700 17px Inter, system-ui, sans-serif'; g.fillText(pontos.toLocaleString('pt-BR'), 938, 28);
    g.textAlign = 'left'; g.font = '600 13px Inter, system-ui, sans-serif'; g.fillText('Risco', 748, 52);
    g.fillStyle = 'rgba(255,255,255,.2)'; retR(g, 796, 45, 142, 13, 6); g.fill();
    const rc = risco < 45 ? '#4ade80' : risco < 75 ? '#facc15' : '#f87171';
    g.fillStyle = rc; retR(g, 796, 45, Math.max(6, 142 * risco / 100), 13, 6); g.fill();
    if (risco >= 75 && Math.sin(relogio * 10) > 0) { g.strokeStyle = '#f87171'; g.lineWidth = 2; retR(g, 736, 10, 214, 60, 12); g.stroke(); }
    g.restore();
  }

  function desenhar() {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    if (fundo) ctx.drawImage(fundo, 0, 0); else { ctx.fillStyle = '#cfe9fb'; ctx.fillRect(0, 0, tela.width, tela.height); }
    const k = escala * dpr;
    const ab = reduzMov ? 0 : abalo * 4;
    ctx.setTransform(k, 0, 0, k, ab ? rnd(-ab, ab) * k : 0, ab ? rnd(-ab, ab) * k : 0);
    const g = ctx;
    if (chovendo > 0 || chuva.length) { g.fillStyle = 'rgba(40,60,90,' + Math.min(0.22, chuva.length / 900) + ')'; g.fillRect(0, 0, W, H); }
    // focos altos (telhados) e do chão
    for (const s of slots) desenharSlot(g, s);
    // mortos no chão atrás
    for (const m of mosquitos) if (m.estado === 'morto') desenharMosquito(g, m);
    desenharJogador(g);
    // fumaça
    for (const f of fumaca) {
      const a = 0.5 * (1 - f.t / f.vida);
      g.fillStyle = 'rgba(236,238,242,' + a.toFixed(3) + ')'; elip(g, f.x, f.y, f.r, f.r * 0.85); g.fill();
    }
    for (const m of mosquitos) if (m.estado !== 'morto') desenharMosquito(g, m);
    // bombas de larvicida
    for (const b of bombas) {
      g.save(); g.translate(b.x, b.y); g.rotate(b.giro);
      elip(g, 0, 0, 8, 8, '#16a34a'); g.fillStyle = '#60a5fa'; g.fillRect(-3, -12, 6, 5);
      g.fillStyle = 'rgba(255,255,255,.6)'; g.fillRect(-4, -3, 3, 3); g.restore();
    }
    // partículas
    for (const p of parts) {
      const a = 1 - p.t / p.vida;
      if (p.anel) { g.strokeStyle = 'rgba(125,200,240,' + a + ')'; g.lineWidth = 4; g.beginPath(); g.arc(p.x, p.y, p.r * (p.t / p.vida), 0, Math.PI * 2); g.stroke(); continue; }
      g.globalAlpha = Math.max(0, a); elip(g, p.x, p.y, p.r, p.r, p.cor); g.globalAlpha = 1;
    }
    // chuva
    if (chuva.length) {
      g.strokeStyle = 'rgba(200,225,255,.65)'; g.lineWidth = 1.4; g.beginPath();
      for (const c of chuva) { g.moveTo(c.x, c.y); g.lineTo(c.x - 3, c.y - 14); }
      g.stroke();
    }
    // textos
    g.textAlign = 'center'; g.textBaseline = 'middle';
    for (const t of textos) {
      const a = Math.min(1, (t.vida - t.t) * 3), yy = t.y - t.t * 22;
      g.globalAlpha = Math.max(0, a); g.font = '700 ' + t.tam + 'px Inter, system-ui, sans-serif';
      g.lineWidth = 4; g.strokeStyle = 'rgba(255,255,255,.9)'; g.strokeText(t.txt, t.x, yy);
      g.fillStyle = t.cor; g.fillText(t.txt, t.x, yy); g.globalAlpha = 1;
    }
    if (estado === 'jogando' || estado === 'pausa' || estado === 'entreOndas') desenharHUD(g);
  }

  // ---------- Laço principal (para fora da tela) ----------
  let ultimo = 0, visivel = true, rodando = false;
  function quadro(t) {
    if (!visivel || document.hidden) { rodando = false; return; }
    const dt = Math.min(0.05, (t - ultimo) / 1000 || 0.016); ultimo = t;
    atualizar(dt); desenhar();
    requestAnimationFrame(quadro);
  }
  function ligar() { if (!rodando) { rodando = true; ultimo = performance.now(); requestAnimationFrame(quadro); } }
  new IntersectionObserver(([e]) => {
    visivel = e.isIntersecting;
    if (!visivel) pausar(true); else ligar();
  }, { threshold: 0.15 }).observe(palco);
  document.addEventListener('visibilitychange', () => { if (document.hidden) pausar(true); else ligar(); });

  // ---------- Controles: teclado ----------
  function soltarTudo() { teclas.esq = teclas.dir = teclas.fumaca = false; document.querySelectorAll('.jt-botao.ativo').forEach(b => b.classList.remove('ativo')); }
  const MAPA = { ArrowLeft: 'esq', KeyA: 'esq', ArrowRight: 'dir', KeyD: 'dir', Space: 'fumaca', KeyJ: 'fumaca', KeyF: 'fumaca' };
  document.addEventListener('keydown', e => {
    if (e.target.closest && e.target.closest('input, textarea, select')) return;
    const emJogo = estado === 'jogando' && visivel;
    if (MAPA[e.code] && emJogo) { teclas[MAPA[e.code]] = true; e.preventDefault(); iniciarAudio(); }
    else if ((e.code === 'ArrowUp' || e.code === 'KeyW' || e.code === 'KeyK' || e.code === 'KeyB') && emJogo) { if (!e.repeat) lancar(); e.preventDefault(); }
    else if ((e.code === 'KeyP' || e.code === 'Escape') && (estado === 'jogando' || estado === 'pausa')) { pausar(estado === 'jogando'); e.preventDefault(); }
    else if (e.code === 'KeyM' && visivel) alternarSom();
  });
  document.addEventListener('keyup', e => { if (MAPA[e.code]) teclas[MAPA[e.code]] = false; });
  window.addEventListener('blur', soltarTudo);

  // ---------- Controles: toque ----------
  document.querySelectorAll('.jt-botao').forEach(b => {
    const acao = b.dataset.tecla;
    const solta = () => { b.classList.remove('ativo'); if (acao !== 'bomba') teclas[acao] = false; };
    b.addEventListener('pointerdown', e => {
      e.preventDefault(); iniciarAudio(); b.classList.add('ativo');
      try { b.setPointerCapture(e.pointerId); } catch (er) {}
      if (acao === 'bomba') lancar(); else teclas[acao] = true;
    });
    b.addEventListener('pointerup', solta); b.addEventListener('pointercancel', solta); b.addEventListener('lostpointercapture', solta);
    b.addEventListener('contextmenu', e => e.preventDefault());
  });

  // ---------- Barra: pausa, som, tela cheia ----------
  // ---------- Arcade: fechar no canto e gravar no mural ao fim de cada semana ----------
  let rodada = null;
  const VERSAO_ARCADE = 'v1-arcade-1';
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
    btPausa.setAttribute('aria-label', p ? 'Continuar' : 'Pausar');
    btPausa.disabled = !(estado === 'jogando' || estado === 'pausa');
  }
  function alternarSom() {
    mudo = !mudo; try { localStorage.setItem('patrulha-antidengue-mudo', mudo ? '1' : '0'); } catch (e) {}
    if (mudo) chiar(false); else iniciarAudio();
    btSom.innerHTML = '<i class="fas ' + (mudo ? 'fa-volume-xmark' : 'fa-volume-high') + '" aria-hidden="true"></i>';
    btSom.setAttribute('aria-label', mudo ? 'Ligar o som' : 'Desligar o som');
  }
  btPausa.addEventListener('click', () => pausar(estado === 'jogando'));
  btSom.addEventListener('click', () => { alternarSom(); });
  mudo = !mudo; alternarSom();
  const emTelaCheia = () => !!(document.fullscreenElement || document.webkitFullscreenElement) || palco.classList.contains('jogo-cheio');
  function iconeTela() {
    const c = emTelaCheia();
    btTela.innerHTML = '<i class="fas ' + (c ? 'fa-compress' : 'fa-expand') + '" aria-hidden="true"></i>';
    btTela.setAttribute('aria-label', c ? 'Sair da tela cheia' : 'Tela cheia');
    setTimeout(ajustar, 60);
  }
  btTela.addEventListener('click', async () => {
    iniciarAudio();
    if (palco.classList.contains('jogo-cheio')) { palco.classList.remove('jogo-cheio'); document.body.style.overflow = ''; iconeTela(); return; }
    if (document.fullscreenElement || document.webkitFullscreenElement) { (document.exitFullscreen || document.webkitExitFullscreen).call(document); return; }
    const pedir = palco.requestFullscreen || palco.webkitRequestFullscreen;
    try {
      if (!pedir) throw new Error('sem tela cheia');
      await pedir.call(palco);
      if (screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').catch(() => {});
    } catch (e) { palco.classList.add('jogo-cheio'); document.body.style.overflow = 'hidden'; }
    iconeTela();
  });
  document.addEventListener('fullscreenchange', iconeTela);
  document.addEventListener('webkitfullscreenchange', iconeTela);

  // ---------- Começo ----------
  slots = novosSlots();
  // cenário de abertura: alguns focos para mostrar o bairro
  [0, 3, 7].forEach(i => { slots[i].estado = 'agua'; });
  slots[12].estado = 'larvas';
  for (let i = 0; i < 3; i++) novoMosquito(rnd(200, 760), rnd(200, 360));
  ajustar(); telaInicio(); atualizarBotaoPausa(); ligar();
  if (window.__testeJogo) window.__testeJogo({ jog, mosquitos: () => mosquitos, slots: () => slots, estado: () => estado,
    arcade: (v) => { arcade = v; }, info: () => ({ onda, pontos, tempoJogo, focosTotal, mortosTotal, arcade, c: conf() }), acao: (a) => { const b = document.createElement('button'); b.dataset.acao = a; camada.appendChild(b); b.click(); } });
})();
