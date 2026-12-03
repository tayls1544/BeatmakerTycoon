// Browser front end: title screen, HUD, scene rendering, toasts.

import { createGame } from './engine.js';
import { content } from './content/index.js';
import { sceneArt } from './art.js';
import { el, rich, portraitFor, artManifest } from './dom.js';
import { sfx, ac, isMuted, setMuted } from './audio.js';
import { runBeat } from './minigames/sequencer.js';
import { runGig } from './minigames/gig.js';
import { runContract } from './minigames/contract.js';
import { WEEK_KEY, SLOTS_PER_WEEK } from './state.js';

const $ = (id) => document.getElementById(id);
const overlay = $('overlay');
const MINIS = { beat: runBeat, gig: runGig, contract: runContract };

const game = createGame({
  content,
  storage: window.localStorage,
  runMini: (cfg, g) => MINIS[cfg.type](cfg, g, overlay),
});
window.game = game; // handy for testing and for the curious
window.__render = () => { game.refresh(); render(); };

let busy = false;
let lastArt = null;

// ---- title screen ----------------------------------------------------
function showTitle() {
  $('hud').hidden = true; $('foot').hidden = true; $('speaker').hidden = true; $('titlecard').hidden = true;
  setArt('title');
  $('text').innerHTML = '<h1 class="logo">BEATMAKER<br><span>TYCOON</span></h1><p class="tagline">From your mum\'s spare room to the awards stage.<br>Try not to lose your soul on the way.</p>';
  const name = el('input', { id: 'name', type: 'text', maxlength: '18', placeholder: 'Your producer name', autocomplete: 'off', 'aria-label': 'Your producer name' });
  const start = el('button', { class: 'btn primary', id: 'new-game' }, '▶ New game');
  start.addEventListener('click', () => { ac(); sfx('good'); game.newGame((name.value || '').trim() || 'DJ Biscuit'); render(); });
  name.addEventListener('keydown', (e) => { if (e.key === 'Enter') start.click(); });
  const box = $('choices');
  box.innerHTML = '';
  box.append(name, start);
  if (game.hasSave()) {
    const cont = el('button', { class: 'btn', id: 'continue' }, '⏵ Continue');
    cont.addEventListener('click', () => { ac(); if (game.load()) render(); });
    box.append(cont);
  }
  box.append(muteButton());
  box.append(el('p', { class: 'dim small' }, 'Sound on recommended. You make the beats, and you will hear them.'));
}

function muteButton() {
  const b = el('button', { class: 'btn ghost', id: 'mute' }, isMuted() ? '🔇 Sound off' : '🔊 Sound on');
  b.addEventListener('click', () => { setMuted(!isMuted()); b.textContent = isMuted() ? '🔇 Sound off' : '🔊 Sound on'; });
  return b;
}

// ---- rendering -------------------------------------------------------
// Painted image if the manifest has one, else the code-drawn SVG.
function setArt(key) {
  if (key === lastArt) return;
  lastArt = key;
  const a = $('art');
  const pic = artManifest.scenes[key];
  a.innerHTML = '';
  a.className = pic ? 'painted' : 'drawn';
  if (pic) {
    const img = el('img', { src: `art/scenes/${pic.file}`, alt: '' });
    img.onerror = () => { a.className = 'drawn'; a.innerHTML = sceneArt(key); };
    img.onload = () => a.style.setProperty('--ratio', img.naturalWidth / img.naturalHeight);
    a.append(img);
  } else a.innerHTML = sceneArt(key);
  a.append(el('div', { id: 'hotspots' }));
  void a.offsetWidth; a.classList.add('fade');
}

// Clickable things in the scene, matched to whatever choices are on offer right now.
function renderHotspots(cur) {
  const layer = $('hotspots');
  if (!layer) return;
  layer.innerHTML = '';
  const pic = artManifest.scenes[cur.art];
  if (!pic || !pic.hotspots || content.scenes[cur.id].ending) return;
  for (const h of pic.hotspots) {
    let i = -1;
    if (h.choice) {
      const re = new RegExp(h.choice, 'i');
      i = cur.choices.findIndex((c) => re.test(c.t));
      if (i < 0) continue;
    } else if (h.action === 'goal') {
      if (!game.s.flags.goal) continue;
    } else continue;
    const c = cur.choices[i];
    const spot = el('button', {
      class: 'hotspot' + (pic.labelled ? ' bare' : '') + (c && c.reason ? ' locked' : ''),
      style: `left:${h.x}%;top:${h.y}%;width:${h.w}%;height:${h.h}%`,
      title: c && c.reason ? `${h.label}: ${c.reason}` : h.label,
      'aria-label': h.label,
    }, pic.labelled ? [] : [el('span', { class: 'chip' }, ['🔍 ', h.label])]);
    spot.addEventListener('click', () => {
      if (h.action === 'goal') return toast(`📋 The Plan: ${game.s.flags.goal}`, 'info', 5000);
      if (c.reason) return toast(`${h.label}: ${c.reason}`, 'bad', 3000);
      choose(i);
    });
    layer.append(spot);
  }
}

