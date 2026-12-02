// Content checker and random-walk playthroughs. Run: node web/tests/sim.mjs [runs]
//
// It plays the game many times with a bot of varying skill and reports:
// broken scene links, softlocks, NaN meters, missing art or portraits,
// scenes never reached, and how the runs ended.

import { createGame } from '../js/engine.js';
import { content } from '../js/content/index.js';
import { scoreBeat, botPattern } from '../js/beatscore.js';
import { artKeys } from '../js/art.js';

const RUNS = parseInt(process.argv[2] || '400', 10);
const MAX_STEPS = 4000;

function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

const problems = new Set();
const visited = new Set();
const endings = {};
const weeksAt = {};
const arts = new Set(artKeys());
let maxAct = {};

function play(seed) {
  const rnd = rng(seed);
  const tourist = seed % 2 === 0;        // half the runs cannot fail, to reach late content
  const skill = tourist ? 0.55 + rnd() * 0.45 : rnd();     // 0 = hopeless, 1 = excellent
  const greed = rnd();                   // appetite for dodgy money
  const runMini = async (cfg) => {
    if (cfg.type === 'beat') {
      const pattern = botPattern(cfg.rules, (1 - skill) * (cfg.sheet ? 0.35 : 0.6), rnd);
      return { ...scoreBeat(pattern, cfg.rules, { level: cfg.level, gear: cfg.gear, bonus: cfg.bonus, rand: rnd() }), pattern };
    }
    if (cfg.type === 'gig') return { score: Math.max(0, Math.min(100, Math.round(20 + skill * 60 + rnd() * 30 - (cfg.hard || 0) * 6))), wrecks: rnd() < 0.3 ? 1 : 0 };
    if (cfg.type === 'contract') {
      const struck = cfg.clauses.filter((c) => (c.trap ? rnd() < 0.3 + skill * 0.7 : rnd() < 0.12 * (1 - skill))).map((c) => c.id);
      const signed = rnd() < 0.8;
      return { signed, struck, missed: signed ? cfg.clauses.filter((c) => c.trap && !struck.includes(c.id)).map((c) => c.id) : [], wrong: cfg.clauses.filter((c) => !c.trap && struck.includes(c.id)).length };
    }
    throw new Error('unknown minigame ' + cfg.type);
  };
  const g = createGame({ content, runMini, rng: rnd });
  g.newGame('Bot');
  return (async () => {
    for (let step = 0; step < MAX_STEPS; step++) {
      const cur = g.cur; const s = g.s; const sc = content.scenes[cur.id];
      if (tourist) { s.burnout = 0; s.rentStrikes = 0; s.counters.scandal = 0; s.soul = Math.max(s.soul, 30); if (s.cash < 600) s.cash = 600; s.debt = 0; s.energy = Math.max(s.energy, 60); for (const k of ['production', 'djing', 'schmooze', 'mixing']) s.xp[k] = Math.max(s.xp[k], 400); s.cred = Math.max(s.cred, Math.min(75, s.week * 4)); s.hype = Math.max(s.hype, Math.min(60, s.week * 3)); }
      visited.add(cur.id);
      maxAct[s.act] = (maxAct[s.act] || 0);
      if (cur.art && !arts.has(cur.art)) problems.add(`missing art "${cur.art}" (scene ${cur.id})`);
      if (cur.who && !content.chars[cur.who]) problems.add(`missing character "${cur.who}" (scene ${cur.id})`);
      if (typeof cur.text !== 'string' || /undefined|NaN|\[object/.test(cur.text)) problems.add(`bad text in ${cur.id}: ${String(cur.text).slice(0, 80)}`);
      for (const k of ['cash', 'debt', 'energy', 'cred', 'hype', 'soul', 'week', 'slots']) if (!Number.isFinite(s[k])) problems.add(`${k} is ${s[k]} in ${cur.id}`);
      if (s.slots < 0) problems.add(`negative slots in ${cur.id}`);
      s.inv.forEach((i) => { if (!content.items[i]) problems.add(`unknown item ${i}`); });
      if (sc.ending) { endings[cur.id] = (endings[cur.id] || 0) + 1; (weeksAt[cur.id] = weeksAt[cur.id] || []).push(s.week); return { s, end: cur.id, tourist }; }
      const open = cur.choices.map((c, i) => ({ c, i })).filter((x) => !x.c.reason);
      if (!open.length) { problems.add(`softlock in ${cur.id} (week ${s.week})`); return { s, end: 'softlock' }; }
      // a slightly sensible bot: avoid burning out, sleep when out of time
      let pool = open.filter((x) => !x.c.fumes || rnd() < 0.08);
      if (!pool.length) pool = open;
      const sleep = pool.find((x) => x.c.go === '@sleep');
      const timed = pool.filter((x) => x.c.slots || x.c.mini);
      let pick;
      if (cur.hub && sleep && s.slots === 0) pick = sleep;
      else if (cur.hub && sleep && pool.length > 1 && rnd() < 0.85) { const rest = pool.filter((x) => x !== sleep); pick = rest[Math.floor(rnd() * rest.length)]; }
      else if (timed.length && rnd() < 0.5) pick = timed[Math.floor(rnd() * timed.length)];
      else pick = pool[Math.floor(rnd() * pool.length)];
      if (/ghost|StreamBoost|Buy the plays/.test(pick.c.t) && rnd() > greed) pick = pool[Math.floor(rnd() * pool.length)];
      try { await g.choose(pick.i); } catch (e) { problems.add(`crash from ${cur.id} choosing "${pick.c.t}": ${e.message}`); return { s, end: 'crash' }; }
    }
    return { s: g.s, end: 'timeout' };
  })();
}

const results = [];
for (let i = 1; i <= RUNS; i++) results.push(await play(i * 7919));

const by = {};
results.forEach((r) => { const k = (r.tourist ? 'tourist ' : 'honest  ') + r.end; by[k] = (by[k] || 0) + 1; });
const acts = {};
results.forEach((r) => { acts[r.s.act] = (acts[r.s.act] || 0) + 1; });
const avg = (a) => (a.length ? Math.round(a.reduce((x, y) => x + y, 0) / a.length) : 0);

console.log(`\n${RUNS} runs\n`);
console.log('How runs ended:');
Object.entries(by).sort((a, b) => b[1] - a[1]).forEach(([k, v]) => console.log(`  ${k.padEnd(30)} ${String(v).padStart(4)}  `));
console.log('\nFurthest act reached:', Object.entries(acts).map(([a, n]) => `act ${a}: ${n}`).join(', '));
const unvisited = Object.keys(content.scenes).filter((id) => !visited.has(id));
console.log(`\nScenes: ${Object.keys(content.scenes).length}, never reached: ${unvisited.length}`);
if (unvisited.length) console.log('  ' + unvisited.join(', '));
console.log(`\nProblems: ${problems.size}`);
[...problems].slice(0, 40).forEach((p) => console.log('  ✗ ' + p));
process.exit(problems.size ? 1 : 0);
