#!/usr/bin/env python3
"""Gera praticas/avatar-3d.html (avatar 3D do Serufo com Three.js) a partir do molde da Consultoria.

Uso (na raiz do repositório):
  python3 gerar_avatar_3d.py
  python3 gerar_sitemap.py

O modelo fica em assets/avatar-3d/avatar.glb. Para trocar o avatar, basta
substituir esse arquivo por outro GLB (por exemplo, gerado de uma imagem em
Meshy, Tripo ou Hunyuan3D) e ajustar MODELO abaixo (crédito e licença).
Página só em português (idiomas enxutos, decisão de 22/12/2026).
"""
import os, re

RAIZ = os.path.dirname(os.path.abspath(__file__))
URL = 'https://serufo.github.io/praticas/avatar-3d.html'
TITULO = 'Meu avatar em 3D no navegador, com Three.js | Práticas | Serufo'
DESCRICAO = ('Demonstração de 3D na web: o avatar do Serufo em 3D, feito com Three.js e '
             'hospedado no GitHub Pages. Gire com o dedo e veja como a tecnologia funciona.')
THREE_VERSAO = '0.170.0'
# Informações do modelo exibidas na página. Troque quando o GLB vier de outra ferramenta.
MODELO = {
    'arquivo': '../assets/avatar-3d/avatar-trellis.glb',
    'origem': 'Versão provisória, esculpida em código com o próprio Three.js a partir do avatar realista do Gemini.',
    'credito': '',
}

CSS = """
  .palco{position:relative;background:radial-gradient(120% 90% at 50% 20%,rgba(59,130,246,.10),transparent 60%),var(--card);
    border:1px solid var(--border);border-radius:20px;box-shadow:var(--shadow-lg);overflow:hidden;aspect-ratio:4/5;max-height:78vh;width:100%;
    touch-action:none;user-select:none;-webkit-user-select:none}
  @media(min-width:760px){.palco{aspect-ratio:16/11}}
  [data-theme="terminal"] .palco{background:radial-gradient(120% 90% at 50% 20%,rgba(0,255,65,.10),transparent 60%),#050a05;border-color:#1f3a23}
  .palco canvas{display:block;width:100%!important;height:100%!important;cursor:grab}
  .palco canvas:active{cursor:grabbing}
  .palco-aviso{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;
    color:var(--muted);font-size:.95rem;text-align:center;padding:20px;pointer-events:none}
  .palco-aviso .barra{width:180px;height:6px;border-radius:99px;background:var(--border);overflow:hidden}
  .palco-aviso .barra i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--blue),var(--violet));transition:width .2s}
  .palco-aviso img{max-height:70%;border-radius:14px;opacity:.9}
  .palco-dica{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);background:rgba(15,23,42,.72);color:#fff;
    font-size:.82rem;padding:6px 14px;border-radius:99px;pointer-events:none;transition:opacity .6s;white-space:nowrap}
  .palco-dica.some{opacity:0}
  .controles{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
  .controles button{font:inherit;font-weight:600;font-size:.9rem;background:var(--card);color:var(--ink);border:1px solid var(--border);
    border-radius:999px;padding:9px 16px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;transition:var(--transition)}
  .controles button:hover{border-color:var(--secondary);color:var(--secondary)}
  .controles button[aria-pressed="true"]{background:linear-gradient(120deg,var(--blue),var(--violet));color:#fff;border-color:transparent}
  .ficha{margin-top:12px;color:var(--muted);font-size:.9rem}
  .fluxo3d{display:grid;grid-template-columns:repeat(11,auto);align-items:stretch;gap:6px}
  .f3-etapa{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:14px;min-width:0;box-shadow:var(--shadow)}
  .f3-etapa i{font-size:1.25rem;background:linear-gradient(135deg,var(--secondary),var(--accent));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
  .f3-etapa h3{font-size:.98rem;margin:6px 0 4px}
  .f3-etapa p{font-size:.84rem;color:var(--muted);line-height:1.45}
  .f3-etapa .onde{display:inline-block;margin-top:6px;font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--secondary)}
  .fluxo3d-seta{display:flex;align-items:center;justify-content:center;color:var(--muted);font-weight:700}
  @media(max-width:1000px){.fluxo3d{grid-template-columns:1fr}.fluxo3d-seta{transform:rotate(90deg);height:22px}}
  .pecas{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:14px}
  pre.codigo{background:var(--code-bg);border:1px solid var(--border);border-radius:14px;padding:16px;overflow-x:auto;font-size:.84rem;line-height:1.55}
  pre.codigo code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  .texto p,.texto li{max-width:760px}
  .texto p+p{margin-top:10px}
  .texto ul{margin:8px 0 12px 20px}
  .texto li{margin:4px 0}
  .comparar{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:20px;align-items:center}
  @media(max-width:760px){.comparar{grid-template-columns:1fr}}
  .giro{position:relative;height:min(420px,70vh);aspect-ratio:129/288;margin:0 auto;border-radius:16px;overflow:hidden;
    background:url(../assets/avatar-3d/giro.webp) 0 0/3000% 100% no-repeat #d6d6d6;cursor:ew-resize;touch-action:pan-y;border:1px solid var(--border);box-shadow:var(--shadow)}
  .giro-faixa{width:100%;margin-top:10px}
  .giro-legenda{font-size:.85rem;color:var(--muted);text-align:center;margin-top:6px}
  .difs{display:grid;gap:10px}
  .difs div{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:14px 16px;font-size:.93rem}
  .difs strong{display:block;font-family:'Space Grotesk',sans-serif;margin-bottom:2px}
  .hero-duas{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:28px;align-items:center}
  @media(max-width:860px){.hero-duas{grid-template-columns:1fr}}
  .saudacao{margin:0}
  .saudacao video{display:block;width:100%;aspect-ratio:16/9;border-radius:18px;border:1px solid var(--border);box-shadow:var(--shadow-lg);background:#d9d9d9;object-fit:cover}
  .saudacao figcaption{font-size:.82rem;color:var(--muted);margin-top:6px;text-align:center}
  .trellis-video{margin:16px 0 0}
  .trellis-video video{display:block;width:100%;aspect-ratio:2/1;border-radius:16px;border:1px solid var(--border);background:#000;object-fit:cover}
  .trellis-video figcaption{font-size:.85rem;color:var(--muted);margin-top:6px}
  .nota-prov{background:var(--card);border:1px dashed var(--border);border-radius:14px;padding:14px 16px;font-size:.93rem;color:var(--muted);margin-top:14px}
"""

