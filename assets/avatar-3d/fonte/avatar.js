// Avatar estilizado do Serufo montado com formas do Three.js (modelo provisório).
// Gera um THREE.Group; o build.mjs exporta para GLB.
import * as THREE from 'three';
import { pele as peleGeo, cabelo as cabeloGeo, metade as metadeGeo, formaPele } from './cabeca.js';

export function montarAvatar() {
  const g = new THREE.Group();
  g.name = 'AvatarSerufo';

  const pele = new THREE.MeshStandardMaterial({ color: 0xcf9a7c, roughness: 0.6, name: 'Pele' });
  const cabelo = new THREE.MeshStandardMaterial({ color: 0x2e2019, roughness: 0.85, name: 'Cabelo' });
  const barba = new THREE.MeshStandardMaterial({ color: 0x6b4a35, roughness: 1, name: 'Barba' });
  const couro = new THREE.MeshStandardMaterial({ color: 0x8d8c88, roughness: 0.88, metalness: 0, name: 'Blazer' });
  const lapela = new THREE.MeshStandardMaterial({ color: 0x85847f, roughness: 0.8, metalness: 0, name: 'Lapela' });
  const camiseta = new THREE.MeshStandardMaterial({ color: 0xf1efea, roughness: 0.95, name: 'Camiseta' });
  const metal = new THREE.MeshStandardMaterial({ color: 0xc9ccd1, roughness: 0.28, metalness: 1, name: 'Metal' });
  const lente = new THREE.MeshStandardMaterial({ color: 0x1d2a35, roughness: 0.04, metalness: 1, name: 'Lente' });
  const boca = new THREE.MeshStandardMaterial({ color: 0xb8735f, roughness: 0.7, name: 'Boca' });

  const add = (geo, mat, pos, rot, esc, nome) => {
    const m = new THREE.Mesh(geo, mat);
    if (pos) m.position.set(...pos);
    if (rot) m.rotation.set(...rot);
    if (esc) m.scale.set(...esc);
    if (nome) m.name = nome;
    g.add(m);
    return m;
  };

  // ---------- Tronco e jaqueta ----------
  const tronco = new THREE.LatheGeometry([
    new THREE.Vector2(0.0, -0.95), new THREE.Vector2(0.62, -0.95), new THREE.Vector2(0.66, -0.55),
    new THREE.Vector2(0.68, -0.2), new THREE.Vector2(0.66, 0.05), new THREE.Vector2(0.55, 0.2),
    new THREE.Vector2(0.3, 0.28), new THREE.Vector2(0.0, 0.3)
  ], 32);
  add(tronco, couro, [0, 0, 0], null, [1, 1, 0.6], 'Jaqueta');
  // ombros
  add(new THREE.SphereGeometry(0.22, 24, 16), couro, [-0.56, 0.08, 0], null, [1, 0.8, 0.95], 'OmbroE');
  add(new THREE.SphereGeometry(0.22, 24, 16), couro, [0.56, 0.08, 0], null, [1, 0.8, 0.95], 'OmbroD');
  // braços (partes de cima)
  add(new THREE.CylinderGeometry(0.17, 0.15, 0.85, 20), couro, [-0.68, -0.35, 0], [0, 0, -0.08], null, 'BracoE');
  add(new THREE.CylinderGeometry(0.17, 0.15, 0.85, 20), couro, [0.68, -0.35, 0], [0, 0, 0.08], null, 'BracoD');

  // camiseta preta no decote em V
  const v = new THREE.Shape();
  v.moveTo(-0.2, 0.26); v.lineTo(0.2, 0.26); v.lineTo(0.06, -0.75); v.lineTo(-0.06, -0.75); v.closePath();
  add(new THREE.ShapeGeometry(v), camiseta, [0, 0, 0.405], [-0.04, 0, 0], null, 'Camiseta');

  // lapelas
  const lap = new THREE.Shape();
  lap.moveTo(0, 0); lap.lineTo(0.2, 0.02); lap.lineTo(0.3, -0.2); lap.lineTo(0.12, -0.55); lap.lineTo(0.03, -0.5); lap.closePath();
  const lapGeo = new THREE.ExtrudeGeometry(lap, { depth: 0.02, bevelEnabled: false });
  add(lapGeo, lapela, [0.17, 0.24, 0.375], [-0.08, 0.42, 0.12], null, 'LapelaD');
  add(lapGeo, lapela, [-0.17, 0.24, 0.375], [-0.08, Math.PI - 0.42, -0.12], [1, 1, -1], 'LapelaE');

  // gola redonda da camiseta
  add(new THREE.TorusGeometry(0.18, 0.022, 10, 36), camiseta, [0, 0.3, 0.0], [Math.PI / 2 - 0.12, 0, 0], [1, 0.85, 1], 'GolaCamiseta');

  // ---------- Pescoço e cabeça ----------
  add(new THREE.CylinderGeometry(0.15, 0.175, 0.26, 24), pele, [0, 0.39, 0], null, null, 'Pescoco');
  add(new THREE.CylinderGeometry(0.012, 0.012, 0.18, 10), metal, [0.1, 0.4, 0.1], [0.15, 0, 0.1], null, 'Pistao');
  const cabeca = new THREE.Group(); cabeca.name = 'Cabeca'; cabeca.position.set(0, 0.77, 0.02); cabeca.scale.setScalar(1.22); g.add(cabeca);
  const addC = (geo, mat, pos, rot, esc, nome) => {
    const m = new THREE.Mesh(geo, mat);
    if (pos) m.position.set(...pos);
    if (rot) m.rotation.set(...rot);
    if (esc) m.scale.set(...esc);
    if (nome) m.name = nome;
    cabeca.add(m);
    return m;
  };
  addC(peleGeo(), new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: 0.6, name: 'PeleRosto' }), [0, 0, 0], null, null, 'Rosto');
  // orelhas
  const orelha = new THREE.SphereGeometry(0.066, 16, 12);
  addC(orelha, pele, [-0.24, 0.0, -0.025], [0, -0.35, 0], [0.4, 1, 0.68], 'OrelhaE');
  addC(orelha, pele, [0.24, 0.0, -0.025], [0, 0.35, 0], [0.4, 1, 0.68], 'OrelhaD');
  addC(cabeloGeo(), cabelo, null, null, null, 'Cabelo');
  // lábio de cima e boca (meio sorriso)
  const lp = formaPele(0, -0.45, Math.sqrt(1 - 0.45 * 0.45));
  addC(new THREE.TorusGeometry(0.05, 0.007, 8, 24, Math.PI * 0.75), boca, [0.006, lp.y + 0.03, lp.z - 0.006], [0, 0, Math.PI * 1.13], [1, 0.55, 1], 'Sorriso');
  // metade de metal (lado direito do rosto dele)
  addC(metadeGeo(), metal, null, null, null, 'MeioRostoMetal');

  // olhos: o humano à esquerda dele (-x), o vermelho no lado de metal (+x)
  const olhoHumano = formaPele(-0.32, 0.13, Math.sqrt(1 - 0.32 * 0.32 - 0.13 * 0.13));
  const olhoMetal = formaPele(0.32, 0.13, Math.sqrt(1 - 0.32 * 0.32 - 0.13 * 0.13));
  const branco = new THREE.MeshStandardMaterial({ color: 0xf3efe9, roughness: 0.25, name: 'Esclera' });
  const iris = new THREE.MeshStandardMaterial({ color: 0x6f8796, roughness: 0.3, name: 'Iris' });
  const pupila = new THREE.MeshStandardMaterial({ color: 0x0b0b0b, roughness: 0.2, name: 'Pupila' });
  const vermelho = new THREE.MeshStandardMaterial({ color: 0xff2a1a, emissive: 0xff1a0a, emissiveIntensity: 3, roughness: 0.2, name: 'OlhoVermelho' });
  const zh = olhoHumano.z - 0.016;
  addC(new THREE.SphereGeometry(0.031, 24, 16), branco, [olhoHumano.x, olhoHumano.y, zh], null, null, 'OlhoE');
  addC(new THREE.CircleGeometry(0.0145, 24), iris, [olhoHumano.x, olhoHumano.y, zh + 0.0312], null, null, 'IrisE');
  addC(new THREE.CircleGeometry(0.006, 16), pupila, [olhoHumano.x, olhoHumano.y, zh + 0.0316], null, null, 'PupilaE');
  // pálpebra de cima
  addC(new THREE.SphereGeometry(0.0335, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.36), new THREE.MeshStandardMaterial({ color: 0xc08a6c, roughness: 0.6, name: 'Palpebra' }),
    [olhoHumano.x, olhoHumano.y, zh], [0.35, 0, 0], null, 'PalpebraE');
  // olho vermelho com anel mecânico
  const zm = olhoMetal.z - 0.012;
  addC(new THREE.TorusGeometry(0.036, 0.009, 10, 32), metal, [olhoMetal.x, olhoMetal.y, zm + 0.02], null, null, 'AnelOlho');
  addC(new THREE.SphereGeometry(0.027, 24, 16), vermelho, [olhoMetal.x, olhoMetal.y, zm], null, null, 'OlhoVermelho');
  // sobrancelha do lado humano
  addC(new THREE.BoxGeometry(0.07, 0.012, 0.012), cabelo, [olhoHumano.x - 0.003, olhoHumano.y + 0.042, olhoHumano.z - 0.004], [0, 0.25, -0.08], null, 'Sobrancelha');

  g.position.y = 0.1;
  return g;
}
