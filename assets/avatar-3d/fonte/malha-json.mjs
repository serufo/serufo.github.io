import fs from 'fs'; import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
const b=fs.readFileSync(process.argv[2]); const g=await new GLTFLoader().parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'');
let geo; g.scene.traverse(o=>{ if(o.isMesh&&!geo) geo=o.geometry; });
fs.writeFileSync(process.argv[3], JSON.stringify({p:Array.from(geo.attributes.position.array), n:Array.from(geo.attributes.normal.array), i:Array.from(geo.index.array)}));
console.log(geo.attributes.position.count, geo.index.count/3);