FLUXO = [
    ('fa-image', 'Imagem 2D', 'O avatar nasce de fotos no Gemini: uma imagem de frente, fundo liso.', 'Gemini'),
    ('fa-cube', 'Imagem para 3D', 'Um modelo de IA estima a forma e a textura e devolve uma malha 3D.', 'TRELLIS, Hunyuan3D, Meshy, Tripo'),
    ('fa-file-zipper', 'Arquivo GLB', 'Malha, materiais e texturas num único arquivo, o “JPEG do 3D”.', 'formato glTF'),
    ('fa-code', 'Three.js', 'Monta cena, câmera e luzes, carrega o GLB e trata o toque.', 'JavaScript'),
    ('fa-server', 'GitHub Pages', 'Entrega a página e o GLB como arquivos comuns, sem servidor.', 'grátis'),
    ('fa-mobile-screen', 'Seu navegador', 'A placa de vídeo desenha a cena 60 vezes por segundo (WebGL).', 'celular ou PC'),
]


def fluxo_html():
    partes = []
    for i, (ic, t, p, onde) in enumerate(FLUXO):
        if i:
            partes.append('<div class="fluxo3d-seta" aria-hidden="true">→</div>')
        partes.append(f'<div class="f3-etapa"><i class="fas {ic}" aria-hidden="true"></i><h3>{i + 1}. {t}</h3>'
                      f'<p>{p}</p><span class="onde">{onde}</span></div>')
    return '\n      '.join(partes)


CODIGO = """&lt;script type="importmap"&gt;
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@{V}/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@{V}/examples/jsm/" } }
&lt;/script&gt;
&lt;script type="module"&gt;
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const cena = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, innerWidth / innerHeight, 0.1, 50);
camera.position.set(0, 1, 4);
const render = new THREE.WebGLRenderer({ antialias: true, alpha: true });
render.setSize(innerWidth, innerHeight);
document.body.appendChild(render.domElement);

cena.add(new THREE.HemisphereLight(0xffffff, 0x334155, 1.2));  // luz ambiente
const sol = new THREE.DirectionalLight(0xffffff, 2.5);          // luz principal
sol.position.set(2, 3, 4); cena.add(sol);

new GLTFLoader().load('avatar.glb', gltf =&gt; cena.add(gltf.scene));
const controles = new OrbitControls(camera, render.domElement);  // arrastar e pinçar

render.setAnimationLoop(() =&gt; { controles.update(); render.render(cena, camera); });
&lt;/script&gt;""".replace('{V}', THREE_VERSAO)