function meter(label, value, cls) {
  return el('div', { class: 'stat ' + cls, title: label }, [el('span', { class: 'lab' }, label), el('div', { class: 'meter' }, [el('div', { class: 'fill', style: `width:${value}%` })]), el('span', { class: 'num' }, String(value))]);
}

function renderHud() {
  const s = game.s;
  const hud = $('hud');
  hud.hidden = false;
  hud.innerHTML = '';
  const pips = Array.from({ length: SLOTS_PER_WEEK }, (_, i) => `<i class="pip${i < s.slots ? ' on' : ''}"></i>`).join('');
  hud.append(
    el('div', { class: 'stat wk' }, [el('span', { class: 'lab', title: 'Nominations close after week 52' }, `Week ${s.week}/52`), el('span', { class: 'pips', title: 'Time left this week', html: pips })]),
    el('div', { class: 'stat cash' + (s.debt ? ' debt' : '') }, s.debt ? `£${s.cash}  (owe £${s.debt})` : `£${s.cash}`),
    meter('Energy', s.energy, 'energy' + (s.energy < 25 ? ' low' : '')),
    meter('Cred', s.cred, 'cred'),
    meter('Hype', s.hype, 'hype'),
    meter('Soul', s.soul, 'soul' + (s.soul < 25 ? ' low' : '')),
  );
  if (s.burnout) hud.append(el('div', { class: 'stat burn', title: 'Burnout. Three and you are done. A whole week off cools it.' }, '🔥'.repeat(s.burnout)));
  if (s.counters.scandal) hud.append(el('div', { class: 'stat burn', title: 'Scandals. Two and you are cancelled.' }, '📰'.repeat(s.counters.scandal)));
  const menu = el('button', { class: 'btn ghost tiny', id: 'menu', title: 'Menu' }, '☰');
  menu.addEventListener('click', showMenu);
  hud.append(menu);
}

function renderFoot() {
  const s = game.s;
  const foot = $('foot');
  foot.hidden = false;
  foot.innerHTML = '';
  if (s.flags.goal) foot.append(el('div', { class: 'goal' }, [el('strong', {}, 'Next: '), s.flags.goal]));
  const inv = el('div', { class: 'inv' });
  s.inv.forEach((id) => {
    const it = content.items[id];
    if (!it) return;
    const b = el('button', { class: 'item', title: `${it.name}: ${it.desc}`, 'aria-label': it.name }, it.icon);
    b.addEventListener('click', () => toast(`${it.icon} ${it.name}: ${it.desc}`, 'info', 5000));
    inv.append(b);
  });
  foot.append(inv);
}

function costChips(c) {
  const bits = [];
  if (c.slots) bits.push(`⏱${c.slots}`);
  if (c.energy) bits.push(`⚡${c.energy}`);
  if (c.cash) bits.push(`£${c.cash}`);
  return bits.join(' ');
}

function render() {
  const cur = game.cur;
  const sc = content.scenes[cur.id];
  setArt(cur.art);
  renderHotspots(cur);
  renderHud();
  renderFoot();

  const tc = $('titlecard');
  tc.hidden = !cur.title;
  tc.textContent = cur.title || '';

  const sp = $('speaker');
  sp.innerHTML = '';
  sp.hidden = !cur.who;
  if (cur.who) {
    const ch = content.chars[cur.who];
    sp.append(portraitFor(cur.who, game), el('div', {}, [el('div', { class: 'who' }, ch.name), el('div', { class: 'dim small' }, ch.role || '')]));
  }

  const text = $('text');
  text.innerHTML = rich(cur.text);
  text.classList.remove('fade'); void text.offsetWidth; text.classList.add('fade');

  const box = $('choices');
  box.innerHTML = '';
  if (sc.ending) return renderEnding(sc, box);
  cur.choices.forEach((c, i) => {
    const chips = costChips(c);
    const b = el('button', { class: 'choice' + (c.reason ? ' locked' : ''), 'data-i': i, disabled: !!c.reason }, [
      el('span', { class: 'key' }, String(i + 1)),
      el('span', { class: 'lbl' }, c.t),
      chips ? el('span', { class: 'chips' }, chips) : '',
      c.reason ? el('span', { class: 'why' }, c.reason) : '',
      c.fumes && !c.reason ? el('span', { class: 'why warn' }, '⚠ You are running on fumes. Doing this anyway adds burnout 🔥') : '',
    ]);
    b.addEventListener('click', () => choose(i));
    box.append(b);
  });
  $('panel').scrollTop = 0;
}

