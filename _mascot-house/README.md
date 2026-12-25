# Mascot Gallery

The live house and the page under it. Preview: https://ganeshuxcraft.in/mascots-preview/

- Run: `python3 -m http.server 8833` in this folder, then open http://localhost:8833/
- `app.js` the house, `below.js` the shelf, the sample inbox and the nine feelings, `kit.js` shared loading and matte look, `cast.js` names, powers, lines and rooms.
- `models/*.glb` the original mascots and the baked house. `models/l`, `models/s` smaller copies for computers and phones, made by `node tools/lean.cjs`.
- Publish: `zsh tools/release.sh <folder>` copies only what the page needs. Raise `?v=` in `index.html` first.
- Rebuild the house in Blender: `tools/house.py` (scene), `tools/hbake.py` (bake), `tools/towebp.js`. They need posed mascots in `tools/posed/`; make them with `../_mascot-ideas/source/run.mjs` and `jobs.json` (not stored here, they are only copies).
- `tools/drive.mjs` opens the page in headless Chrome for checks.