VISOR_JS = """
<script type="importmap">
{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@{V}/build/three.module.js",
"three/addons/":"https://cdn.jsdelivr.net/npm/three@{V}/examples/jsm/"}}
</script>
<script type="module">
const palco = document.getElementById('palco');
const aviso = document.getElementById('palcoAviso');
const barra = aviso.querySelector('.barra i');
const texto = aviso.querySelector('span');
const dica = document.getElementById('palcoDica');
const botoes = { girar: document.getElementById('btGirar'), malha: document.getElementById('btMalha'), centro: document.getElementById('btCentro') };
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;

function semWebGL() {
  try { const c = document.createElement('canvas'); return !(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return true; }
}
function mostrarImagem(msg) {
  aviso.innerHTML = '<img src="../assets/404-avatar.webp" alt="Avatar do Serufo em 2D: óculos escuros e jaqueta de couro"><span></span>';
  aviso.querySelector('span').textContent = msg;
}

async function iniciar() {
  if (semWebGL()) { mostrarImagem('Seu navegador não liberou o WebGL, então mostro o avatar em 2D.'); return; }
  let THREE, GLTFLoader, OrbitControls, RoomEnvironment, MeshoptDecoder, toCreasedNormals;
  try {
    THREE = await import('three');
    ({ GLTFLoader } = await import('three/addons/loaders/GLTFLoader.js'));
    ({ OrbitControls } = await import('three/addons/controls/OrbitControls.js'));
    ({ RoomEnvironment } = await import('three/addons/environments/RoomEnvironment.js'));
    ({ MeshoptDecoder } = await import('three/addons/libs/meshopt_decoder.module.js'));
    ({ toCreasedNormals } = await import('three/addons/utils/BufferGeometryUtils.js'));
  } catch (e) { mostrarImagem('Não consegui carregar o Three.js agora. Tente recarregar a página.'); return; }

  const render = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  render.setPixelRatio(Math.min(devicePixelRatio, 2));
  render.toneMapping = THREE.ACESFilmicToneMapping;
  render.outputColorSpace = THREE.SRGBColorSpace;
  render.shadowMap.enabled = true;
  palco.prepend(render.domElement);
  render.domElement.setAttribute('aria-label', 'Avatar do Serufo em 3D. Arraste para girar e pince para aproximar.');
  render.domElement.setAttribute('role', 'img');

  const cena = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(render);
  cena.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  cena.environmentIntensity = 0.55;

  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 50);
  // ALVO e INICIO são recalculados para caber o modelo carregado (busto ou corpo inteiro)
  const ALVO = new THREE.Vector3(0, 0.62, 0);
  const INICIO = new THREE.Vector3(0.9, 1.0, 4.3);
  camera.position.copy(INICIO);

  cena.add(new THREE.HemisphereLight(0xffffff, 0x2b3445, 0.9));
  const sol = new THREE.DirectionalLight(0xffffff, 2.4);
  sol.position.set(2.5, 4, 3.5); sol.castShadow = true; sol.shadow.mapSize.set(1024, 1024);
  sol.shadow.camera.left = -2; sol.shadow.camera.right = 2; sol.shadow.camera.top = 2; sol.shadow.camera.bottom = -2;
  cena.add(sol);
  const contra = new THREE.DirectionalLight(0x8b5cf6, 1.6); contra.position.set(-3, 2, -3); cena.add(contra);
  const contra2 = new THREE.DirectionalLight(0x3b82f6, 1.2); contra2.position.set(3, 1, -2.5); cena.add(contra2);

  const chao = new THREE.Mesh(new THREE.CircleGeometry(1.6, 48), new THREE.ShadowMaterial({ opacity: 0.22 }));
  chao.rotation.x = -Math.PI / 2; chao.position.y = -0.86; chao.receiveShadow = true; cena.add(chao);

  const controles = new OrbitControls(camera, render.domElement);
  controles.target.copy(ALVO);
  controles.enableDamping = true; controles.dampingFactor = 0.08;
  controles.enablePan = false;
  controles.minDistance = 2.2; controles.maxDistance = 7;
  controles.minPolarAngle = 0.35; controles.maxPolarAngle = 1.75;
  controles.autoRotate = !calmo; controles.autoRotateSpeed = 1.6;
  controles.update();
  botoes.girar.setAttribute('aria-pressed', String(controles.autoRotate));

  let cabeca = null, malhas = [], atual = null, primeira = true;
  const carregador = new GLTFLoader();
  carregador.setMeshoptDecoder(MeshoptDecoder);
  const cache = {};
  function enquadrar(m) {
    // enquadra qualquer GLB: altura 1,8, apoiado no chão, câmera na distância certa
    const caixa = new THREE.Box3().setFromObject(m), tam = caixa.getSize(new THREE.Vector3());
    const esc = 1.8 / tam.y; m.scale.multiplyScalar(esc);
    caixa.setFromObject(m); const centro = caixa.getCenter(new THREE.Vector3());
    m.position.x -= centro.x; m.position.z -= centro.z; m.position.y += chao.position.y - caixa.min.y;
    caixa.setFromObject(m);
    const corpoInteiro = tam.y / Math.max(tam.x, tam.z) > 2.2;
    m.userData.alvo = caixa.getCenter(new THREE.Vector3());
    if (!corpoInteiro) m.userData.alvo.y = caixa.max.y - 0.55;
    m.userData.dist = corpoInteiro ? 4.4 : 3.9;
    m.userData.corpoInteiro = corpoInteiro;
  }
  function mostrarModelo(m) {
    if (atual) cena.remove(atual);
    atual = m; cena.add(m);
    malhas = []; cabeca = null;
    const malha = botoes.malha.getAttribute('aria-pressed') === 'true';
    m.traverse(o => { if (o.isMesh) { o.castShadow = true; o.material.wireframe = malha; malhas.push(o); } if (o.name === 'Cabeca') cabeca = o; });
    ALVO.copy(m.userData.alvo);
    const d = m.userData.dist;
    INICIO.set(d * 0.2, ALVO.y + 0.35, d);
    controles.minDistance = m.userData.corpoInteiro ? 1.1 : 2.2;
    controles.maxDistance = d * 1.6;
    controles.enablePan = m.userData.corpoInteiro; controles.screenSpacePanning = true;
    camera.position.copy(INICIO); controles.target.copy(ALVO); controles.update();
    document.querySelectorAll('[data-modelo]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.modelo === m.userData.url)));
  }
  function carregar(url) {
    if (cache[url]) { mostrarModelo(cache[url]); return; }
    carregador.load(url, gltf => {
      const m = gltf.scene; m.userData.url = url;
      // modelos sem normais (TRELLIS): normais suaves calculadas aqui, juntando as costuras da textura
      m.traverse(o => { if (o.isMesh && !o.geometry.attributes.normal) { o.geometry = toCreasedNormals(o.geometry, Math.PI / 3); o.material.flatShading = false; o.material.needsUpdate = true; } });
      enquadrar(m); cache[url] = m; mostrarModelo(m);
      if (primeira) { primeira = false; aviso.remove(); setTimeout(() => dica.classList.add('some'), 4500); }
    }, ev => {
      if (primeira && ev.total) { const p = Math.round(ev.loaded / ev.total * 100); barra.style.width = p + '%'; texto.textContent = 'Carregando o avatar… ' + p + '%'; }
    }, () => { if (primeira) mostrarImagem('Não consegui carregar o modelo 3D agora. Tente recarregar a página.'); });
  }
  document.querySelectorAll('[data-modelo]').forEach(b => b.addEventListener('click', () => carregar(b.dataset.modelo)));
  carregar('{MODELO}');

  function ajustar() {
    const w = palco.clientWidth, h = palco.clientHeight;
    render.setSize(w, h, false); camera.aspect = w / h;
    camera.fov = w / h < 0.9 ? 38 : 32; camera.updateProjectionMatrix();
  }
  new ResizeObserver(ajustar).observe(palco); ajustar();

  // botões
  botoes.girar.addEventListener('click', () => {
    controles.autoRotate = !controles.autoRotate;
    botoes.girar.setAttribute('aria-pressed', String(controles.autoRotate));
  });
  botoes.malha.addEventListener('click', () => {
    const ligar = botoes.malha.getAttribute('aria-pressed') !== 'true';
    malhas.forEach(o => { o.material.wireframe = ligar; });
    botoes.malha.setAttribute('aria-pressed', String(ligar));
  });
  botoes.centro.addEventListener('click', () => { camera.position.copy(INICIO); controles.target.copy(ALVO); controles.update(); });
  render.domElement.addEventListener('pointerdown', () => dica.classList.add('some'), { once: true });

  // só desenha quando o palco está na tela e a aba está aberta
  let visivel = true;
  new IntersectionObserver(([e]) => { visivel = e.isIntersecting; }).observe(palco);
  const relogio = new THREE.Clock();
  render.setAnimationLoop(() => {
    if (!visivel || document.hidden) return;
    const t = relogio.getElapsedTime();
    if (cabeca && !calmo) { cabeca.rotation.y = Math.sin(t * 0.7) * 0.12; cabeca.rotation.x = Math.sin(t * 0.9) * 0.03; }
    controles.update();
    render.render(cena, camera);
  });
}

// carrega o 3D só quando o palco chega perto da tela
const obs = new IntersectionObserver(es => { if (es[0].isIntersecting) { obs.disconnect(); iniciar(); } }, { rootMargin: '200px' });
obs.observe(palco);
</script>
"""

