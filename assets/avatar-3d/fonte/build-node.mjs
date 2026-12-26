// Exporta o avatar para GLB direto no Node (sem navegador)
import fs from 'fs';
globalThis.FileReader = class { readAsArrayBuffer(b){ b.arrayBuffer().then(r=>{this.result=r; this.onloadend&&this.onloadend();}); } readAsDataURL(b){ b.arrayBuffer().then(r=>{this.result='data:application/octet-stream;base64,'+Buffer.from(r).toString('base64'); this.onloadend&&this.onloadend();}); } };
const THREE = await import('three');
const { GLTFExporter } = await import('three/examples/jsm/exporters/GLTFExporter.js');
const { montarAvatar } = await import('./avatar.js');
const cena = new THREE.Scene(); cena.add(montarAvatar());
const buf = await new GLTFExporter().parseAsync(cena, { binary: true });
fs.writeFileSync(process.argv[2] || 'avatar.glb', Buffer.from(buf));
console.log('glb bytes', Buffer.from(buf).length);
