// The page under the house: the shelf, the sample inbox and the nine feelings. Everything works without WebGL, with pictures in place of the live mascots.
import * as T from 'three';
import { CAST } from './cast.js';
import { again, gltf, light, mascot, matte } from './kit.js';
const $ = id => document.getElementById(id), el = (t, p = {}, ...k) => { const e = Object.assign(document.createElement(t), p); e.append(...k); return e; };
const calm = matchMedia('(prefers-reduced-motion: reduce)'), IDS = Object.keys(CAST);

// ---------- one live mascot in a box, drawn only while it is on screen ----------
class Spot {
  constructor(box, tall, mid) {
    Object.assign(this, { box, cv: box.querySelector('canvas'), tall, mid, all: new Map(), on: false, near: false, t: 0 });
    new IntersectionObserver(l => { this.on = l.at(-1).isIntersecting; if (this.on) this.go(); }).observe(box);
    const near = new IntersectionObserver(l => { if (!l.at(-1).isIntersecting) return; near.disconnect(); this.near = true; if (this.want) this.show(...this.want); }, { rootMargin: '500px' }); near.observe(box);
    new ResizeObserver(() => { this.size(); this.draw(); }).observe(box); calm.addEventListener('change', () => this.go());
  }
  init() {
    if (this.gl || this.dead) return !this.dead;
    try { this.gl = new T.WebGLRenderer({ canvas: this.cv, antialias: true, alpha: true }); } catch { this.dead = true; return false; }
    this.scene = new T.Scene(); light(this.gl, this.scene); this.cam = new T.PerspectiveCamera(18, 1, .1, 60); this.size(); return true;
  }
  size() { if (!this.gl) return; const w = this.box.clientWidth, h = this.box.clientHeight; if (!w) return; this.gl.setPixelRatio(Math.min(devicePixelRatio, 2)); this.gl.setSize(w, h, false); const t = Math.max(this.tall, 1.7 * h / w), d = t / 2 / Math.tan(Math.PI / 20); this.cam.aspect = w / h; this.cam.position.set(0, this.mid + .35, d); this.cam.lookAt(0, this.mid - .02, 0); this.cam.updateProjectionMatrix(); }
  load(id) {
    if (this.all.has(id)) return this.all.get(id);
    const p = again(() => gltf.loadAsync(mascot(id))).then(g => { const root = new T.Group(); root.add(g.scene); g.scene.traverse(o => { if (o.isMesh) { [o.material].flat().forEach(matte); o.frustumCulled = false; } }); return { id, root, mix: new T.AnimationMixer(g.scene), clips: Object.fromEntries(g.animations.map(a => [a.name, a])) }; });
    p.catch(() => this.all.delete(id)); this.all.set(id, p); return p;
  }
  async show(id, clips, turn = 0) {   // clips: play each once, then stay on the last
    this.want = [id, clips, turn]; const want = this.want; if (!this.near) return;
    if (this.a?.id !== id) this.box.classList.remove('live'); if (!this.init()) return;
    let a; try { a = await this.load(id); } catch (e) { console.warn('Could not load', id, e); return; } if (want !== this.want) return;
    if (this.a !== a) { if (this.a) this.scene.remove(this.a.root); this.scene.add(a.root); this.a = a; }
    a.root.rotation.y = turn; this.list = clips.slice(); this.hop = this.t; this.next(true); this.box.classList.add('live'); this.go(); this.trim(id);
  }
  next(first) {
    const a = this.a, n = this.list.shift(), c = n && a.clips[n]; if (!c) return; const act = a.mix.clipAction(c), once = this.list.length > 0; if (calm.matches && once) return this.next(first);
    act.reset().setLoop(once ? T.LoopOnce : T.LoopRepeat); act.clampWhenFinished = true; if (a.act && a.act !== act) a.act.crossFadeTo(act, calm.matches ? 0 : .28, false); act.play(); a.act = act; this.left = once ? c.duration - .28 : 0;
    if (calm.matches) { a.mix.stopAllAction(); act.reset().play(); act.time = c.duration * .3; a.mix.update(0); }
  }
  trim(id) { for (const [k, p] of this.all) { if (this.all.size <= 5) break; if (k === id) continue; this.all.delete(k); p.then(a => a.root.traverse(o => { if (o.isMesh) { o.geometry.dispose(); for (const m of [o.material].flat()) { for (const v of Object.values(m)) if (v?.isTexture) v.dispose(); m.dispose(); } } })); } }
  go() { if (!this.a) return; if (calm.matches) { this.a.root.position.y = 0; this.a.root.scale.setScalar(1); this.draw(); return; } if (this.raf) return; let last = performance.now(); const f = ms => { if (!this.on || document.hidden || calm.matches) { this.raf = 0; return; } this.raf = requestAnimationFrame(f); const dt = Math.min(.05, Math.max(0, (ms - last) / 1000)); last = ms; this.step(dt); this.draw(); }; this.raf = requestAnimationFrame(f); }
  step(dt) {
    this.t += dt; const a = this.a; a.mix.update(dt); if (this.left > 0 && (this.left -= dt) <= 0) this.next();
    const h = this.t - this.hop, b = Math.sin(this.t * 2.2) * .008; a.root.position.y = this.lift && h < .32 ? Math.sin(h / .32 * Math.PI) * .07 : 0; a.root.scale.set(1 - b * .5, 1 + b, 1 - b * .5);
  }
  draw() { if (this.gl && this.a) { this.gl.render(this.scene, this.cam); this.n = (this.n || 0) + 1; } }
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) { work.go(); feel.go(); } });