CONTEUDO = """<main>
  <section class="hero hero-duas">
    <div>
      <div class="kicker">Práticas · Demonstração 3D</div>
      <h1>Meu avatar em 3D, direto no navegador</h1>
      <p>Arraste para girar, pince para aproximar. Esta página mostra como o Three.js desenha um modelo 3D numa página comum, hospedada de graça no GitHub Pages, sem servidor e sem instalar nada.</p>
    </div>
    <figure class="saudacao">
      <video id="saudacao" src="../assets/avatar-3d/saudacao.mp4" poster="../assets/avatar-3d/saudacao.jpg" muted loop playsinline autoplay preload="metadata" aria-label="Meu avatar ajusta os óculos, caminha até a câmera e faz sinal de positivo"></video>
      <figcaption>Vídeo do avatar gerado no Gemini · 3 segundos · 56 KB</figcaption>
    </figure>
  </section>

  <section aria-label="Visualizador 3D" style="margin-top:8px">
    <div class="palco" id="palco">
      <div class="palco-aviso" id="palcoAviso"><div class="barra"><i></i></div><span>Carregando o avatar…</span></div>
      <div class="palco-dica" id="palcoDica"><i class="fas fa-hand-pointer" aria-hidden="true"></i> Arraste para girar · pince para aproximar</div>
    </div>
    <div class="controles">
      <button type="button" data-modelo="../assets/avatar-3d/avatar-trellis.glb" aria-pressed="true"><i class="fas fa-wand-magic-sparkles" aria-hidden="true"></i>IA com textura</button>
      <button type="button" data-modelo="../assets/avatar-3d/avatar-ia.glb" aria-pressed="false"><i class="fas fa-paintbrush" aria-hidden="true"></i>IA pintado</button>
      <button type="button" data-modelo="../assets/avatar-3d/avatar-codigo.glb" aria-pressed="false"><i class="fas fa-code" aria-hidden="true"></i>Feito em código</button>
      <button type="button" id="btGirar" aria-pressed="true"><i class="fas fa-rotate" aria-hidden="true"></i>Girar sozinho</button>
      <button type="button" id="btMalha" aria-pressed="false"><i class="fas fa-border-all" aria-hidden="true"></i>Ver a malha</button>
      <button type="button" id="btCentro"><i class="fas fa-crosshairs" aria-hidden="true"></i>Voltar ao início</button>
    </div>
    <p class="ficha"><strong>IA com textura:</strong> criado no TRELLIS (Microsoft, licença MIT) a partir da imagem de corpo inteiro com óculos, com textura própria; GLB de {TAM_TR}. <strong>IA pintado:</strong> forma criada no Hunyuan3D 2.1 (Tencent) a partir de uma imagem do avatar feita no Gemini, com cores projetadas de quatro imagens do Gemini (frente, costas e os dois perfis); GLB de {TAM_IA}. <strong>Feito em código:</strong> esculpido com o próprio Three.js; GLB de {TAM_COD}. Biblioteca: Three.js {V} (licença MIT).</p>
  </section>

  <section aria-labelledby="t-fluxo">
    <h2 id="t-fluxo">Da imagem ao 3D no seu celular</h2>
    <p class="intro">O caminho tem seis passos. Os três primeiros acontecem uma vez, no computador de quem cria. Os três últimos acontecem a cada visita.</p>
    <div class="fluxo3d" role="list">
      {FLUXO}
    </div>
    <div class="nota-prov"><strong>Sobre os três modelos.</strong> <em>IA com textura</em> veio do TRELLIS: uma imagem entra e sai a forma (6 mil triângulos) com uma imagem de textura que veste o modelo, como um papel de presente; troquei a textura para JPEG e comprimi tudo para 147 KB. <em>IA pintado</em> veio do Hunyuan3D só com a forma (100 mil triângulos); as cores eu coloquei por projeção das imagens de frente, costas e perfis, ponto a ponto. <em>Feito em código</em> não usa IA: o rosto é uma esfera deformada por funções matemáticas. Os botões acima trocam um pelo outro sem recarregar a página.</div>
  </section>

  <section aria-labelledby="t-normais">
    <h2 id="t-normais">Cor e mapa de normais</h2>
    <p class="intro">Junto com o arquivo, o TRELLIS devolve este vídeo de conferência. À esquerda, o modelo com a textura. À direita, o mesmo modelo pintado pela direção de cada parte da superfície: cada cor é um lado para onde a superfície aponta, e é assim que a luz sabe onde bater.</p>
    <figure class="trellis-video">
      <video id="trellisVideo" src="../assets/avatar-3d/trellis-giro.mp4" poster="../assets/avatar-3d/trellis-giro.jpg" muted loop playsinline preload="none" aria-label="Avatar girando duas vezes: à esquerda com a textura, à direita com as cores do mapa de normais"></video>
      <figcaption>Vídeo gerado pelo TRELLIS · 8 segundos · {TAM_VID}</figcaption>
    </figure>
  </section>

  <section aria-labelledby="t-giro">
    <h2 id="t-giro">Giro em vídeo 2D × modelo 3D</h2>
    <p class="intro">Ao lado, um vídeo do avatar gerado no Gemini, cortado em 30 quadros. Arraste sobre ele: parece 3D, mas são só fotos em sequência.</p>
    <div class="comparar">
      <div>
        <div class="giro" id="giro" role="img" aria-label="Avatar de corpo inteiro girando 360 graus, em 30 quadros de vídeo"></div>
        <input class="giro-faixa" id="giroFaixa" type="range" min="0" max="29" value="0" aria-label="Girar o vídeo do avatar">
        <p class="giro-legenda">Vídeo gerado no Gemini · 30 quadros · 96 KB</p>
      </div>
      <div class="difs">
        <div><strong>Vídeo 2D: 30 fotos</strong>Só mostra os ângulos que foram filmados. Não aproxima sem perder nitidez, não muda a luz e não deixa ver de cima.</div>
        <div><strong>Modelo 3D: forma de verdade</strong>Guarda a superfície do objeto. O navegador desenha qualquer ângulo, distância e iluminação, e o mesmo arquivo serve para jogos, realidade aumentada e impressão 3D.</div>
        <div><strong>Do vídeo ao modelo</strong>Quadros de frente, de lado e de costas como estes são a entrada das ferramentas que transformam imagens em 3D (passo 2 do fluxo).</div>
      </div>
    </div>
  </section>

  <section aria-labelledby="t-pecas">
    <h2 id="t-pecas">As cinco peças de uma cena 3D</h2>
    <div class="pecas">
      <div class="cartao"><span class="icone"><i class="fas fa-video" aria-hidden="true"></i></span><h3>Cena e câmera</h3><p>A cena guarda tudo o que existe no mundo 3D. A câmera define de onde olhamos e com que abertura, como uma lente.</p></div>
      <div class="cartao"><span class="icone"><i class="fas fa-shapes" aria-hidden="true"></i></span><h3>Malha</h3><p>Todo objeto é uma malha de triângulos. O botão “Ver a malha” mostra os triângulos: 6 mil no modelo do TRELLIS, 100 mil no do Hunyuan3D e 32 mil no feito em código.</p></div>
      <div class="cartao"><span class="icone"><i class="fas fa-palette" aria-hidden="true"></i></span><h3>Materiais</h3><p>Dizem como a superfície reage à luz. No modelo do TRELLIS, uma imagem de textura veste a malha e o acabamento é fosco, sem brilho de metal; no feito em código, o meio rosto de metal espelha o ambiente e o olho vermelho emite luz própria.</p></div>
      <div class="cartao"><span class="icone"><i class="fas fa-lightbulb" aria-hidden="true"></i></span><h3>Luzes</h3><p>Uma luz principal faz a sombra no chão, uma luz ambiente clareia o rosto e duas luzes coloridas desenham o contorno por trás.</p></div>
      <div class="cartao"><span class="icone"><i class="fas fa-hand-pointer" aria-hidden="true"></i></span><h3>Controles e renderização</h3><p>O OrbitControls traduz o arrastar e a pinça em movimento de câmera. O renderizador WebGL redesenha a cena a cada quadro.</p></div>
    </div>
  </section>

  <section aria-labelledby="t-codigo">
    <h2 id="t-codigo">O código mínimo</h2>
    <p class="intro">Uma página HTML com estas linhas já mostra um modelo GLB que gira com o dedo. Coloque o <code>avatar.glb</code> na mesma pasta e publique no GitHub Pages.</p>
    <pre class="codigo"><code>{CODIGO}</code></pre>
  </section>

  <section class="texto" aria-labelledby="t-pages">
    <h2 id="t-pages">Por que funciona no GitHub Pages</h2>
    <p>O GitHub Pages só entrega arquivos prontos: HTML, JavaScript, imagens e o GLB. Todo o trabalho de desenhar o 3D acontece no navegador de quem visita, então não é preciso servidor, banco de dados nem plano pago.</p>
    <ul>
      <li><strong>Three.js por CDN:</strong> a biblioteca vem do jsDelivr com a versão fixa ({V}), para uma atualização não quebrar a página.</li>
      <li><strong>Arquivo leve:</strong> modelos abaixo de 5 MB abrem bem no celular. Para modelos maiores, a compressão Draco ou Meshopt reduz o GLB em até 90%.</li>
      <li><strong>Economia no celular:</strong> o 3D só carrega quando o visualizador aparece na tela, para de desenhar quando você rola para longe e limita a resolução em telas muito densas.</li>
      <li><strong>Sem WebGL:</strong> se o navegador não liberar a placa de vídeo, a página mostra o avatar em 2D.</li>
    </ul>
  </section>

  <section class="texto" aria-labelledby="t-fontes">
    <h2 id="t-fontes">Para ir além</h2>
    <ul>
      <li><a href="https://threejs.org/docs/" target="_blank" rel="noopener">Documentação do Three.js</a> e <a href="https://threejs.org/examples/" target="_blank" rel="noopener">exemplos oficiais</a>.</li>
      <li><a href="https://www.khronos.org/gltf/" target="_blank" rel="noopener">Formato glTF/GLB</a>, mantido pelo Khronos Group.</li>
      <li><a href="https://gltf-viewer.donmccurdy.com/" target="_blank" rel="noopener">glTF Viewer</a>, para conferir um GLB antes de publicar.</li>
    </ul>
  </section>
</main>"""


