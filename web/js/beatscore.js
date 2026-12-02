// Scoring for the beat maker. DOM-free so the simulator can use it.
//
// pattern: { kick:[16 bools], snare:[..], hat:[..], bass:[..], stab:[..] }
// rules:   per row { req:[steps], ok:[steps] | 'any', none:true }
//          a row with no rule is free and does not count.

export const ROWS = ['kick', 'snare', 'hat', 'bass', 'stab'];
export const ROW_NAMES = { kick: 'Kick', snare: 'Clap', hat: 'Hats', bass: 'Bass', stab: 'Synth' };
export const STEPS = 16;
export const GROOVE_MAX = 55;
export const GEAR_MAX = 15;

export const emptyPattern = () => Object.fromEntries(ROWS.map((r) => [r, Array(STEPS).fill(false)]));

export function rowScore(hits, rule) {
  if (!rule) return null;
  const on = [];
  hits.forEach((h, i) => h && on.push(i));
  if (rule.none) return Math.max(0, 1 - 0.34 * on.length);
  const req = rule.req || [];
  const okAny = rule.ok === 'any';
  const ok = new Set([...(req), ...(okAny ? [] : rule.ok || [])]);
  const wrong = okAny ? 0 : on.filter((i) => !ok.has(i)).length;
  if (!req.length) return Math.max(0, 1 - 0.25 * wrong);
  const got = req.filter((i) => hits[i]).length;
  return Math.max(0, got / req.length - 0.15 * wrong);
}

// opts: { level, gear, bonus, rand } -> { score, fit, rows }
export function scoreBeat(pattern, rules, opts = {}) {
  const rows = {};
  let sum = 0, n = 0;
  for (const r of ROWS) {
    const v = rowScore(pattern[r] || [], rules[r]);
    rows[r] = v;
    if (v !== null) { sum += v; n += 1; }
  }
  const total = ROWS.reduce((t, r) => t + (pattern[r] || []).filter(Boolean).length, 0);
  const fit = total === 0 ? 0 : (n ? sum / n : 1);
  const { level = 1, gear = 0, bonus = 0, rand = 0.5 } = opts;
  // The groove is worth up to 55. The rest is who you are and what you own.
  const parts = { groove: Math.round(fit * GROOVE_MAX), skill: level * 3, gear: Math.min(GEAR_MAX, gear) + bonus };
  const raw = parts.groove + parts.skill + parts.gear + (rand * 6 - 3);
  return { score: Math.max(0, Math.min(100, Math.round(total === 0 ? 0 : raw))), fit, rows, parts };
}

// A pattern that follows the rules, degraded by `sloppiness` (0 = perfect).
// Used by the simulator to stand in for a human.
export function botPattern(rules, sloppiness, rnd) {
  const p = emptyPattern();
  for (const r of ROWS) {
    const rule = rules[r];
    if (!rule || rule.none) continue;
    (rule.req || []).forEach((i) => { if (rnd() > sloppiness) p[r][i] = true; });
    if (rnd() < sloppiness) p[r][Math.floor(rnd() * STEPS)] = true;
  }
  if (rnd() < sloppiness) p.hat[Math.floor(rnd() * STEPS)] = true;
  return p;
}
