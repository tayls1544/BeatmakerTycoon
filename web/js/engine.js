// Scene runner. No DOM in here, so the simulator can drive it from node.
//
// A scene:  { art, who, text, enter(s,g), choices, hub }
// A choice: { t, if(s,g), need(s,g) -> string reason when locked,
//             slots, energy, cash, fx(s,g), mini, go }
// `go` is a scene id, a function returning one, '@next' (next queued scene,
// else the home hub) or '@sleep' (end the week).

import { newState, level, saveTo, loadFrom, SAVE_KEY, WEEK_KEY, SLOTS_PER_WEEK } from './state.js';

const CLAMPED = { energy: [0, 100], cred: [0, 100], hype: [0, 100], soul: [0, 100] };

export function createGame({ content, runMini, rng = Math.random, storage = null }) {
  const g = { s: null, cur: null, deltas: [], content };
  const { scenes } = content;

  // ---- helpers handed to content -------------------------------------
  g.rand = () => rng();
  g.int = (a, b) => a + Math.floor(rng() * (b - a + 1));
  g.pick = (arr) => arr[Math.floor(rng() * arr.length)];
  g.chance = (p) => rng() < p;

  g.add = (k, d) => {
    const s = g.s;
    if (!d) return;
    d = Math.round(d);
    if (k === 'cash') {
      if (d > 0 && s.debt > 0) {            // income pays debt first
        const pay = Math.min(d, s.debt);
        s.debt -= pay;
        s.cash += d - pay;
      } else if (d < 0 && s.cash + d < 0) {  // shortfall becomes debt
        s.debt += -(s.cash + d);
        s.cash = 0;
      } else {
        s.cash += d;
      }
    } else {
      const [lo, hi] = CLAMPED[k] || [-Infinity, Infinity];
      s[k] = Math.max(lo, Math.min(hi, (s[k] || 0) + d));
    }
    g.deltas.push({ k, d });
  };
  g.lvl = (skill) => level(g.s.xp[skill] || 0);
  g.xp = (skill, n) => {
    const before = g.lvl(skill);
    g.s.xp[skill] = (g.s.xp[skill] || 0) + n;
    if (g.lvl(skill) > before) g.deltas.push({ k: 'level', skill, d: g.lvl(skill) });
  };
  g.has = (item) => g.s.inv.includes(item);
  g.give = (item) => { if (!g.has(item)) { g.s.inv.push(item); g.deltas.push({ k: 'item', item, d: 1 }); } };
  g.take = (item) => { const i = g.s.inv.indexOf(item); if (i >= 0) { g.s.inv.splice(i, 1); g.deltas.push({ k: 'item', item, d: -1 }); } };
  g.flag = (k, v = true) => { g.s.flags[k] = v; };
  g.is = (k) => !!g.s.flags[k];
  g.count = (k, d = 1) => (g.s.counters[k] = (g.s.counters[k] || 0) + d);
  g.n = (k) => g.s.counters[k] || 0;
  g.later = (weeks, scene, ctx) => g.s.later.push({ week: g.s.week + weeks, scene, ctx });
  g.enqueue = (scene, ctx) => g.s.queue.push({ scene, ctx });
  g.best = () => g.s.tracks.reduce((m, t) => Math.max(m, t.score), 0);
  g.bestTrack = () => g.s.tracks.reduce((m, t) => (!m || t.score > m.score ? t : m), null);

  // ---- scene flow ----------------------------------------------------
  function resolve(v) { return typeof v === 'function' ? v(g.s, g) : v; }

  function buildView() {
    const s = g.s;
    const sc = scenes[s.scene];
    if (!sc) throw new Error('Unknown scene: ' + s.scene);
    const raw = resolve(sc.choices) || [];
    const choices = [];
    for (const c of raw) {
      if (!c || (c.if && !c.if(s, g))) continue;
      let reason = c.need ? c.need(s, g) : null;
      if (typeof reason !== 'string') reason = null;
      if (!reason && c.slots && s.slots < c.slots) reason = 'No time left this week';
      if (!reason && c.cash && s.cash < c.cash) reason = `You need £${c.cash}`;
      choices.push({ ...c, t: resolve(c.t), reason, fumes: !!(c.energy && s.energy < c.energy) });
    }
    g.cur = { id: s.scene, art: s.art, who: resolve(sc.who) || null, text: resolve(sc.text) || '', choices, hub: !!sc.hub, title: resolve(sc.title) || null };
  }

  function goto(id) {
    const s = g.s;
    // bounded loop: a scene's enter() may redirect (e.g. into a fail screen)
    for (let i = 0; i < 5; i++) {
      const sc = scenes[id];
      if (!sc) throw new Error('Unknown scene: ' + id);
      s.scene = id;
      if (sc.art) s.art = resolve(sc.art);
      const redirect = sc.enter ? sc.enter(s, g) : null;
      const fail = content.failCheck(s, g);
      if (fail && !scenes[s.scene].ending) { id = fail; continue; }
      if (typeof redirect === 'string') { id = redirect; continue; }
      break;
    }
    buildView();
    if (storage) saveTo(storage, SAVE_KEY, s);
  }

  function nextQueued() {
    const s = g.s;
    const q = s.queue.shift();
    if (q) { s.ctx = q.ctx || {}; return q.scene; }
    s.ctx = {};
    return content.homeHub(s, g);
  }

  function endWeek() {
    const s = g.s;
    s.week += 1;
    s.slots = SLOTS_PER_WEEK;
    g.add('energy', g.is('hungover') ? 20 : 45);
    g.flag('hungover', false);
    if (s.hype > 15) g.add('hype', s.hype > 40 ? -2 : -1);   // fame fades if you stop feeding it

    // delayed consequences that are now due
    const due = s.later.filter((l) => l.week <= s.week);
    s.later = s.later.filter((l) => l.week > s.week);
    due.forEach((l) => g.enqueue(l.scene, l.ctx));

    content.weekHooks(s, g);

    if ((s.week - 1) % 4 === 0) g.enqueue('rent');

    // one random event most weeks
    if (g.chance(0.65)) {
      const pool = content.weeklyEvents.filter((e) => !s.seen.includes(e.scene) && (!e.if || e.if(s, g)));
      if (pool.length) {
        const e = g.pick(pool);
        s.seen.push(e.scene);
        g.enqueue(e.scene);
      }
    }
    if (storage) {
      // snapshot for "rewind": the state as it is at the start of this week
      const snap = JSON.parse(JSON.stringify(s));
      const q = snap.queue.shift();
      snap.ctx = (q && q.ctx) || {};
      snap.scene = q ? q.scene : content.homeHub(s, g);
      saveTo(storage, WEEK_KEY, snap);
    }
  }

  g.choose = async (i) => {
    const s = g.s;
    const c = g.cur.choices[i];
    if (!c || c.reason) return;
    g.deltas = [];
    if (c.slots) s.slots -= c.slots;
    if (c.cash) g.add('cash', -c.cash);
    if (c.energy) {
      if (s.energy < c.energy) { s.burnout += 1; g.deltas.push({ k: 'burnout', d: 1 }); }
      g.add('energy', -c.energy);
    }
    if (c.fx) c.fx(s, g);
    let dest = c.go;
    if (c.mini) {
      const cfg = resolve(c.mini);
      const result = await runMini(cfg, g);
      const d = cfg.done(result, s, g);
      if (d) dest = d;
    }
    dest = resolve(dest);
    if (dest === '@sleep') { endWeek(); dest = '@next'; }
    if (dest === '@next') dest = nextQueued();
    goto(dest || s.scene);
  };

  // ---- lifecycle -----------------------------------------------------
  g.newGame = (name) => {
    g.s = newState(name);
    g.deltas = [];
    content.refreshBoard(g.s, g);
    goto('intro');
  };
  g.load = (key = SAVE_KEY) => {
    const s = storage && loadFrom(storage, key);
    if (!s || !scenes[s.scene]) return false;
    g.s = s;
    g.deltas = [];
    buildView();
    return true;
  };
  g.hasSave = () => !!(storage && loadFrom(storage, SAVE_KEY));
  g.rewind = () => { if (!g.load(WEEK_KEY)) return false; goto(g.s.scene); return true; };
  g.refresh = buildView;

  return g;
}
