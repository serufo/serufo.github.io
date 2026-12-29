/* Patrulha Antidengue 3 — camada de realismo (28/12/2026)
   Técnicas do Reel Dhc4gNHBaJu adaptadas ao celular, por custo-benefício:
   geometria procedural (mato e árvores instanciados), materiais PBR com
   texturas procedurais, dispersão atmosférica (céu em shader + névoa
   exponencial), nuvens em camadas (sprites suaves, sem raymarching),
   partículas na GPU (pólen no shader) e correção de cor ACES com
   desfoque de movimento leve só em giro rápido de câmera.
   Qualidade adaptativa por FPS: se o aparelho não aguenta, cai pixelRatio,
   sombra, nuvem e partícula antes de travar. Botão na barra do jogo
   alterna Automática/Alta/Média/Leve.
   Entra pelo gancho __criarRenderer que o jogo já oferece: nenhuma linha
   do bundle do jogo muda, e qualquer falha aqui devolve o jogo original. */
(function () {
  'use strict';
  var reduzMovimento = false, toque = false;
  try {
    reduzMovimento = matchMedia('(prefers-reduced-motion: reduce)').matches;
    toque = matchMedia('(hover: none) and (pointer: coarse)').matches;
  } catch (e) {}

  var estado = {
    ativo: false, tier: 0, tierMax: toque ? 1 : 2,
    modo: 'auto', fps: 0, convertidos: 0, erro: null
  };
  try {
    var pedido = new URLSearchParams(location.search).get('realismo');
    if (pedido === 'off') return; // volta ao jogo original, p/ diagnostico
    if (pedido === 'alta' || pedido === 'media' || pedido === 'leve') estado.modo = pedido;
  } catch (e) {}
  try {
    var salvo = localStorage.getItem('patrulha3-qualidade');
    if (estado.modo === 'auto' &&
        (salvo === 'alta' || salvo === 'media' || salvo === 'leve')) {
      estado.modo = salvo;
    }
    if (estado.modo !== 'auto')
      estado.tier = estado.modo === 'alta' ? 2 : estado.modo === 'media' ? 1 : 0;
  } catch (e) {}

  window.__criarRenderer = function (THREE, canvas) {
    var renderer;
    try {
      renderer = new THREE.WebGLRenderer({
        canvas: canvas, antialias: !toque, powerPreference: 'high-performance'
      });
    } catch (e) { return null; }
    try { preparar(THREE, renderer, canvas); }
    catch (e) { estado.erro = String(e && e.message || e); }
    return renderer;
  };

  function preparar(THREE, renderer, canvas) {
    var cena = null, camera = null, sol = null, hemisferio = null;
    var originais = null, adicionados = [], contadorLento = 0, contadorCritico = 0;
    var ceu = null, nuvens = [], particulas = null, mato = null, arvores = null;
    var cacheMaterial = new Map(), cacheGrande = new Map(), texturas = {};
    var convertidosLista = [];
    var quadro = 0, ultimo = performance.now(), emaDt = 16.7;
    var avaliacaoEm = 0, boasSeguidas = 0, borrao = 0;
    var quatAnterior = new THREE.Quaternion(), temQuat = false;
    var inicio = performance.now();
    var renderOriginal = renderer.render.bind(renderer);
    var software = false;
    try {
      var gl = renderer.getContext();
      var ext = gl.getExtension('WEBGL_debug_renderer_info');
      var nomeGpu = ext ? String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL)) : '';
      software = /swiftshader|llvmpipe|software|angle \(google/i.test(nomeGpu);
    } catch (e) {}
    if (software && estado.modo === 'auto') { estado.tierMax = 0; estado.tier = 0; }
    estado.software = software;

    renderer.render = function (c, cam) {
      try {
        if (!estado.ativo) { iniciar(c, cam); }
        else { atualizar(cam); }
      } catch (e) {
        estado.erro = String(e && e.message || e);
        renderer.render = renderOriginal; // desliga a camada, jogo segue
      }
      return renderOriginal(c, cam);
    };

    window.__realismo3 = {
      estado: function () {
        return {
          ativo: estado.ativo, modo: estado.modo,
          qualidade: ['leve', 'media', 'alta'][estado.tier],
          fps: Math.round(estado.fps),
          pixelRatio: renderer.getPixelRatio(),
          sombras: renderer.shadowMap.enabled,
          nuvensVisiveis: nuvens.filter(function (n) { return n.visible; }).length,
          particulas: !!(particulas && particulas.visible),
          materiaisPBR: estado.convertidos,
          desenhos: renderer.info.render.calls,
          triangulos: renderer.info.render.triangles,
          erro: estado.erro
        };
      },
      definirQualidade: function (modo) { aplicarModo(modo); }
    };

    /* ---------- texturas procedurais (canvas, sem arquivo) ---------- */
    function telaTex(desenha) {
      var cv = document.createElement('canvas');
      cv.width = cv.height = 256;
      desenha(cv.getContext('2d'), 256);
      var cor = new THREE.CanvasTexture(cv);
      cor.wrapS = cor.wrapT = THREE.RepeatWrapping;
      cor.colorSpace = THREE.SRGBColorSpace;
      var relevo = new THREE.CanvasTexture(cv);
      relevo.wrapS = relevo.wrapT = THREE.RepeatWrapping;
      var aniso = Math.min(4, renderer.capabilities.getMaxAnisotropy() || 1);
      cor.anisotropy = relevo.anisotropy = aniso;
      return { cor: cor, relevo: relevo };
    }
    var semente = 7;
    function alea() { semente = (semente * 16807) % 2147483647; return semente / 2147483647; }
    function ruido(ctx, n, base, variacao, tamanho) {
      ctx.fillStyle = base; ctx.fillRect(0, 0, n, n);
      for (var i = 0; i < 5200; i++) {
        var v = 1 - alea() * variacao;
        ctx.fillStyle = 'rgba(' + (v * 255 | 0) + ',' + (v * 255 | 0) + ',' + (v * 245 | 0) + ',.55)';
        ctx.fillRect(alea() * n, alea() * n, 1 + alea() * tamanho, 1 + alea() * tamanho);
      }
    }
    function fazerTexturas() {
      texturas.generica = telaTex(function (ctx, n) { ruido(ctx, n, '#f4f4f2', .16, 2); });
      texturas.grama = telaTex(function (ctx, n) {
        ruido(ctx, n, '#eef3e4', .2, 2);
        for (var i = 0; i < 2600; i++) { // fiozinhos de grama
          var x = alea() * n, y = alea() * n, v = .62 + alea() * .38;
          ctx.strokeStyle = 'rgba(' + (v * 210 | 0) + ',' + (v * 255 | 0) + ',' + (v * 180 | 0) + ',.8)';
          ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + (alea() - .5) * 3, y - 3 - alea() * 5); ctx.stroke();
        }
      });
      texturas.asfalto = telaTex(function (ctx, n) {
        ruido(ctx, n, '#e8e9ea', .3, 2);
        ctx.strokeStyle = 'rgba(90,95,105,.35)'; ctx.lineWidth = 1;
        for (var i = 0; i < 7; i++) { // rachaduras
          ctx.beginPath(); var x = alea() * n, y = alea() * n; ctx.moveTo(x, y);
          for (var j = 0; j < 5; j++) { x += (alea() - .5) * 46; y += (alea() - .5) * 46; ctx.lineTo(x, y); }
          ctx.stroke();
        }
      });
      texturas.concreto = telaTex(function (ctx, n) {
        ruido(ctx, n, '#f2f1ec', .14, 3);
        ctx.strokeStyle = 'rgba(120,118,110,.45)'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(0, 1); ctx.lineTo(n, 1); ctx.moveTo(1, 0); ctx.lineTo(1, n); ctx.stroke();
      });
      texturas.reboco = telaTex(function (ctx, n) {
        ruido(ctx, n, '#f6f3ee', .1, 4);
        for (var i = 0; i < 26; i++) { // manchas suaves de parede
          var g = ctx.createRadialGradient(alea() * n, alea() * n, 2, alea() * n, alea() * n, 30 + alea() * 50);
          g.addColorStop(0, 'rgba(190,182,168,.14)'); g.addColorStop(1, 'rgba(190,182,168,0)');
          ctx.fillStyle = g; ctx.fillRect(0, 0, n, n);
        }
      });
      texturas.telha = telaTex(function (ctx, n) {
        ruido(ctx, n, '#f0e9e2', .16, 2);
        var fileira = 32;
        for (var y = 0; y < n; y += fileira) {
          ctx.fillStyle = 'rgba(105,80,70,.38)'; ctx.fillRect(0, y + fileira - 3, n, 3);
          ctx.fillStyle = 'rgba(255,255,255,.20)'; ctx.fillRect(0, y, n, 4);
          for (var x = (y / fileira % 2) * 21; x < n; x += 42) {
            ctx.fillStyle = 'rgba(105,80,70,.26)'; ctx.fillRect(x, y, 2, fileira);
          }
        }
      });
      texturas.tijolo = telaTex(function (ctx, n) {
        ruido(ctx, n, '#efe6de', .18, 2);
        ctx.strokeStyle = 'rgba(235,228,218,.85)'; ctx.lineWidth = 3;
        for (var y = 0; y <= n; y += 32) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(n, y); ctx.stroke(); }
        for (var f = 0; f < n / 32; f++)
          for (var x = (f % 2) * 32; x <= n; x += 64) {
            ctx.beginPath(); ctx.moveTo(x, f * 32); ctx.lineTo(x, f * 32 + 32); ctx.stroke();
          }
      });
      texturas.madeira = telaTex(function (ctx, n) {
        ruido(ctx, n, '#f0e7da', .14, 2);
        for (var i = 0; i < 90; i++) {
          var x = alea() * n, v = .55 + alea() * .4;
          ctx.strokeStyle = 'rgba(' + (v * 200 | 0) + ',' + (v * 165 | 0) + ',' + (v * 120 | 0) + ',.5)';
          ctx.beginPath(); ctx.moveTo(x, 0);
          ctx.bezierCurveTo(x + (alea() - .5) * 8, n * .33, x + (alea() - .5) * 8, n * .66, x, n);
          ctx.stroke();
        }
      });
      texturas.folha = telaTex(function (ctx, n) {
        ruido(ctx, n, '#e9f2e2', .22, 3);
        for (var i = 0; i < 900; i++) {
          var v = .6 + alea() * .4;
          ctx.fillStyle = 'rgba(' + (v * 195 | 0) + ',' + (v * 255 | 0) + ',' + (v * 175 | 0) + ',.75)';
          ctx.beginPath();
          ctx.ellipse(alea() * n, alea() * n, 2 + alea() * 4, 1.4 + alea() * 2.6, alea() * 3.14, 0, 6.29);
          ctx.fill();
        }
      });
    }

    /* ---------- PBR por cor conhecida do jogo ---------- */
    // cor decimal do bundle -> [textura, rugosidade, metal, relevo, reflexo ambiente]
    var PALETA = {};
    function reg(cores, tex, rug, met, rel, amb) {
      cores.forEach(function (c) { PALETA[c] = [tex, rug, met, rel, amb]; });
    }
    reg([8176746], 'grama', 1, 0, .05, .25);            // grama
    reg([11056490], 'grama', 1, 0, .06, .2);            // terreno baldio
    reg([4937059], 'asfalto', .96, 0, .04, .3);         // rua
    reg([14078925], 'concreto', .92, 0, .03, .35);      // calçada/fonte
    reg([16436245], 'generica', .55, 0, .01, .5);       // faixa/tanque amarelo
    reg([8145450, 7028514], 'madeira', .95, 0, .05, .25); // tronco/porta
    reg([4168523, 5682014, 4170573], 'folha', .92, 0, .06, .3); // copas/folha
    reg([2500140], 'generica', .9, 0, .03, .35);        // borracha do pneu
    reg([14437695, 3112897, 2056089, 2450411, 2042167], 'generica', .45, 0, .01, .6); // plásticos/lona/saco
    reg([10726584, 12131356, 10265519], 'generica', .38, .8, .02, .9); // metais/calha
    reg([15257487, 10129280], 'concreto', 1, 0, .06, .2); // areia/entulho
    reg([11818298], 'tijolo', .95, 0, .05, .25);
    reg([12575743, 4171370], null, .12, 0, 0, 1.3);     // vidros
    reg([3906273, 4891624, 9416266, 7035434, 6338030], null, .08, 0, 0, 1.4); // águas dos focos/fonte
    reg([14722170], 'generica', .65, 0, .005, .4);      // pele
    reg([1409085, 1981023, 1467700, 15381256], 'generica', .9, 0, .01, .3); // farda/calça/boné
    reg([1118481, 1579035], 'generica', .35, .1, .01, .7); // óculos/mosquito
    reg([16171383, 11000009, 15967904, 13022696, 16244875, 10275312,
         15906260, 12182432, 16639626], 'reboco', .9, 0, .02, .35); // paredes
    reg([10569007, 8141419, 9063211, 5982863, 12937791, 11817737],
        'telha', .94, 0, .05, .3);                      // telhados/terracota

    function converter(original) {
      if (cacheMaterial.has(original.uuid)) return cacheMaterial.get(original.uuid);
      var hex = original.color ? original.color.getHex() : 0xffffff;
      var p = PALETA[hex] || ['generica', .85, 0, .02, .35];
      var m = new THREE.MeshStandardMaterial({
        color: new THREE.Color(hex).multiplyScalar(1.07),
        roughness: p[1], metalness: p[2],
        transparent: !!original.transparent, opacity: original.opacity,
        side: original.side, depthWrite: original.depthWrite,
        vertexColors: !!original.vertexColors, envMapIntensity: p[4]
      });
      if (original.emissive) {
        m.emissive.copy(original.emissive);
        m.emissiveIntensity = original.emissiveIntensity;
      }
      if (original.map) m.map = original.map;
      else if (p[0] && texturas[p[0]]) {
        m.map = texturas[p[0]].cor;
        m.userData.texNome = p[0];
        if (estado.tier > 0) {
          m.bumpMap = texturas[p[0]].relevo;
          m.bumpScale = p[3];
        }
      }
      m.userData.original = original;
      m.userData.bumpOriginal = m.bumpScale || 0;
      m.userData.ambienteOriginal = p[4];
      cacheMaterial.set(original.uuid, m);
      convertidosLista.push(m);
      estado.convertidos++;
      return m;
    }

    var caixa = new THREE.Box3(), tamanho = new THREE.Vector3();
    function materialParaMalha(malha, material) {
      // superfícies grandes (chão, ruas, calçadas) repetem a textura
      // proporcional ao tamanho, senão o ruído estica numa mancha só.
      try {
        if (!malha.geometry || !malha.geometry.boundingBox) malha.geometry.computeBoundingBox();
        caixa.copy(malha.geometry.boundingBox);
        caixa.getSize(tamanho);
        var sx = Math.abs(tamanho.x * malha.scale.x);
        var sz = Math.abs(Math.max(tamanho.z, tamanho.y) * Math.max(malha.scale.z, malha.scale.y));
        if (Math.max(sx, sz) < 18 || !material.map) return material;
        var rx = Math.max(1, Math.min(48, Math.round(sx / 6)));
        var rz = Math.max(1, Math.min(48, Math.round(sz / 6)));
        var chave = (material.userData.baseUuid || material.uuid) + ':' + rx + 'x' + rz;
        if (cacheGrande.has(chave)) return cacheGrande.get(chave);
        var clone = material.clone();
        clone.userData.baseUuid = material.userData.baseUuid || material.uuid;
        clone.userData.original = material.userData.original;
        clone.map = material.map.clone();
        clone.map.repeat.set(rx, rz); clone.map.needsUpdate = true;
        if (material.bumpMap) {
          clone.bumpMap = material.bumpMap.clone();
          clone.bumpMap.repeat.set(rx, rz); clone.bumpMap.needsUpdate = true;
        }
        cacheGrande.set(chave, clone);
        return clone;
      } catch (e) { return material; }
    }

    function converterCena() {
      cena.traverse(function (obj) {
        if (!obj.isMesh || obj.userData.realismo || obj.userData.realismoFeito) return;
        obj.userData.realismoFeito = true;
        var mats = Array.isArray(obj.material) ? obj.material : [obj.material];
        var mudou = false;
        var novos = mats.map(function (m) {
          if (m && m.isMeshLambertMaterial) { mudou = true; return converter(m); }
          return m;
        });
        if (mudou) obj.material = Array.isArray(obj.material) ? novos : novos[0];
        if (!Array.isArray(obj.material) && obj.material && obj.material.isMeshStandardMaterial)
          obj.material = materialParaMalha(obj, obj.material);
        // sombra: recebe sempre; projeta se não for chão/transparente
        if (obj.material && !obj.material.transparent) {
          obj.receiveShadow = true;
          try {
            if (!obj.geometry.boundingSphere) obj.geometry.computeBoundingSphere();
            var r = obj.geometry.boundingSphere ? obj.geometry.boundingSphere.radius : 0;
            var escala = Math.max(obj.scale.x, obj.scale.y, obj.scale.z);
            if (r * escala > .35 && r * escala < 60) obj.castShadow = true;
          } catch (e) {}
        }
      });
    }

    /* ---------- céu, nuvens, partículas, geometria procedural ---------- */
    function fazerCeu(dirSol) {
      var mat = new THREE.ShaderMaterial({
        side: THREE.BackSide, depthWrite: false, fog: false,
        uniforms: { dirSol: { value: dirSol } },
        vertexShader: 'varying vec3 vDir; void main(){ vDir = position;' +
          ' gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
        fragmentShader: [
          'varying vec3 vDir; uniform vec3 dirSol;',
          'float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }',
          'void main(){',
          ' vec3 d = normalize(vDir);',
          ' float h = clamp(d.y, -0.14, 1.0);',
          // A camera do menu orbita olhando para baixo (topo do quadro fica
          // no horizonte ou abaixo dele): o horizonte precisa ser azul de
          // verdade, nao quase branco, senao o ceu do menu vira cinza.
          ' vec3 cor = mix(vec3(0.42,0.66,0.90), vec3(0.08,0.34,0.76), pow(max(h,0.0), 0.42));',
          ' cor = mix(vec3(0.36,0.58,0.84), cor, smoothstep(-0.14, 0.03, d.y));',
          ' float s = max(dot(d, dirSol), 0.0);',
          ' cor += vec3(1.0,0.86,0.58) * (pow(s, 420.0) * 1.6 + pow(s, 32.0) * 0.28 + pow(s, 6.0) * 0.10);',
          ' cor += (hash(gl_FragCoord.xy) - 0.5) / 255.0;', // anti-bandas
          ' gl_FragColor = vec4(pow(cor, vec3(0.82)), 1.0);',
          '}'
        ].join('\n')
      });
      ceu = new THREE.Mesh(new THREE.SphereGeometry(235, 24, 14), mat);
      ceu.userData.realismo = true; ceu.renderOrder = -10; ceu.frustumCulled = false;
      cena.add(ceu); adicionados.push(ceu);
    }

    function texturaNuvem() {
      var cv = document.createElement('canvas'); cv.width = 256; cv.height = 128;
      var ctx = cv.getContext('2d');
      for (var i = 0; i < 42; i++) {
        var x = 30 + alea() * 196, y = 44 + alea() * 40, r = 16 + alea() * 34;
        var g = ctx.createRadialGradient(x, y - r * .25, 1, x, y, r);
        g.addColorStop(0, 'rgba(255,255,255,.34)');
        g.addColorStop(.65, 'rgba(244,248,252,.16)');
        g.addColorStop(1, 'rgba(235,242,248,0)');
        ctx.fillStyle = g;
        ctx.beginPath(); ctx.arc(x, y, r, 0, 6.29); ctx.fill();
      }
      var t = new THREE.CanvasTexture(cv);
      t.colorSpace = THREE.SRGBColorSpace;
      return t;
    }
    function fazerNuvens() {
      var tex = texturaNuvem();
      for (var i = 0; i < 10; i++) {
        var mat = new THREE.SpriteMaterial({
          map: tex, transparent: true, depthWrite: false, fog: false,
          opacity: .5 + alea() * .35
        });
        var sp = new THREE.Sprite(mat);
        var ang = alea() * Math.PI * 2, raio = 55 + alea() * 120;
        sp.position.set(Math.cos(ang) * raio, 38 + alea() * 26, Math.sin(ang) * raio);
        sp.scale.set(34 + alea() * 32, 11 + alea() * 8, 1);
        sp.userData.realismo = true;
        sp.userData.velocidade = .5 + alea() * .8;
        cena.add(sp); nuvens.push(sp); adicionados.push(sp);
      }
    }

    function fazerParticulas() {
      var total = toque ? 260 : 520;
      var pos = new Float32Array(total * 3), sementeAttr = new Float32Array(total);
      for (var i = 0; i < total; i++) {
        pos[i * 3] = (alea() - .5) * 170;
        pos[i * 3 + 1] = .4 + alea() * 13;
        pos[i * 3 + 2] = (alea() - .5) * 170;
        sementeAttr[i] = alea() * 100;
      }
      var geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      geo.setAttribute('aSemente', new THREE.BufferAttribute(sementeAttr, 1));
      var mat = new THREE.ShaderMaterial({
        transparent: true, depthWrite: false,
        uniforms: { uTempo: { value: 0 }, uPixelRatio: { value: 1 } },
        vertexShader: [
          'attribute float aSemente; uniform float uTempo; uniform float uPixelRatio;',
          'varying float vBrilho;',
          'void main(){',
          ' vec3 p = position;',
          // movimento todo na GPU: vento + flutuação, sem custo de CPU
          ' p.x = mod(p.x + uTempo * (0.55 + fract(aSemente) * 0.7) + 85.0, 170.0) - 85.0;',
          ' p.y += sin(uTempo * 0.7 + aSemente) * 0.55;',
          ' p.z += cos(uTempo * 0.45 + aSemente * 1.7) * 1.1;',
          ' vec4 mv = modelViewMatrix * vec4(p, 1.0);',
          ' vBrilho = 0.55 + 0.45 * sin(uTempo * 1.6 + aSemente * 3.1);',
          ' gl_PointSize = clamp((1.5 + fract(aSemente * 7.0) * 2.2) * uPixelRatio * 26.0 / max(1.0, -mv.z), 1.0, 7.0 * uPixelRatio);',
          ' gl_Position = projectionMatrix * mv;',
          '}'
        ].join('\n'),
        fragmentShader: [
          'varying float vBrilho;',
          'void main(){',
          ' float d = length(gl_PointCoord - 0.5);',
          ' float a = smoothstep(0.5, 0.08, d) * 0.34 * vBrilho;',
          ' if (a < 0.004) discard;',
          ' gl_FragColor = vec4(vec3(1.0, 0.96, 0.82), a);',
          '}'
        ].join('\n')
      });
      particulas = new THREE.Points(geo, mat);
      particulas.userData.realismo = true;
      particulas.frustumCulled = false;
      cena.add(particulas); adicionados.push(particulas);
    }

    function fazerMatoEArvores() {
      var ruas = [-66, -22, 22, 66];
      function naRua(x, z) {
        return ruas.some(function (r) { return Math.abs(x - r) < 6 || Math.abs(z - r) < 6; });
      }
      var totalMato = toque ? 300 : 600;
      var geoMato = new THREE.ConeGeometry(.17, .46, 5);
      geoMato.translate(0, .2, 0);
      var matMato = new THREE.MeshStandardMaterial({
        color: 0xffffff, roughness: 1, envMapIntensity: .25 });
      mato = new THREE.InstancedMesh(geoMato, matMato, totalMato);
      var m4 = new THREE.Matrix4(), q = new THREE.Quaternion(),
          e = new THREE.Euler(), v = new THREE.Vector3(), esc = new THREE.Vector3(),
          cor = new THREE.Color();
      var postos = 0, tentativas = 0;
      while (postos < totalMato && tentativas++ < totalMato * 14) {
        var x = (alea() - .5) * 150, z = (alea() - .5) * 150;
        if (naRua(x, z)) continue;
        var s = .7 + alea() * 1.5;
        e.set((alea() - .5) * .35, alea() * 6.28, (alea() - .5) * .35); q.setFromEuler(e);
        v.set(x, 0, z); esc.set(s, s * (.8 + alea() * .9), s);
        m4.compose(v, q, esc); mato.setMatrixAt(postos, m4);
        cor.setHSL(.29 + alea() * .06, .5 + alea() * .25, .3 + alea() * .18);
        mato.setColorAt(postos, cor);
        postos++;
      }
      mato.count = postos;
      mato.userData.total = postos;
      mato.userData.realismo = true;
      cena.add(mato); adicionados.push(mato);

      // anel de árvores ao redor da cidade: profundidade sem custo de jogo
      var totalArv = toque ? 70 : 110;
      var geoCopa = new THREE.IcosahedronGeometry(2.4, 1);
      var matCopa = new THREE.MeshStandardMaterial({
        color: 0xffffff, roughness: .95, flatShading: true, envMapIntensity: .25 });
      if (texturas.folha) { matCopa.map = texturas.folha.cor; }
      arvores = new THREE.InstancedMesh(geoCopa, matCopa, totalArv);
      for (var i = 0; i < totalArv; i++) {
        var ang = (i / totalArv) * Math.PI * 2 + alea() * .12;
        var raio = 92 + alea() * 52;
        var s2 = .9 + alea() * 1.7;
        e.set(0, alea() * 6.28, 0); q.setFromEuler(e);
        v.set(Math.cos(ang) * raio, 3.2 * s2, Math.sin(ang) * raio);
        esc.set(s2, s2 * (1 + alea() * .5), s2);
        m4.compose(v, q, esc); arvores.setMatrixAt(i, m4);
        cor.setHSL(.3 + alea() * .05, .42, .26 + alea() * .14);
        arvores.setColorAt(i, cor);
      }
      arvores.userData.realismo = true;
      cena.add(arvores); adicionados.push(arvores);
    }

    function ambientePBR() {
      if (software) return;
      // reflexo de ambiente a partir de um gradiente céu/chão com o sol
      try {
        var cv = document.createElement('canvas'); cv.width = 256; cv.height = 128;
        var ctx = cv.getContext('2d');
        var g = ctx.createLinearGradient(0, 0, 0, 128);
        g.addColorStop(0, '#4a86c8'); g.addColorStop(.48, '#cfe6f5');
        g.addColorStop(.55, '#9db98a'); g.addColorStop(1, '#5d7350');
        ctx.fillStyle = g; ctx.fillRect(0, 0, 256, 128);
        var solG = ctx.createRadialGradient(178, 34, 1, 178, 34, 42);
        solG.addColorStop(0, 'rgba(255,246,214,1)');
        solG.addColorStop(.18, 'rgba(255,238,190,.75)');
        solG.addColorStop(1, 'rgba(255,238,190,0)');
        ctx.fillStyle = solG; ctx.fillRect(0, 0, 256, 128);
        var tex = new THREE.CanvasTexture(cv);
        tex.mapping = THREE.EquirectangularReflectionMapping;
        tex.colorSpace = THREE.SRGBColorSpace;
        var pmrem = new THREE.PMREMGenerator(renderer);
        cena.environment = pmrem.fromEquirectangular(tex).texture;
        pmrem.dispose(); tex.dispose();
      } catch (e) { /* sem ambiente, o resto continua */ }
    }

    /* ---------- qualidade adaptativa ---------- */
    function aplicarTier() {
      var dpr = window.devicePixelRatio || 1;
      var pr = estado.tier === 2 ? Math.min(dpr, toque ? 1.35 : 1.5)
             : estado.tier === 1 ? Math.min(dpr, toque ? 1.1 : 1.25) : 1;
      renderer.setPixelRatio(pr);
      if (particulas) particulas.material.uniforms.uPixelRatio.value = pr;
      var sombras = estado.tier > 0;
      if (renderer.shadowMap.enabled !== sombras) {
        renderer.shadowMap.enabled = sombras;
        cena.traverse(function (o) {
          if (o.material) (Array.isArray(o.material) ? o.material : [o.material])
            .forEach(function (m) { m.needsUpdate = true; });
        });
      }
      if (sol && sombras) {
        var mapa = estado.tier === 2 ? 1536 : 1024;
        if (sol.shadow.mapSize.x !== mapa) {
          sol.shadow.mapSize.set(mapa, mapa);
          if (sol.shadow.map) { sol.shadow.map.dispose(); sol.shadow.map = null; }
        }
      }
      nuvens.forEach(function (n, i) {
        n.visible = estado.tier === 2 || (estado.tier === 1 && i % 5 < 2);
      });
      if (particulas) {
        particulas.visible = estado.tier > 0;
        var total = particulas.geometry.attributes.position.count;
        particulas.geometry.setDrawRange(0,
          estado.tier === 2 ? total : Math.floor(total * .4));
      }
      if (mato) {
        mato.visible = estado.tier > 0;
        mato.count = Math.floor(mato.userData.total * (estado.tier === 2 ? 1 : .4));
      }
      convertidosLista.forEach(function (m) {
        if (estado.tier > 0 && !m.bumpMap && m.userData.texNome &&
            texturas[m.userData.texNome]) {
          m.bumpMap = texturas[m.userData.texNome].relevo;
          m.needsUpdate = true;
        }
        m.bumpScale = estado.tier === 0 ? 0 : (m.userData.bumpOriginal || 0);
        m.envMapIntensity = estado.tier === 0 ? 0 : (m.userData.ambienteOriginal || 0);
      });
      if (estado.tier > 0 && !cena.environment) ambientePBR();
      if (estado.tier === 0 && canvas.style.filter) canvas.style.filter = '';
    }
    function aplicarModo(modo) {
      estado.modo = modo;
      try {
        if (modo === 'auto') localStorage.removeItem('patrulha3-qualidade');
        else localStorage.setItem('patrulha3-qualidade', modo);
      } catch (e) {}
      if (modo !== 'auto')
        estado.tier = modo === 'alta' ? 2 : modo === 'media' ? 1 : 0;
      else estado.tier = estado.tierMax;
      if (estado.ativo) aplicarTier();
      atualizarBotao();
    }
    var botao = null;
    function atualizarBotao() {
      if (!botao) return;
      var rotulo = { auto: 'Automática', alta: 'Alta', media: 'Média', leve: 'Leve' }[estado.modo];
      botao.title = 'Qualidade gráfica: ' + rotulo;
      botao.setAttribute('aria-label', 'Qualidade gráfica: ' + rotulo + '. Toque para trocar');
    }
    function fazerBotao() {
      var barra = document.getElementById('jogoBarra');
      if (!barra || document.getElementById('jbQualidade')) return;
      botao = document.createElement('button');
      botao.type = 'button'; botao.id = 'jbQualidade';
      botao.innerHTML = '<i class="fas fa-gauge-high" aria-hidden="true"></i>';
      var ordem = ['auto', 'alta', 'media', 'leve'];
      botao.addEventListener('click', function () {
        aplicarModo(ordem[(ordem.indexOf(estado.modo) + 1) % ordem.length]);
      });
      barra.appendChild(botao);
      atualizarBotao();
    }

    /* ---------- início e quadro a quadro ---------- */
    function iniciar(c, cam) {
      cena = c; camera = cam;
      fazerTexturas();
      cena.traverse(function (o) {
        if (o.isDirectionalLight && !sol) sol = o;
        if (o.isHemisphereLight && !hemisferio) hemisferio = o;
      });
      var dirSol = sol ? sol.position.clone().normalize()
                       : new THREE.Vector3(.42, .82, .3).normalize();
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.18;
      renderer.outputColorSpace = THREE.SRGBColorSpace;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      if (hemisferio) hemisferio.intensity = .8;
      if (sol) {
        sol.intensity = 2.7;
        sol.castShadow = true;
        sol.shadow.bias = -0.0004;
        sol.shadow.normalBias = .03;
        var sc = sol.shadow.camera;
        sc.left = sc.bottom = -36; sc.right = sc.top = 36;
        sc.near = 8; sc.far = 190; sc.updateProjectionMatrix();
      }
      originais = {
        fog: cena.fog, background: cena.background,
        solIntensidade: sol ? sol.intensity : 0,
        hemisferioIntensidade: hemisferio ? hemisferio.intensity : 0,
        sombras: renderer.shadowMap.enabled
      };
      var preenchimento = new THREE.DirectionalLight(0xbcd8f2, .38);
      preenchimento.position.set(-40, 34, -26);
      preenchimento.userData.realismo = true;
      cena.add(preenchimento); adicionados.push(preenchimento);
      cena.fog = new THREE.FogExp2(0xc4dcee, .0026);
      cena.background = new THREE.Color(0x6ba8dd); // seguranca se o domo falhar
      if (estado.tier > 0) ambientePBR();
      fazerCeu(dirSol);
      fazerNuvens();
      fazerParticulas();
      fazerMatoEArvores();
      converterCena();
      estado.ativo = true;
      aplicarTier();
      fazerBotao();
    }

    function desligarCamada() {
      // aparelho nao aguentou nem o leve: devolve o jogo original inteiro
      try {
        cena.traverse(function (obj) {
          if (!obj.isMesh) return;
          var mats = Array.isArray(obj.material) ? obj.material : [obj.material];
          var volta = mats.map(function (m) {
            return (m && m.userData && m.userData.original) || m;
          });
          obj.material = Array.isArray(obj.material) ? volta : volta[0];
        });
        adicionados.forEach(function (o) { cena.remove(o); });
        if (originais) {
          cena.fog = originais.fog; cena.background = originais.background;
          if (sol) sol.intensity = originais.solIntensidade;
          if (hemisferio) hemisferio.intensity = originais.hemisferioIntensidade;
          renderer.shadowMap.enabled = originais.sombras;
        }
        cena.environment = null;
        renderer.toneMapping = THREE.NoToneMapping;
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, toque ? 1.25 : 1.6));
        canvas.style.filter = '';
        if (botao && botao.parentNode) botao.parentNode.removeChild(botao);
      } catch (e) {}
      estado.ativo = false; estado.desligado = true;
      renderer.render = renderOriginal;
    }

    function atualizar(cam) {
      quadro++;
      var agora = performance.now();
      var dtBruto = agora - ultimo;
      var dt = Math.min(100, dtBruto); ultimo = agora;
      emaDt = emaDt * .94 + Math.min(2000, dtBruto) * .06;
      estado.fps = 1000 / Math.max(1, emaDt);
      var t = (agora - inicio) / 1000;
      // watchdog: quadro muito lento derruba a qualidade na hora;
      // se nem o leve anda no menu, desliga a camada e o jogo original volta
      if (dtBruto > 300) contadorLento++; else contadorLento = Math.max(0, contadorLento - 1);
      var emJogo = window.__teste3 && window.__teste3.E &&
                   window.__teste3.E.modo === 'jogando';
      if (dtBruto > 2500) contadorCritico++; else contadorCritico = 0;
      if (estado.modo === 'auto' && estado.tier === 0 &&
          (contadorCritico >= 2 || (contadorCritico >= 1 && !emJogo))) {
        desligarCamada();
        return;
      }
      if (estado.modo === 'auto' && contadorLento >= 3 && estado.tier > 0) {
        estado.tier = 0; contadorLento = 0; aplicarTier();
      }

      if (ceu && cam) ceu.position.copy(cam.position);
      if (particulas && particulas.visible)
        particulas.material.uniforms.uTempo.value = t;
      for (var i = 0; i < nuvens.length; i++) {
        var n = nuvens[i];
        if (!n.visible) continue;
        n.position.x += n.userData.velocidade * dt / 1000;
        if (n.position.x > 205) n.position.x = -205;
      }
      // sombra acompanha o jogador (snap evita tremulação)
      if (sol && renderer.shadowMap.enabled) {
        var foco = (window.__teste3 && window.__teste3.P) || null;
        var fx = foco ? Math.round(foco.x * 2) / 2 : 0;
        var fz = foco ? Math.round(foco.z * 2) / 2 : 0;
        sol.position.set(fx + 34, 66, fz + 23);
        sol.target.position.set(fx, 0, fz);
        sol.target.updateMatrixWorld();
      }
      // foco novo criado no meio da missão também vira PBR
      if (quadro % 45 === 0) converterCena();

      // desfoque de movimento leve, só em giro rápido e com FPS sobrando
      if (!reduzMovimento && estado.tier > 0 && cam) {
        if (temQuat && dt > 0) {
          var ang = quatAnterior.angleTo(cam.quaternion);
          var vel = ang / (dt / 1000); // rad/s
          var alvo = estado.fps > 34 ? Math.min(1.3, Math.max(0, (vel - .55) * .85)) : 0;
          borrao += (alvo - borrao) * (alvo > borrao ? .5 : .12);
          if (borrao < .04) borrao = 0;
          var filtro = borrao > 0
            ? 'blur(' + borrao.toFixed(2) + 'px) saturate(1.07) contrast(1.03)' : '';
          if (canvas.style.filter !== filtro) canvas.style.filter = filtro;
        }
        quatAnterior.copy(cam.quaternion); temQuat = true;
      }

      // adaptação: só durante a partida (menu roda a meio quadro de propósito)
      var jogando = window.__teste3 && window.__teste3.E &&
                    window.__teste3.E.modo === 'jogando';
      var fpsEfetivo = jogando ? estado.fps : estado.fps * 2;
      if (estado.modo === 'auto' && agora - avaliacaoEm > 3000) {
        avaliacaoEm = agora;
        if (fpsEfetivo < 27 && estado.tier > 0) {
          estado.tier--; boasSeguidas = 0; aplicarTier();
        } else if (fpsEfetivo > 50 && estado.tier < estado.tierMax) {
          if (++boasSeguidas >= 2) { estado.tier++; boasSeguidas = 0; aplicarTier(); }
        } else boasSeguidas = 0;
      }
    }
  }
})();