GIRO_JS = """
<script>
{
  const tv = document.getElementById('trellisVideo');
  const calmoV = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calmoV) tv.controls = true;
  else new IntersectionObserver(([e]) => { if (e.isIntersecting) tv.play().catch(() => {}); else tv.pause(); }).observe(tv);
  const sv = document.getElementById('saudacao');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { sv.removeAttribute('autoplay'); sv.pause(); sv.controls = true; }
}
{
  const giro = document.getElementById('giro'), faixa = document.getElementById('giroFaixa'), N = 30;
  let q = 0, ativo = false, x0 = 0, q0 = 0, auto = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mostrar = i => { q = ((Math.round(i) % N) + N) % N; giro.style.backgroundPosition = (q / (N - 1) * 100) + '% 0'; faixa.value = q; };
  giro.addEventListener('pointerdown', e => { ativo = true; auto = false; x0 = e.clientX; q0 = q; giro.setPointerCapture(e.pointerId); });
  giro.addEventListener('pointermove', e => { if (ativo) mostrar(q0 - (e.clientX - x0) / 8); });
  giro.addEventListener('pointerup', () => { ativo = false; });
  faixa.addEventListener('input', () => { auto = false; mostrar(+faixa.value); });
  let t = 0;
  const vis = new IntersectionObserver(([e]) => { giro.dataset.vis = e.isIntersecting ? '1' : ''; });
  vis.observe(giro);
  setInterval(() => { if (auto && giro.dataset.vis && !document.hidden) mostrar(q + 1); }, 110);
}
</script>
"""