function renderEnding(sc, box) {
  sfx(sc.fail ? 'bad' : 'fanfare');
  if (sc.fail && localStorage.getItem(WEEK_KEY)) {
    const rw = el('button', { class: 'btn primary', id: 'rewind' }, '⏪ Rewind to the start of this week');
    rw.addEventListener('click', () => { if (game.rewind()) render(); });
    box.append(rw);
  }
  if (!sc.fail) {
    const s = game.s;
    const card = `I finished Beatmaker Tycoon as "${sc.title}" in ${s.week} weeks. Cred ${s.cred}, Hype ${s.hype}, Soul ${s.soul}.`;
    const share = el('button', { class: 'btn', id: 'share' }, '📋 Copy my ending');
    share.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(card); toast('Copied. Go and show off.', 'good'); } catch (e) { toast(card, 'info', 8000); }
    });
    box.append(el('p', { class: 'sharecard' }, card), share);
  }
  const again = el('button', { class: 'btn', id: 'again' }, '↺ Start a new career');
  again.addEventListener('click', showTitle);
  box.append(again);
  box.append(el('p', { class: 'dim small credits', html: 'Making music with other people is better than making it alone. <strong>Collabspot</strong>: find collaborators who actually reply.' }));
}

async function choose(i) {
  if (busy) return;
  const c = game.cur.choices[i];
  if (!c || c.reason) return;
  busy = true;
  sfx('click');
  try {
    await game.choose(i);
  } finally {
    busy = false;
  }
  showDeltas(game.deltas);
  render();
}

// ---- toasts ----------------------------------------------------------
function toast(msg, cls = 'info', ms = 2600) {
  const t = el('div', { class: 'toast ' + cls }, msg);
  $('toasts').append(t);
  setTimeout(() => t.classList.add('out'), ms);
  setTimeout(() => t.remove(), ms + 400);
}
const NAMES = { energy: 'energy', cred: 'cred', hype: 'hype', soul: 'soul' };
const SKILLS = { production: 'Production', mixing: 'Mixing', djing: 'DJing', schmooze: 'Schmoozing' };
function showDeltas(deltas) {
  const sum = {};
  let sound = null;
  deltas.forEach((d) => {
    if (d.k === 'level') { toast(`⬆ ${SKILLS[d.skill]} level ${d.d}`, 'good', 3600); sound = 'level'; }
    else if (d.k === 'item') { const it = content.items[d.item]; if (it) toast(`${d.d > 0 ? 'Got' : 'Lost'}: ${it.icon} ${it.name}`, d.d > 0 ? 'good' : 'bad', 3600); }
    else if (d.k === 'burnout') toast('🔥 Burnout. Three of these and it is over.', 'bad', 4200);
    else sum[d.k] = (sum[d.k] || 0) + d.d;
  });
  Object.entries(sum).forEach(([k, d]) => {
    if (!d) return;
    if (k === 'cash') { toast(`${d > 0 ? '+' : '−'}£${Math.abs(d)}`, d > 0 ? 'good' : 'bad'); if (d > 0 && !sound) sound = 'coin'; }
    else toast(`${d > 0 ? '+' : '−'}${Math.abs(d)} ${NAMES[k] || k}`, d > 0 ? 'good' : 'bad');
  });
  if (sound) sfx(sound);
}

// ---- menu ------------------------------------------------------------
function showMenu() {
  const close = () => { overlay.innerHTML = ''; overlay.classList.remove('show'); };
  const resume = el('button', { class: 'btn primary' }, 'Back to the game');
  resume.addEventListener('click', close);
  const quit = el('button', { class: 'btn ghost' }, 'Quit to title (progress is saved)');
  quit.addEventListener('click', () => { close(); showTitle(); });
  const s = game.s;
  overlay.innerHTML = '';
  overlay.append(el('div', { class: 'mini menu' }, [
    el('h2', {}, `${s.name}  ·  Week ${s.week}`),
    el('p', { class: 'dim' }, `Production ${game.lvl('production')} · Mixing ${game.lvl('mixing')} · DJing ${game.lvl('djing')} · Schmoozing ${game.lvl('schmooze')}`),
    el('p', { class: 'dim small' }, '⏱ Each week has three blocks of time. ⚡ Actions cost energy; act with too little and you add burnout. Rent is due every four weeks. Miss it twice and it is over. The game saves itself after every choice.'),
    el('div', { class: 'col' }, [resume, muteButton(), quit]),
  ]));
  overlay.classList.add('show');
}

document.addEventListener('keydown', (e) => {
  if (overlay.classList.contains('show') || e.target.tagName === 'INPUT' || !game.s || $('hud').hidden) return;
  const n = parseInt(e.key, 10);
  if (n >= 1 && n <= 9) choose(n - 1);
});

// Load the art list, then start. Without it the game still runs on drawn art.
fetch('art/manifest.json')
  .then((r) => (r.ok ? r.json() : {}))
  .then((m) => { Object.assign(artManifest.scenes, m.scenes || {}); artManifest.portraits.push(...(m.portraits || [])); })
  .catch(() => {})
  .finally(showTitle);
