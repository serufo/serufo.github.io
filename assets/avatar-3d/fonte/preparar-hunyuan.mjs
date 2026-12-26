// Prepara o GLB do Hunyuan3D: põe em pé (Z para cima -> Y), normais suaves, material neutro.
import fs from 'fs';
globalThis.FileReader = class { readAsArrayBuffer(b){ b.arrayBuffer().then(r=>{this.result=r; this.onloadend&&this.onloadend();}); } readAsDataURL(b){ b.arrayBuffer().then(r=>{this.result='data:application/octet-stream;base64,'+Buffer.from(r).toString('base64'); this.onloadend&&this.onloadend();}); } };
const THREE = await import('three');
const { GLTFLoader } = await import('three/examples/jsm/loaders/GLTFLoader.js');
const { GLTFExporter } = await import('three/examples/jsm/exporters/GLTFExporter.js');
const [entrada, saida, giroY] = process.argv.slice(2);
const b = fs.readFileSync(entrada);
const gltf = await new GLTFLoader().parseAsync(b.buffer.slice(b.byteOffset, b.byteOffset + b.length), '');
let geo; gltf.scene.updateMatrixWorld(true);
gltf.scene.traverse(o => { if (o.isMesh && !geo) { geo = o.geometry.clone(); geo.applyMatrix4(o.matrixWorld); } });
geo.rotateX(-Math.PI / 2);                 // Z para cima vira Y para cima
geo.rotateY(+(giroY || 0) * Math.PI / 180); // ajusta a frente para +Z
geo.computeBoundingBox(); const bb = geo.boundingBox; const c = bb.getCenter(new THREE.Vector3());
geo.translate(-c.x, -bb.min.y, -c.z);
geo.computeVertexNormals();
const mat = new THREE.MeshStandardMaterial({ color: 0xd9d4cc, roughness: 0.55, metalness: 0, name: 'Argila' });
const m = new THREE.Mesh(geo, mat); m.name = 'AvatarHunyuan3D';
const cena = new THREE.Scene(); cena.add(m);
const buf = await new GLTFExporter().parseAsync(cena, { binary: true });
fs.writeFileSync(saida, Buffer.from(buf));
console.log('ok', Buffer.from(buf).length, 'tris', geo.index.count / 3);
