// Cabeça esculpida: esfera deformada por funções (mandíbula, nariz, sobrancelha, maçãs do rosto)
// e cascas de cabelo e barba tiradas da mesma superfície.
import * as THREE from 'three';

const g = (x, s) => Math.exp(-(x * x) / (2 * s * s));
const sm = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// deslocamento radial da pele numa direção unitária (nx, ny, nz); nz é a frente
export function relevo(nx, ny, nz) {
  let d = 0;
  const frente = sm(0.2, 0.9, nz);
  // nariz: ponte + ponta
  d += 0.16 * g(nx, 0.07) * g(ny + 0.12, 0.09) * frente;
  d += 0.07 * g(nx, 0.06) * g(ny - 0.05, 0.16) * frente;
  // asas do nariz
  d += 0.035 * (g(nx - 0.1, 0.05) + g(nx + 0.1, 0.05)) * g(ny + 0.17, 0.05) * frente;
  // arco das sobrancelhas
  d += 0.035 * g(ny - 0.27, 0.06) * g(Math.abs(nx) - 0.3, 0.2) * frente;
  // órbitas dos olhos
  d -= 0.03 * g(Math.abs(nx) - 0.32, 0.09) * g(ny - 0.13, 0.07) * frente;
  // maçãs do rosto
  d += 0.03 * g(Math.abs(nx) - 0.55, 0.12) * g(ny + 0.02, 0.1) * sm(0, 0.7, nz);
  // lábios e queixo
  d += 0.025 * g(nx, 0.14) * g(ny + 0.43, 0.04) * frente;
  d += 0.02 * g(nx, 0.12) * g(ny + 0.5, 0.03) * frente;
  d += 0.05 * g(nx, 0.18) * g(ny + 0.72, 0.1) * frente;
  return d;
}

export function formaPele(nx, ny, nz) {
  const r = 0.3 * (1 + relevo(nx, ny, nz));
  let x = nx * r * 0.84, y = ny * r * 1.1, z = nz * r * 0.97;
  // mandíbula afinando para o queixo
  const baixo = sm(0.0, -0.9, ny);
  x *= 1 - 0.17 * baixo - 0.12 * baixo * baixo * baixo;
  z *= 1 - 0.12 * baixo * sm(0.3, -0.5, nz);
  // nuca mais cheia, testa um pouco inclinada
  if (nz < 0) z *= 1 + 0.08 * sm(0.0, -0.8, nz) * sm(-0.5, 0.4, ny);
  z -= 0.02 * sm(0.5, 0.95, ny) * sm(0.3, 0.9, nz);
  return new THREE.Vector3(x, y, z);
}

function esfera(seg) {
  const geo = new THREE.SphereGeometry(1, seg * 2, seg);
  geo.deleteAttribute('uv');
  return geo;
}

// tira os vértices que nenhum triângulo usa e as anotações internas (arquivo menor)
function compactar(geo) {
  const idx = geo.index.array, mapa = new Map(), novos = [];
  const attrs = Object.keys(geo.attributes);
  const dados = Object.fromEntries(attrs.map(k => [k, []]));
  for (const i of idx) {
    if (!mapa.has(i)) {
      mapa.set(i, mapa.size);
      for (const k of attrs) { const a = geo.attributes[k]; for (let c = 0; c < a.itemSize; c++) dados[k].push(a.array[i * a.itemSize + c]); }
    }
    novos.push(mapa.get(i));
  }
  const out = new THREE.BufferGeometry();
  for (const k of attrs) out.setAttribute(k, new THREE.Float32BufferAttribute(dados[k], geo.attributes[k].itemSize));
  out.setIndex(novos);
  return out;
}

function deformar(geo, f) {
  const p = geo.attributes.position, v = new THREE.Vector3();
  geo.userData.dir = [];
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).normalize();
    geo.userData.dir.push(v.clone());
    const w = f(v.x, v.y, v.z);
    p.setXYZ(i, w.x, w.y, w.z);
  }
  p.needsUpdate = true;
  geo.computeVertexNormals();
  return geo;
}

// recorta da esfera só os triângulos cuja direção está na região
function recortar(geo, dentro) {
  const p = geo.attributes.position, idx = geo.index.array, v = new THREE.Vector3(), ok = [];
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).normalize(); ok.push(dentro(v.x, v.y, v.z)); }
  const novo = [];
  for (let t = 0; t < idx.length; t += 3) if (ok[idx[t]] && ok[idx[t + 1]] && ok[idx[t + 2]]) novo.push(idx[t], idx[t + 1], idx[t + 2]);
  geo.setIndex(novo);
  return geo;
}

