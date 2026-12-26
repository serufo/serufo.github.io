// Prepara o GLB do TRELLIS: solda vértices, textura em JPEG e material fosco (normais: calculadas no navegador)
import fs from 'fs';
import { NodeIO } from '@gltf-transform/core';
import * as F from '@gltf-transform/functions';
const [entrada, jpg, saida] = process.argv.slice(2);
const io = new NodeIO();
const doc = await io.read(entrada);
await doc.transform(F.weld());
for (const t of doc.getRoot().listTextures()) { t.setImage(new Uint8Array(fs.readFileSync(jpg))); t.setMimeType('image/jpeg'); t.setURI('cor.jpg'); }
for (const m of doc.getRoot().listMaterials()) { m.setRoughnessFactor(0.75); m.setMetallicFactor(0); m.setName('TexturaTRELLIS'); }
const malha = doc.getRoot().listNodes().find(n => n.getMesh()); if (malha) malha.setName('AvatarTRELLIS');
await io.write(saida, doc);
console.log('ok');
