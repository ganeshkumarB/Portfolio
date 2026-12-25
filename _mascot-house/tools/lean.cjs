// Delivery copies of the mascots. Shapes, poses and colours stay; what the page never shows is left out:
// the roughness picture (the matte look ignores it) and clips no part of the page plays. Originals stay untouched in models/.
// node tools/lean.cjs   ->  models/l (computers), models/s (phones, 512 px textures), house pictures at half size in models/s
const fs = require('fs'), sh = require(require('os').homedir() + '/Documents/GitHub/prompt-gallery/node_modules/sharp');
const KEEP = /^(idle|sleep|wake|happy|curious|excited|react_tap|power|power_recover|move|celebrate|expr_.*)$/;
const PL = JSON.parse(fs.readFileSync('models/places.json')).map(p => p[0]);
async function lean(id, out, max, q) {
  const b = fs.readFileSync(`models/${id}.glb`), n = b.readUInt32LE(12), j = JSON.parse(b.slice(20, 20 + n)), bin = b.slice(28 + n);
  j.animations = j.animations.filter(a => KEEP.test(a.name));
  for (const m of j.materials) if (!/_fx|_glow/.test(m.name || '') && m.pbrMetallicRoughness) delete m.pbrMetallicRoughness.metallicRoughnessTexture;
  const tex = new Set(); (function walk(o) { if (o && typeof o === 'object') for (const [k, v] of Object.entries(o)) { if (/Texture$/.test(k) && v && v.index !== undefined) tex.add(v); walk(v); } })(j.materials);
  const re = (list, used) => { const map = new Map(); const keep = [...new Set(used)].sort((a, b) => a - b); keep.forEach((o, i) => map.set(o, i)); return [keep.map(i => list[i]), map]; };
  let map; [j.textures, map] = re(j.textures || [], [...tex].map(t => t.index)); for (const t of tex) t.index = map.get(t.index);
  [j.images, map] = re(j.images || [], j.textures.map(t => t.extensions?.EXT_texture_webp?.source ?? t.source)); 
  for (const t of j.textures) { const s = map.get(t.extensions?.EXT_texture_webp?.source ?? t.source); delete t.source; t.extensions = { ...t.extensions, EXT_texture_webp: { source: s } }; }
  const acc = []; const A = (o, k) => o[k] !== undefined && acc.push([o, k]);
  for (const m of j.meshes) for (const p of m.primitives) { A(p, 'indices'); for (const k in p.attributes) A(p.attributes, k); for (const t of p.targets || []) for (const k in t) A(t, k); }
  for (const s of j.skins || []) A(s, 'inverseBindMatrices'); for (const a of j.animations) for (const s of a.samplers) { A(s, 'input'); A(s, 'output'); }
  [j.accessors, map] = re(j.accessors, acc.map(([o, k]) => o[k])); for (const [o, k] of acc) o[k] = map.get(o[k]);
  const views = [], parts = []; let at = 0; const add = buf => { const o = at; parts.push(buf, Buffer.alloc((4 - buf.length % 4) % 4)); at += buf.length + (4 - buf.length % 4) % 4; return o; };
  const seen = new Map(); let ghost = 0;
  const view = i => { if (seen.has(i)) return seen.get(i); const v = JSON.parse(JSON.stringify(j.bufferViews[i])), x = v.extensions?.EXT_meshopt_compression; if (x) { const o = x.byteOffset || 0; x.byteOffset = add(bin.slice(o, o + x.byteLength)); v.byteOffset = ghost; ghost += v.byteLength + (4 - v.byteLength % 4) % 4; } else { const o = v.byteOffset || 0; v.byteOffset = add(bin.slice(o, o + v.byteLength)); } views.push(v); seen.set(i, views.length - 1); return views.length - 1; };
  for (const a of j.accessors) { if (a.sparse) { a.sparse.indices.bufferView = view(a.sparse.indices.bufferView); a.sparse.values.bufferView = view(a.sparse.values.bufferView); } if (a.bufferView !== undefined) a.bufferView = view(a.bufferView); }
  const px = [];
  for (const im of j.images) { const v = j.bufferViews[im.bufferView], o = v.byteOffset || 0, src = sh(bin.slice(o, o + v.byteLength)), md = await src.metadata(); const w = await (md.width > max ? src.resize({ width: max, kernel: 'lanczos3' }) : src).webp({ quality: q, smartSubsample: true }).toBuffer(); px.push(md.width); views.push({ buffer: 0, byteOffset: add(w), byteLength: w.length }); im.bufferView = views.length - 1; im.mimeType = 'image/webp'; delete im.uri; }
  j.bufferViews = views; j.buffers[0].byteLength = at; if (j.buffers[1]) j.buffers[1].byteLength = ghost;
  for (const k of ['extensionsUsed', 'extensionsRequired']) j[k] = [...new Set([...(j[k] || []), 'EXT_texture_webp'])];
  let s = Buffer.from(JSON.stringify(j)); s = Buffer.concat([s, Buffer.alloc((4 - s.length % 4) % 4, 32)]); const body = Buffer.concat(parts), h = Buffer.alloc(20), h2 = Buffer.alloc(8);
  h.write('glTF', 0); h.writeUInt32LE(2, 4); h.writeUInt32LE(28 + s.length + body.length, 8); h.writeUInt32LE(s.length, 12); h.write('JSON', 16); h2.writeUInt32LE(body.length, 0); h2.write('BIN\0', 4);
  fs.writeFileSync(`${out}/${id}.glb`, Buffer.concat([h, s, h2, body])); return [b.length, 28 + s.length + body.length, px.join('/')];
}
(async () => {
  for (const d of ['models/l', 'models/s']) fs.mkdirSync(d, { recursive: true });
  let a = 0, l = 0, s = 0; for (const id of PL) { const x = await lean(id, 'models/l', 4096, 90), y = await lean(id, 'models/s', 512, 88); a += x[0]; l += x[1]; s += y[1]; if (id === 'pixi') console.log(x, y); }
  let h = 0; for (const f of ['shell', 'attic', 'bedroom', 'bathroom', 'study', 'kitchen', 'living', 'garden']) h += (await sh(`models/${f}.webp`).resize({ width: 1024 }).webp({ quality: 84 }).toFile(`models/s/${f}.webp`)).size;
  console.log('mascots', a, '-> computers', l, 'phones', s, '| house pictures phones', h);
})();