export function pesoBarba(nx, ny, nz) {
  const linha = -0.02 - 0.18 * sm(0.3, 0.95, nz);
  let w = sm(0.0, 0.09, linha - ny) * sm(-0.35, -0.1, nz);
  w *= 1 - g(nx, 0.11) * g(ny + 0.1, 0.11) * sm(0.2, 0.9, nz);          // nariz limpo
  w *= 1 - 0.85 * g(nx, 0.15) * g(ny + 0.45, 0.03) * sm(0.5, 0.9, nz);  // lábios
  w = Math.max(w, 0.9 * g(nx, 0.13) * g(ny + 0.36, 0.035) * sm(0.5, 0.9, nz)); // bigode
  return Math.min(1, w);
}
export function pele() {
  const geo = deformar(esfera(64), formaPele);
  const p = geo.attributes.position, cor = [], v = new THREE.Vector3();
  const tom = new THREE.Color(0xcf9a7c), pelo = new THREE.Color(0x4a3426), ferida = new THREE.Color(0x8a2a22), labio = new THREE.Color(0xb06a58), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).normalize();
    // usa a direção original (antes da deformação) recalculada pelo ângulo da esfera
    const u = geo.userData.dir[i];
    const wl = g(u.x, 0.12) * g(u.y + 0.45, 0.035) * sm(0.5, 0.9, u.z) * 0.8;
    c.copy(tom).lerp(labio, wl).lerp(pelo, pesoBarba(u.x, u.y, u.z) * 0.6).lerp(ferida, pesoFerida(u.x, u.y, u.z) * 0.8);
    cor.push(c.r, c.g, c.b);
  }
  geo.setAttribute('color', new THREE.Float32BufferAttribute(cor, 3));
  return compactar(geo);
}
export function placa() {
  const geo = recortar(esfera(64), (nx, ny, nz) => nx > 0.5 && nx < 0.8 && ny > 0.14 && ny < 0.34 && nz > 0.2);
  return compactar(deformar(geo, (nx, ny, nz) => { const b = formaPele(nx, ny, nz); return b.add(b.clone().normalize().multiplyScalar(0.004)); }));
}

// linha do cabelo: alto na testa, desce nas laterais e atrás
const linhaCabelo = (nx, ny, nz) => ny - (0.42 * sm(0.0, 0.85, nz) + 0.12 * (1 - sm(0.0, 0.85, nz)) - 0.4 * sm(0.0, -0.9, nz));
export function cabelo() {
  return compactar(cabeloBruto());
}
function cabeloBruto() {
  const geo = recortar(esfera(64), (nx, ny, nz) => linhaCabelo(nx, ny, nz) > -0.06 && !(Math.abs(nx) > 0.8 && ny < 0.25 && ny > -0.25 && nz > -0.35));
  return deformar(geo, (nx, ny, nz) => {
    const base = formaPele(nx, ny, nz);
    const borda = sm(-0.06, 0.16, linhaCabelo(nx, ny, nz));
    // volume: mais no alto e um topete na frente, ondas
    let t = -0.012 + 0.018 * borda + borda * (0.012 + 0.018 * sm(0.3, 1, ny) + 0.025 * g(nx, 0.35) * g(ny - 0.72, 0.18) * sm(-0.1, 0.6, nz));
    t += borda * 0.007 * Math.sin(nx * 18 + ny * 6) * Math.sin(nz * 14 + ny * 9);
    const n = base.clone().normalize();
    return base.add(n.multiplyScalar(t));
  });
}

// barba curta: bochechas baixas, mandíbula, queixo e bigode, sem cobrir o nariz e os lábios
const naBarba = (nx, ny, nz) => {
  const linha = -0.02 - 0.18 * sm(0.3, 0.95, nz);   // sobe perto da orelha, desce perto do nariz
  const nariz = g(nx, 0.11) * g(ny + 0.1, 0.13) * sm(0.2, 0.9, nz);
  const labio = g(nx, 0.16) * g(ny + 0.45, 0.035) * sm(0.5, 0.9, nz);
  return ny < linha && nz > -0.25 && nariz < 0.25 && labio < 0.5 && ny > -0.98;
};
export function barba() {
  const geo = recortar(esfera(48), naBarba);
  return deformar(geo, (nx, ny, nz) => {
    const base = formaPele(nx, ny, nz);
    const n = base.clone().normalize();
    return base.add(n.multiplyScalar(0.007));
  });
}

// borda do metal: um pouco depois do meio do rosto, recortada de forma irregular
const bordaMetal = (nx, ny, nz) => 0.1 + 0.035 * Math.sin(ny * 23) + 0.025 * Math.sin(ny * 51 + 1.3) - 0.05 * sm(0.2, -0.6, ny);
export function naMetal(nx, ny, nz) {
  return nx > bordaMetal(nx, ny, nz) && ny < 0.6 && ny > -0.82 && nz > -0.15 && !(nx > 0.85 && ny < 0.25 && ny > -0.3);
}
export function metade() {
  const geo = recortar(esfera(64), naMetal);
  return compactar(deformar(geo, (nx, ny, nz) => {
    const b = formaPele(nx, ny, nz);
    // placas: pequenos degraus para parecer peças
    const degrau = 0.004 + 0.003 * (Math.sin(ny * 30) > 0.6 ? 1 : 0) + 0.002 * (Math.sin(nx * 40 + ny * 8) > 0.7 ? 1 : 0);
    return b.add(b.clone().normalize().multiplyScalar(degrau));
  }));
}
// faixa de pele rasgada (avermelhada) junto à borda
export function pesoFerida(nx, ny, nz) {
  if (ny > 0.62 || ny < -0.85 || nz < -0.15) return 0;
  const d = nx - bordaMetal(nx, ny, nz);
  return d < 0 ? g(d, 0.03) : 0;
}
