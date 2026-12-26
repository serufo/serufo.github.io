// Avatar estilizado do Serufo montado com formas do Three.js (modelo provisório).
// Gera um THREE.Group; o build.mjs exporta para GLB.
import * as THREE from 'three';

export function montarAvatar() {
  const g = new THREE.Group();
  g.name = 'AvatarSerufo';

  const pele = new THREE.MeshStandardMaterial({ color: 0xd9a27c, roughness: 0.62, name: 'Pele' });
  const cabelo = new THREE.MeshStandardMaterial({ color: 0x4a2e1d, roughness: 0.85, name: 'Cabelo' });
  const barba = new THREE.MeshStandardMaterial({ color: 0x6b4a35, roughness: 1, name: 'Barba' });
  const couro = new THREE.MeshStandardMaterial({ color: 0x1b1b1e, roughness: 0.32, metalness: 0.15, name: 'Couro' });
  const lapela = new THREE.MeshStandardMaterial({ color: 0x232328, roughness: 0.25, metalness: 0.2, name: 'Lapela' });
  const camiseta = new THREE.MeshStandardMaterial({ color: 0x0e0e10, roughness: 0.95, name: 'Camiseta' });
  const metal = new THREE.MeshStandardMaterial({ color: 0xcfd3d8, roughness: 0.22, metalness: 1, name: 'Metal' });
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
  add(lapGeo, lapela, [0.17, 0.24, 0.385], [-0.08, 0.32, 0.12], null, 'LapelaD');
  add(lapGeo, lapela, [-0.17, 0.24, 0.385], [-0.08, Math.PI - 0.32, -0.12], [1, 1, -1], 'LapelaE');
  // gola alta da jaqueta
  add(new THREE.CylinderGeometry(0.21, 0.26, 0.14, 28, 1, true, Math.PI * 0.62, Math.PI * 1.76), couro, [0, 0.33, -0.01], null, null, 'Gola');

  // zíper diagonal e botões de pressão
  add(new THREE.BoxGeometry(0.016, 0.7, 0.01), metal, [0.2, -0.47, 0.392], [0, 0, 0.12], null, 'Ziper');
  add(new THREE.BoxGeometry(0.012, 0.2, 0.01), metal, [0.4, -0.3, 0.33], [0, 0.6, 0.5], null, 'ZiperBolso');
  for (const [x, y] of [[0.43, 0.02], [-0.43, 0.02], [0.27, -0.34], [-0.27, -0.34]]) {
    add(new THREE.SphereGeometry(0.022, 12, 8), metal, [x, y, x === 0.43 || x === -0.43 ? 0.37 : 0.41], null, null, 'Botao');
  }

  // ---------- Pescoço e cabeça ----------
  add(new THREE.CylinderGeometry(0.14, 0.16, 0.3, 20), pele, [0, 0.42, 0], null, null, 'Pescoco');
  const cabeca = new THREE.Group(); cabeca.name = 'Cabeca'; cabeca.position.set(0, 0.84, 0.02); cabeca.scale.setScalar(1.22); g.add(cabeca);
  const addC = (geo, mat, pos, rot, esc, nome) => {
    const m = new THREE.Mesh(geo, mat);
    if (pos) m.position.set(...pos);
    if (rot) m.rotation.set(...rot);
    if (esc) m.scale.set(...esc);
    if (nome) m.name = nome;
    cabeca.add(m);
    return m;
  };
  addC(new THREE.SphereGeometry(0.3, 32, 24), pele, [0, 0, 0], null, [0.86, 1.08, 0.95], 'Rosto');
  // orelhas
  addC(new THREE.SphereGeometry(0.06, 16, 12), pele, [-0.255, -0.01, -0.01], null, [0.5, 1, 0.8], 'OrelhaE');
  addC(new THREE.SphereGeometry(0.06, 16, 12), pele, [0.255, -0.01, -0.01], null, [0.5, 1, 0.8], 'OrelhaD');
  // nariz
  addC(new THREE.SphereGeometry(0.05, 16, 12), pele, [0, -0.03, 0.28], null, [0.7, 1, 0.9], 'Nariz');
  // barba curta (meia esfera inferior)
  addC(new THREE.SphereGeometry(0.305, 32, 16, Math.PI * 0.02, Math.PI * 0.96, Math.PI * 0.6, Math.PI * 0.32), barba,
    [0, -0.01, 0.006], null, [0.875, 1.09, 0.96], 'Barba');
  // bigode
  addC(new THREE.TorusGeometry(0.07, 0.016, 8, 20, Math.PI), barba, [0, -0.125, 0.262], [0, 0, 0], [1, 0.4, 1], 'Bigode');
  // sorriso de lado
  addC(new THREE.TorusGeometry(0.05, 0.008, 8, 20, Math.PI * 0.7), boca, [0.012, -0.14, 0.274], [0, 0, Math.PI * 1.2], null, 'Sorriso');

  // cabelo: calota + mechas onduladas
  addC(new THREE.SphereGeometry(0.315, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.45), cabelo, [0, 0.03, -0.015], [-0.18, 0, 0], [0.9, 1.05, 0.98], 'Cabelo');
  const mechas = [[-0.14, 0.27, 0.12], [-0.02, 0.3, 0.14], [0.1, 0.29, 0.12], [0.2, 0.22, 0.06], [-0.2, 0.22, 0.05],
    [0.0, 0.31, 0.02], [-0.12, 0.3, -0.06], [0.12, 0.3, -0.06], [0.05, 0.25, 0.19], [-0.08, 0.24, 0.2]];
  mechas.forEach(([x, y, z], i) => addC(new THREE.SphereGeometry(0.08, 12, 8), cabelo, [x * 0.95, y * 0.93, z * 0.95], [0.3, i * 0.6, i * 0.4], [1.3, 0.5, 1.05], 'Mecha'));
  // costeletas
  addC(new THREE.BoxGeometry(0.03, 0.12, 0.06), cabelo, [-0.245, 0.06, 0.04], null, null, 'CosteletaE');
  addC(new THREE.BoxGeometry(0.03, 0.12, 0.06), cabelo, [0.245, 0.06, 0.04], null, null, 'CosteletaD');

  // óculos aviador espelhados
  const gota = new THREE.Shape();
  gota.moveTo(-0.085, 0.045);
  gota.bezierCurveTo(-0.03, 0.06, 0.06, 0.06, 0.085, 0.04);
  gota.bezierCurveTo(0.1, 0.0, 0.07, -0.07, 0.01, -0.075);
  gota.bezierCurveTo(-0.06, -0.075, -0.1, -0.02, -0.085, 0.045);
  const lenteGeo = new THREE.ExtrudeGeometry(gota, { depth: 0.012, bevelEnabled: true, bevelSize: 0.005, bevelThickness: 0.004, bevelSegments: 2, curveSegments: 16 });
  const aroGeo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(gota.getSpacedPoints(40).map(p => new THREE.Vector3(p.x * 1.06, p.y * 1.06, 0)), true), 60, 0.005, 6, true);
  for (const lado of [-1, 1]) {
    addC(lenteGeo, lente, [lado * 0.098, 0.055, 0.262], [0, lado * 0.18, 0], [lado, 1, 1], lado < 0 ? 'LenteE' : 'LenteD');
    addC(aroGeo, metal, [lado * 0.098, 0.055, 0.276], [0, lado * 0.18, 0], [lado, 1, 1], 'Aro');
    addC(new THREE.BoxGeometry(0.006, 0.008, 0.25), metal, [lado * 0.25, 0.085, 0.14], [0, lado * -0.1, 0], null, 'Haste');
  }
  addC(new THREE.TorusGeometry(0.025, 0.005, 6, 16, Math.PI), metal, [0, 0.09, 0.285], null, null, 'Ponte');

  // placa metálica na têmpora (detalhe do avatar 2D)
  addC(new THREE.SphereGeometry(0.305, 24, 16, Math.PI * 0.6, Math.PI * 0.22, Math.PI * 0.28, Math.PI * 0.16), metal,
    [0, 0, 0.004], null, [0.87, 1.09, 0.96], 'PlacaMetal');

  g.position.y = 0.1;
  return g;
}
