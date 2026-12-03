// A scripted player who knows the game. Proves it can be finished and shows
// the pacing. Run: node web/tests/walkthrough.mjs [skill 0-1] [seed]
//
// skill 1 plays every minigame perfectly; 0.7 is a decent human.

import { createGame } from '../js/engine.js';
import { content } from '../js/content/index.js';
import { scoreBeat, botPattern } from '../js/beatscore.js';

export async function walkthrough(skill = 1, seed = 1, log = () => {}) {
  let a = seed >>> 0;
  const rnd = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const runMini = async (cfg) => {
    if (cfg.type === 'beat') {
      const pattern = botPattern(cfg.rules, (1 - skill) * (cfg.sheet || cfg.explicit ? 0.3 : 0.55), rnd);
      return { ...scoreBeat(pattern, cfg.rules, { level: cfg.level, gear: cfg.gear, bonus: cfg.bonus, rand: rnd() }), pattern };
    }
    if (cfg.type === 'gig') return { score: Math.max(0, Math.min(100, Math.round(35 + skill * 50 + (rnd() - 0.5) * 30 - (cfg.hard || 0) * 5 + (cfg.level - 1) * 3))), wrecks: 0 };
    const struck = cfg.clauses.filter((c) => c.trap && rnd() < 0.4 + skill * 0.6).map((c) => c.id);
    return { signed: true, struck, missed: cfg.clauses.filter((c) => c.trap && !struck.includes(c.id)).map((c) => c.id), wrong: 0 };
  };
  const g = createGame({ content, runMini, rng: rnd });
  g.newGame('Walker');
  const s = () => g.s;
  const ended = () => !!content.scenes[g.cur.id].ending;
  const open = () => g.cur.choices.map((c, i) => ({ c, i })).filter((x) => !x.c.reason);
  const find = (re) => open().find((x) => re.test(x.c.t));
  const has = (re) => !!find(re);
  const pick = async (re) => {
    const x = find(re);
    if (!x) throw new Error(`no choice ${re} in "${g.cur.id}" (week ${s().week}): [${g.cur.choices.map((c) => c.t + (c.reason ? ' ✗' + c.reason : '')).join(' | ')}]`);
    await g.choose(x.i);
  };
  const tryPick = async (re) => { if (ended() || !has(re)) return false; await pick(re); return true; };
  const BACK = /^(Leave|🏠 Go home|Back|Close the laptop|Not right now|Retreat|G: Leave|Not yet|Not tonight|Lift B|Actually, no)/;
  const home = async () => {
    for (let i = 0; i < 30 && !ended() && g.cur.id !== 'home'; i++) {
      if (has(BACK)) await pick(BACK);
      else { const o = open(); await g.choose(o[o.length - 1].i); }   // events: take the last (usually cheapest) option
    }
    if (!ended() && g.cur.id !== 'home') throw new Error('could not get home from ' + g.cur.id);
  };
  const go = async (loc) => { await home(); await pick(/Go out/); await pick(loc); };
  const fly = async (city) => { if (s().city === city) return true; await home(); await pick(/Go out/); if (!has(/Leave town/)) return false; await pick(/Leave town/); const ok = await tryPick(new RegExp(content.cities[city].name)); await home(); return ok && s().city === city; };
  const sleep = async () => { await home(); if (!ended()) { await pick(/Call it a week/); await home(); } };
  const rest = async () => { await home(); await tryPick(/lie down/); };
  const energyFor = async (n) => { while (!ended() && s().energy < n && s().slots > 0) await rest(); return s().energy >= n && s().slots > 0; };
  const jam = async (genre) => { await home(); if (!(await energyFor(20))) return false; await pick(/Make a beat/); const ok = await tryPick(new RegExp('Make some ' + genre)); await home(); return ok; };
  const work = async () => { await home(); if (!has(/Work on a commission/) || !(await energyFor(20))) return false; await pick(/Work on a commission/); const x = open().find((o) => o.c.mini); if (!x) { await home(); return false; } await g.choose(x.i); await home(); return true; };
  const takeJobs = async () => {
    await home(); await pick(/Open the laptop/);
    for (let i = 0; i < 4; i++) { const x = open().find((o) => /^📨/.test(o.c.t) && !/DrizzleCoin|Pratt/.test(o.c.t)); if (!x || s().jobs.length >= 2) break; await g.choose(x.i); await pick(/Take the job/); }
    await home();
  };
  const buy = async (loc, re, reserve) => { if (s().cash < reserve) return; await go(loc); await tryPick(re); await home(); };
  const mark = (what) => log(`wk ${String(s().week).padStart(2)}  £${String(s().cash).padStart(5)}  cred ${String(s().cred).padStart(3)}  hype ${String(s().hype).padStart(3)}  soul ${String(s().soul).padStart(3)}  best ${g.best()}  ${what}`);
  const once = {}; const first = (k) => (once[k] ? false : (once[k] = true));

  await home();
  for (let guard = 0; guard < 80 && !ended(); guard++) {
    const f = s().flags; const st = s();
    // ---- story steps, in order ----
    if (!f.met_darren) { await go(/Vape Planet/); await pick(/Forty quid/); await home(); }
    if (!f.met_sarah) { await go(/Wax Lyrical/); await pick(/woman/); await home(); }
    if (st.jobs.some((j) => j.id === 'vape_jingle')) await work();
    if (!g.has('usb')) await jam('House');
    if (f.kev_intro && g.has('usb') && st.city === 'drizzleton' && f.gig_week !== st.week && st.slots > 0 && (await energyFor(25))) { await go(/King.s Arms/); await pick(/landlord/); await tryPick(/Thursday slot/); await home(); }
    if (!f.studio_known && st.doneJobs.includes('vape_jingle') && g.n('gigs') >= 1) { await go(/Wax Lyrical/); await pick(/woman/); await home(); if (first('act2')) mark('→ ACT 2'); }
    if (f.brad_waiting && !f.brad_done && st.city === 'drizzleton') { await go(/King.s Arms/); if (await tryPick(/headset/)) await pick(/Read the contract/); await home(); }
    if (f.ego_jealous && !f.ego_offer && st.city === 'drizzleton') { await go(/King.s Arms/); await pick(/sunglasses/); await tryPick(/My name goes/); await home(); }
    if (f.studio_known && !f.studio_hired && st.city === 'drizzleton' && st.slots > 0) {
      await go(/Drizzleton Studios/); if (await tryPick(/tea order/)) { await pick(/Got it/); await pick(/Make Mike/); await pick(/milk in first/); await pick(/dunked then removed/); await pick(/Big mug, half full/); } await home();
    }
    if (f.studio_hired && st.city === 'drizzleton' && g.n('shifts') < 3 && s().slots >= 2 && (await energyFor(30)) && s().slots >= 2) { await go(/Drizzleton Studios/); await tryPick(/Work a shift/); await home(); }
    if (f.studio_hired && g.n('shifts') >= 2 && !g.has('lawyer_card') && st.city === 'drizzleton') { await go(/Drizzleton Studios/); if (await tryPick(/books/)) await pick(/Thank her/); await home(); }
    if (st.city === 'drizzleton' && !f.london) { for (const it of [/Backup drive/, /cooling pad/, /Proper headphones/, /MIDI keyboard/, /Studio monitors/]) await buy(/Cash Regrettors/, it, 160); }
    if (f.studio_known && !f.london && st.cred >= 30 && g.best() >= 68 && st.city === 'drizzleton') { await go(/Wax Lyrical/); await pick(/woman/); await home(); }
    if (f.london && !f.moved_london) { await home(); await pick(/talk to Mum/); await tryPick(/moving to London/); await home(); if (s().cash >= 100) { await fly('london'); if (first('act3')) mark('→ ACT 3 (London)'); } }

    // ---- London: get signed ----
    if (s().city === 'london' && !f.signed) {
      if (!g.has('black_tee') || !g.has('earplugs')) { await go(/Scamden/); await tryPick(/black T-shirt/); await tryPick(/Earplugs/); await home(); }
      if (g.best() >= 72 || s().cred >= 40) { await go(/Tiny Dog/); if (await tryPick(/Play her/)) { if (await tryPick(/Read it/)) mark('signed: ' + s().flags.signed); } await home(); }
    }
    if (s().city === 'london' && f.moved_london && !f.world) {
      if (f.gig_week !== s().week && has(/./) && (s().hype >= 25 || f.manager) && s().slots > 0 && (await energyFor(30))) { await go(/Fabricate/); await tryPick(/Play Room Three/); await home(); }
      if (g.lvl('mixing') >= 3 && s().slots >= 2 && s().energy >= 30) { await go(/Abbey Toad/); await tryPick(/Assist on a session/); await home(); }
    }

    // ---- the world: two wins ----
    if (s().flags.world && !s().flags.nominated) {
      if (first('act4')) mark('→ ACT 4 (world)');
      const fl = s().flags;
      if (!fl.win_berlin) {
        if (!s().tracks.some((t) => t.genre === 'techno' && t.score >= 75)) { await home(); if (!g.has('sheet_techno') && s().city === 'drizzleton') await buy(/Wax Lyrical/, /./, 0); if (!s().flags.know_techno && !g.has('sheet_techno')) { if (await fly('drizzleton')) { await go(/Wax Lyrical/); await pick(/counter/); await tryPick(/Techno Commandments/); await home(); } } await jam('Techno'); }
        else if (await fly('berlin')) {
          if (!s().flags.sven_tip) { await go(/Späti/); await pick(/Sven/); await home(); }
          if (!s().flags.berg_in && s().slots > 0) { await go(/Bergwerk/); if (await tryPick(/Join the queue/)) { await tryPick(/Helga Hertz/); await tryPick(/Be nothing/); } await home(); }
          if (s().flags.berg_in && s().slots > 0) { await go(/Bergwerk/); if (await tryPick(/Wait by the booth/)) { if (await tryPick(/Play her your techno/)) { if (s().slots > 0 && (await tryPick(/Make a record/))) mark(s().flags.win_berlin ? 'WIN: Berlin' : 'Helga says again'); } } await home(); }
        }
      } else if (!fl.win_ibiza) {
        if (g.lvl('djing') < 4) { if (await fly('berlin')) { if (s().flags.gig_week !== s().week && (await energyFor(30))) { await go(/Bergwerk/); await tryPick(/closing set/); await home(); } } }
        else if (await fly('ibiza')) { if (s().flags.gig_week !== s().week && s().slots > 0 && (await energyFor(30))) { await go(/Amnesiac/); if (await tryPick(/trial night/)) mark(s().flags.win_ibiza ? 'WIN: Ibiza' : 'Paco says again'); await home(); } }
      }
    }
    if (s().flags.nominated) { if (first('act5')) mark('→ ACT 5 (nominated)'); if (await fly('london')) { await go(/Golden Kick Drum/); for (let i = 0; i < 8 && !ended(); i++) await g.choose(open()[0].i); } }

    // ---- fill the rest of the week with paid work and practice ----
    if (!ended()) {
      if (s().act >= 2 || s().doneJobs.includes('vape_jingle')) await takeJobs();
      for (let i = 0; i < 3 && !ended() && s().slots > 0 && s().jobs.length; i++) if (!(await work())) break;
      const want = s().flags.london ? 76 : 70;
      while (!ended() && s().slots > 0 && s().energy >= 20 && g.best() < want) if (!(await jam('House'))) break;
      if (!ended() && s().burnout > 0 && s().slots === 3) { await home(); await tryPick(/whole week off/); await home(); } else await sleep();
    }
  }
  if (ended()) mark('ENDING: ' + content.scenes[g.cur.id].title);
  return { end: ended() ? g.cur.id : 'unfinished', s: s() };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const skill = parseFloat(process.argv[2] || '1');
  const seed = parseInt(process.argv[3] || '1', 10);
  const r = await walkthrough(skill, seed, console.log);
  console.log(`\nskill ${skill}, seed ${seed}: ${r.end} in week ${r.s.week}`);
}
