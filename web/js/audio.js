// All sound is synthesised with Web Audio. No sample files.

let ctx = null;
let master = null;
let noiseBuf = null;
let muted = false;
try { muted = localStorage.getItem('bmt.mute') === '1'; } catch (e) { /* no storage */ }

export const isMuted = () => muted;
export function setMuted(m) {
  muted = m;
  try { localStorage.setItem('bmt.mute', m ? '1' : '0'); } catch (e) { /* no storage */ }
  if (master) master.gain.value = m ? 0 : 0.7;
}

export function ac() {
  if (!ctx) {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return null;
    ctx = new AC();
    master = ctx.createGain();
    master.gain.value = muted ? 0 : 0.7;
    const comp = ctx.createDynamicsCompressor();
    master.connect(comp);
    comp.connect(ctx.destination);
    noiseBuf = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
    const d = noiseBuf.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
  }
  if (ctx.state === 'suspended') ctx.resume();
  return ctx;
}

function env(t, peak, dur) {
  const g = ctx.createGain();
  g.gain.setValueAtTime(peak, t);
  g.gain.exponentialRampToValueAtTime(0.001, t + dur);
  g.connect(master);
  return g;
}
function osc(type, freq, t, dur, dest) {
  const o = ctx.createOscillator();
  o.type = type;
  o.frequency.setValueAtTime(freq, t);
  o.connect(dest);
  o.start(t);
  o.stop(t + dur + 0.02);
  return o;
}
function noise(t, dur, filterType, freq, peak) {
  const src = ctx.createBufferSource();
  src.buffer = noiseBuf;
  const f = ctx.createBiquadFilter();
  f.type = filterType;
  f.frequency.value = freq;
  src.connect(f);
  f.connect(env(t, peak, dur));
  src.start(t, Math.random() * 0.5, dur + 0.02);
}

const ROOT = 55; // A1
export const voices = {
  kick(t) {
    const o = osc('sine', 150, t, 0.35, env(t, 1, 0.35));
    o.frequency.exponentialRampToValueAtTime(42, t + 0.12);
  },
  snare(t) {
    noise(t, 0.16, 'bandpass', 1700, 0.7);
    noise(t + 0.012, 0.12, 'bandpass', 1300, 0.4);
    osc('triangle', 190, t, 0.08, env(t, 0.3, 0.08));
  },
  hat(t) { noise(t, 0.045, 'highpass', 7500, 0.28); },
  bass(t, step = 0) {
    const f = ctx.createBiquadFilter();
    f.type = 'lowpass';
    f.frequency.setValueAtTime(900, t);
    f.frequency.exponentialRampToValueAtTime(180, t + 0.16);
    f.connect(env(t, 0.5, 0.2));
    osc('sawtooth', ROOT * (step % 4 === 2 ? 2 : 1) * (step >= 12 ? 0.89 : step >= 8 ? 1.19 : 1), t, 0.2, f);
  },
  stab(t) {
    const f = ctx.createBiquadFilter();
    f.type = 'lowpass';
    f.frequency.value = 2200;
    f.connect(env(t, 0.16, 0.22));
    [220, 261.6, 329.6].forEach((hz) => osc('sawtooth', hz, t, 0.22, f));
  },
};

// Play one voice now (used when you click a cell).
export function hit(row, step) {
  if (!ac()) return;
  voices[row](ctx.currentTime + 0.005, step);
  count();
}

let hits = 0;
function count() { hits += 1; if (typeof window !== 'undefined') window.__audioHits = hits; }

// Loop a pattern. Returns { stop() }. onStep(i) fires roughly in time for the UI.
export function playLoop(getPattern, bpm, onStep) {
  if (!ac()) return { stop() {} };
  const stepDur = 60 / bpm / 4;
  let step = 0;
  let nextT = ctx.currentTime + 0.06;
  const timer = setInterval(() => {
    while (nextT < ctx.currentTime + 0.12) {
      const pat = getPattern();
      for (const row of Object.keys(voices)) {
        if (pat[row] && pat[row][step]) { voices[row](nextT, step); count(); }
      }
      const s = step;
      setTimeout(() => onStep && onStep(s), Math.max(0, (nextT - ctx.currentTime) * 1000));
      step = (step + 1) % 16;
      nextT += stepDur;
    }
  }, 25);
  return { stop() { clearInterval(timer); } };
}

// UI sound effects: tiny blips.
const SFX = {
  click: [[660, 0.04, 'square', 0.08]],
  coin: [[988, 0.06, 'square', 0.1], [1319, 0.14, 'square', 0.1, 0.06]],
  bad: [[196, 0.12, 'sawtooth', 0.12], [147, 0.22, 'sawtooth', 0.12, 0.1]],
  good: [[523, 0.08, 'triangle', 0.16], [659, 0.08, 'triangle', 0.16, 0.08], [784, 0.2, 'triangle', 0.16, 0.16]],
  level: [[523, 0.07, 'square', 0.1], [659, 0.07, 'square', 0.1, 0.07], [784, 0.07, 'square', 0.1, 0.14], [1047, 0.25, 'square', 0.1, 0.21]],
  strike: [[300, 0.06, 'sawtooth', 0.08]],
  fanfare: [[392, 0.15, 'triangle', 0.18], [523, 0.15, 'triangle', 0.18, 0.15], [659, 0.15, 'triangle', 0.18, 0.3], [784, 0.5, 'triangle', 0.18, 0.45]],
};
export function sfx(name) {
  if (muted || !SFX[name] || !ac()) return;
  const t0 = ctx.currentTime + 0.005;
  SFX[name].forEach(([hz, dur, type, vol, at = 0]) => osc(type, hz, t0 + at, dur, env(t0 + at, vol, dur)));
}
