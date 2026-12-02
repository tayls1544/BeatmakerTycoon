// Beat maker: a 16-step sequencer. Resolves with { score, fit, rows, pattern }.

import { ROWS, ROW_NAMES, STEPS, emptyPattern, scoreBeat } from '../beatscore.js';
import { hit, playLoop, sfx } from '../audio.js';
import { el, portraitFor } from '../dom.js';

export function runBeat(cfg, g, overlay) {
  return new Promise((resolve) => {
    const pattern = emptyPattern();
    if (cfg.start) ROWS.forEach((r) => (cfg.start[r] || []).forEach((v, i) => { pattern[r][i] = !!v; }));
    let loop = null;

    // Two halves of eight steps: side by side on a desktop, stacked on a phone.
    const cells = Object.fromEntries(ROWS.map((r) => [r, []]));
    const grid = el('div', { class: 'seq-halves' });
    for (let half = 0; half < 2; half++) {
      const h = el('div', { class: 'seq-grid' + (half ? ' second' : '') });
      h.append(el('div', { class: 'seq-label' }));
      for (let i = half * 8; i < half * 8 + 8; i++) h.append(el('div', { class: 'seq-num' + (i % 4 === 0 ? ' beat' : '') }, String(i + 1)));
      ROWS.forEach((row) => {
        h.append(el('div', { class: 'seq-label' }, ROW_NAMES[row]));
        for (let i = half * 8; i < half * 8 + 8; i++) {
          const b = el('button', { class: `seq-cell r-${row}` + (Math.floor(i / 4) % 2 ? ' alt' : '') + (pattern[row][i] ? ' on' : ''), 'data-row': row, 'data-step': i, 'aria-label': `${ROW_NAMES[row]} step ${i + 1}` });
          b.addEventListener('click', () => {
            pattern[row][i] = !pattern[row][i];
            b.classList.toggle('on', pattern[row][i]);
            if (pattern[row][i]) hit(row, i);
          });
          cells[row].push(b);
          h.append(b);
        }
      });
      grid.append(h);
    }

    const playBtn = el('button', { class: 'btn', id: 'seq-play' }, '▶ Play');
    const stop = () => { if (loop) { loop.stop(); loop = null; } playBtn.textContent = '▶ Play'; grid.querySelectorAll('.now').forEach((n) => n.classList.remove('now')); };
    playBtn.addEventListener('click', () => {
      if (loop) return stop();
      playBtn.textContent = '■ Stop';
      loop = playLoop(() => pattern, cfg.bpm, (s) => {
        if (!loop) return;
        grid.querySelectorAll('.now').forEach((n) => n.classList.remove('now'));
        ROWS.forEach((r) => cells[r][s].classList.add('now'));
      });
    });
    const clearBtn = el('button', { class: 'btn ghost' }, 'Clear');
    clearBtn.addEventListener('click', () => { ROWS.forEach((r) => pattern[r].fill(false)); grid.querySelectorAll('.on').forEach((n) => n.classList.remove('on')); });
    const doneBtn = el('button', { class: 'btn primary', id: 'seq-done' }, '💾 Bounce it');
    doneBtn.addEventListener('click', () => {
      stop();
      const res = scoreBeat(pattern, cfg.rules, { level: cfg.level, gear: cfg.gear, bonus: cfg.bonus, rand: g.rand() });
      sfx(res.score >= 60 ? 'good' : 'bad');
      overlay.innerHTML = '';
      overlay.classList.remove('show');
      resolve({ ...res, pattern });
    });

    const brief = el('div', { class: 'brief' });
    const head = el('div', { class: 'brief-head' });
    if (cfg.client) head.append(portraitFor(cfg.client, g));
    head.append(el('div', {}, [el('h2', {}, cfg.title), el('div', { class: 'dim' }, `${cfg.bpm} BPM  ·  groove is worth 55  ·  your skill adds +${cfg.level * 3}, your gear +${Math.min(15, cfg.gear) + cfg.bonus}`)]));
    brief.append(head);
    cfg.lines.forEach((ln) => brief.append(el('p', {}, ln)));
    if (cfg.sheet) {
      const sh = el('div', { class: 'sheet' }, [el('strong', {}, '📄 Cheat sheet')]);
      cfg.sheet.forEach((ln) => sh.append(el('div', {}, ln)));
      brief.append(sh);
    } else if (!cfg.explicit) {
      brief.append(el('p', { class: 'dim' }, 'No cheat sheet for this one. Use your ears, or buy the sheet at Wax Lyrical. After you bounce, each part is marked 🔥 right, 😐 close or 🥶 off.'));
    }

    const box = el('div', { class: 'mini seq' }, [brief, grid, el('div', { class: 'row' }, [playBtn, clearBtn, doneBtn])]);
    overlay.innerHTML = '';
    overlay.append(box);
    overlay.classList.add('show');
  });
}