def tamanho_glb(nome):
    p = os.path.join(RAIZ, 'assets/avatar-3d', nome)
    n = os.path.getsize(p)
    return f'{n / 1024:.0f} KB' if n < 1024 * 1024 else f'{n / 1024 / 1024:.1f} MB'.replace('.', ',')


def gerar():
    molde = open(os.path.join(RAIZ, 'consultoria/index.html'), encoding='utf-8').read()
    molde = re.sub(r'<!--i18n:inicio-->.*?<!--i18n:fim-->', '', molde, flags=re.S)
    cab = molde[:molde.index('<main>')]
    pe = molde[molde.index('</main>') + len('</main>'):]
    cab = cab.replace('https://serufo.github.io/consultoria/', URL)
    cab = re.sub(r'<title>.*?</title>', f'<title>{TITULO}</title>', cab)
    cab = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESCRICAO}">', cab)
    for p in ('og:title', 'twitter:title'):
        cab = re.sub(rf'(<meta (?:property|name)="{p}" content=")[^"]*(">)', lambda m: m.group(1) + 'Meu avatar em 3D no navegador | Serufo' + m.group(2), cab)
    for p in ('og:description', 'twitter:description'):
        cab = re.sub(rf'(<meta (?:property|name)="{p}" content=")[^"]*(">)', lambda m: m.group(1) + DESCRICAO + m.group(2), cab)
    cab = cab.replace('assets/og/consultoria.jpg', 'assets/og/principal.jpg')
    for p in ('og:image:alt', 'twitter:image:alt'):
        cab = re.sub(rf'(<meta (?:property|name)="{p}" content=")[^"]*(">)', r'\g<1>Serufo: IA responsável para saúde e trabalho\2', cab)
    # JSON-LD da Consultoria não vale aqui
    cab = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', cab, flags=re.S)
    cab = cab.replace(' class="active">Consultoria', '>Consultoria')
    cab = cab.replace('<a href="../praticas/">Práticas</a>', '<a href="../praticas/" class="active">Práticas</a>')
    cab = cab.replace('</style>', CSS + '</style>', 1)
    corpo = (CONTEUDO.replace('{FLUXO}', fluxo_html()).replace('{CODIGO}', CODIGO)
             .replace('{ORIGEM}', MODELO['origem']).replace('{CREDITO}', (' ' + MODELO['credito']) if MODELO['credito'] else '')
             .replace('{TAM_IA}', tamanho_glb('avatar-ia.glb')).replace('{TAM_TR}', tamanho_glb('avatar-trellis.glb')).replace('{TAM_VID}', tamanho_glb('trellis-giro.mp4')).replace('{TAM_COD}', tamanho_glb('avatar-codigo.glb')).replace('{V}', THREE_VERSAO))
    visor = GIRO_JS + VISOR_JS.replace('{V}', THREE_VERSAO).replace('{MODELO}', MODELO['arquivo'])
    pe = re.sub(r'<footer>.*?</footer>',
                '<footer>\n  Serufo · Avatar 3D com Three.js · <a href="mailto:serufo@ufmg.br">serufo@ufmg.br</a> · <a href="../">serufo.github.io</a>\n'
                '<div style="font-size:.85rem;opacity:.75;margin-top:6px">Este site usa Google Analytics e Microsoft Clarity para estatísticas de acesso. <a href="../privacidade/" data-privacidade>Política de privacidade</a></div>\n</footer>',
                pe, count=1, flags=re.S)
    pe = pe.replace('</body>', visor + '</body>', 1)
    with open(os.path.join(RAIZ, 'praticas/avatar-3d.html'), 'w', encoding='utf-8') as f:
        f.write(cab + corpo + pe)
    print('praticas/avatar-3d.html')


if __name__ == '__main__':
    gerar()
