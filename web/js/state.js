// Game state: a plain JSON-serialisable object, plus save helpers.

export const SAVE_KEY = 'bmt.save.v1';
export const WEEK_KEY = 'bmt.weekstart.v1';
export const VERSION = 1;
export const SLOTS_PER_WEEK = 3;

export function newState(name = 'You') {
  return {
    v: VERSION,
    name,
    week: 1,
    slots: SLOTS_PER_WEEK,
    cash: 80,
    debt: 0,
    energy: 100,
    cred: 0,
    hype: 0,
    soul: 70,
    burnout: 0,
    xp: { production: 0, mixing: 0, djing: 0, schmooze: 0 },
    inv: [],
    flags: {},
    counters: {},
    city: 'drizzleton',
    act: 1,
    scene: 'intro',
    art: 'bedroom',
    ctx: {},
    tracks: [],
    jobs: [],      // accepted commissions: {id, due, tries, pattern}
    board: [],     // commission ids currently on offer
    doneJobs: [],
    later: [],     // delayed consequences: {week, scene, ctx}
    queue: [],     // scenes waiting to play: {scene, ctx}
    seen: [],      // weekly events already shown
    rentStrikes: 0,
  };
}

// xp 15 -> level 2, 60 -> 3, 135 -> 4, 240 -> 5, 375 -> 6 ... capped at 10
export const level = (xp) => Math.min(10, 1 + Math.floor(Math.sqrt(xp / 15)));

export function saveTo(storage, key, s) {
  try { storage.setItem(key, JSON.stringify(s)); } catch (e) { /* storage full or blocked */ }
}

export function loadFrom(storage, key) {
  try {
    const raw = storage.getItem(key);
    if (!raw) return null;
    const s = JSON.parse(raw);
    if (!s || s.v !== VERSION) return null;
    return { ...newState(s.name), ...s };
  } catch (e) {
    return null;
  }
}