// ---------- all twenty ----------
const TEAMS = [['The Creators', 'pixi flare minty chroma'], ['The Motion Masters', 'zipp bouncy aqua ember'], ['The Intelligence Squad', 'byte nex orbit tally'], ['The Guardians', 'cloudy shelly wisy lumi'], ['The Wildcards', 'glitch prism chaos nova']];
const SIZE = { aqua: [190, 310], bouncy: [237, 312], byte: [208, 285], chaos: [307, 306], chroma: [259, 322], cloudy: [218, 282], ember: [185, 282], flare: [185, 333], glitch: [204, 285], lumi: [188, 297], minty: [193, 304], nex: [188, 281], nova: [228, 312], orbit: [242, 308], pixi: [212, 313], prism: [275, 299], shelly: [211, 282], tally: [184, 308], wisy: [202, 274], zipp: [198, 261] };
for (const [name, ids] of TEAMS) $('shelf').append(el('div', { className: 'team' }, el('h3', { textContent: name }), ...ids.split(' ').map(id => {
  const [w, h] = SIZE[id], i = el('img', { src: `img/still/${id}.webp`, alt: '', width: Math.round(w / 2), height: Math.round(h / 2), loading: 'lazy' }); i.style.setProperty('--w', w * .72);
  return el('button', { type: 'button', className: 'pal', onclick: () => dispatchEvent(new CustomEvent('visit', { detail: id })) }, i, el('b', { textContent: CAST[id][0] }), ' ', el('span', { textContent: CAST[id][1] }));
})));
const still = () => { $('allP').textContent = 'Five teams of four.'; for (const b of document.querySelectorAll('.pal')) b.disabled = true; };
if (document.body.classList.contains('flat')) still(); else addEventListener('flat', still);

// ---------- at work in a product ----------
const PEOPLE = [['Meera', 'Can I change my plan?', '#f3d3c4'], ['Tom', 'The invoice looks wrong', '#cfdcf7'], ['Aisha', 'Thank you, that worked', '#d3ead2'], ['Daniel', 'Is there a dark mode?', '#e4d7f5'], ['Yuki', 'How do I add a teammate?', '#f5e3b8']];
const STATES = {
  Empty: { who: 'lumi', still: 's_empty', clips: ['curious', 'idle'], turn: .15, t: 'No chats yet', p: 'A new one shows up here as soon as a customer writes.', note: 'Lumi waits with you. The screen says what will happen next.', act: 'Add sample chats' },
  Loading: { who: 'zipp', still: 's_load', clips: ['move'], turn: .75, t: 'Getting your chats', p: 'This takes a moment on a slow connection.', note: 'Zipp runs while the list loads, so the screen never looks stuck.' },
  Success: { who: 'nova', still: 's_ok', clips: ['celebrate', 'idle'], turn: 0, t: 'All caught up', p: 'Every chat has an answer.', note: 'Nova celebrates once, then steps back.' },
  Error: { who: 'shelly', still: 's_err', clips: ['react_tap', 'idle'], turn: -.15, t: 'You are offline', p: 'Your reply is saved. We will send it when you are back.', note: 'Shelly says your work is safe first, then gives one thing to do.', act: 'Try again' }
};
const work = new Spot($('workGl').parentElement, 2.05, .8), NAMES = Object.keys(STATES); let later = 0;
function state(k) {
  clearTimeout(later); const s = STATES[k];
  for (const b of $('tabs').children) { const on = b.id === 'tab' + k; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; }
  $('panel').setAttribute('aria-labelledby', 'tab' + k); $('workStill').src = `img/still/${s.still}.webp`; $('stT').textContent = s.t; $('stP').textContent = s.p;
  $('list').replaceChildren(...(k === 'Empty' ? [el('p', { textContent: 'Your chats will be listed here.' })] : PEOPLE.map(([n, t, c]) => { const w = k === 'Loading', i = el('i', { textContent: w ? '' : n[0] }); if (!w) i.style.background = c; return el('div', { className: w ? 'row wait' : 'row' }, i, el('div', {}, el('b', { textContent: w ? '' : n }), el('span', { textContent: w ? '' : t }))); })));
  $('stAct').replaceChildren(...(s.act ? [el('button', { type: 'button', textContent: s.act, onclick: () => { $('tabLoading').focus({ preventScroll: true }); state('Loading'); later = setTimeout(() => { const f = document.activeElement === $('tabLoading'); state('Success'); if (f) $('tabSuccess').focus({ preventScroll: true }); }, 2600); } })] : k === 'Loading' ? [el('div', { className: 'prog' }, el('i'))] : []));
  work.show(s.who, s.clips, s.turn);
}
for (const k of NAMES) { const b = el('button', { type: 'button', id: 'tab' + k, onclick: () => state(k) }, el('b', { textContent: k }), el('span', { textContent: STATES[k].note })); b.setAttribute('role', 'tab'); b.setAttribute('aria-controls', 'panel'); $('tabs').append(b); }
$('tabs').addEventListener('keydown', e => { const i = NAMES.findIndex(k => 'tab' + k === document.activeElement.id), n = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: 3 }[e.key]; if (n === undefined) return; e.preventDefault(); const k = NAMES[(n + 4) % 4]; state(k); $('tab' + k).focus(); });
state('Empty');

// ---------- nine feelings ----------
const FEEL = [['neutral', 'Calm'], ['happy', 'Happy'], ['excited', 'Excited'], ['curious', 'Curious'], ['surprised', 'Surprised'], ['confused', 'Confused'], ['sad', 'Sad'], ['angry', 'Angry'], ['sleepy', 'Sleepy']];
const feel = new Spot($('feelBox'), 1.86, .82); feel.lift = true; let friend = 0, mood = 1, seen = false;
const cell = (e, i) => { if (seen) e.style.backgroundImage = `url(img/face/${IDS[friend]}.webp)`; e.style.backgroundPosition = `${i * 12.5}% 0`; };
function face() {
  const n = CAST[IDS[friend]][0]; $('feelWho').textContent = n; $('feelP').textContent = `Press a face and ${n} changes with it.`; $('feelGl').setAttribute('aria-label', `${n}, ${FEEL[mood][1].toLowerCase()}`);
  [...$('faces').children].forEach((b, i) => { b.setAttribute('aria-pressed', i === mood); cell(b.firstChild, i); }); cell($('feelStill'), mood); feel.show(IDS[friend], ['expr_' + FEEL[mood][0]]);
}
FEEL.forEach(([, t], i) => $('faces').append(el('button', { type: 'button', onclick: () => { mood = i; face(); } }, el('i', { className: 'cell' }), t)));
$('prev').onclick = () => { friend = (friend + 19) % 20; face(); }; $('next').onclick = () => { friend = (friend + 1) % 20; face(); };
face(); { const o = new IntersectionObserver(l => { if (l.at(-1).isIntersecting) { o.disconnect(); seen = true; face(); } }, { rootMargin: '600px' }); o.observe($('feel')); }
window.__below = { work, feel };
