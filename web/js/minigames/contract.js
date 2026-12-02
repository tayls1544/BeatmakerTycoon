// Contract: strike the clauses you do not like, then sign or walk.
// Resolves with { signed, struck:[ids], missed:[trap ids left in], wrong:n }.

import { sfx } from '../audio.js';
import { el } from '../dom.js';

export function runContract(cfg, g, overlay) {
  return new Promise((resolve) => {
    const struck = new Set();
    const hinted = new Set(cfg.clauses.filter((c) => c.trap).slice(0, cfg.hints || 0).map((c) => c.id));

    function result(signed) {
      const missed = signed ? cfg.clauses.filter((c) => c.trap && !struck.has(c.id)).map((c) => c.id) : [];
      const wrong = cfg.clauses.filter((c) => !c.trap && struck.has(c.id)).length;
      return { signed, struck: [...struck], missed, wrong };
    }

    function reveal(signed) {
      const res = result(signed);
      sfx(signed && !res.missed.length ? 'good' : signed ? 'bad' : 'click');
      const list = el('ol', { class: 'clauses reveal' }, cfg.clauses.map((c) => {
        const cut = struck.has(c.id);
        const verdict = c.trap ? (cut ? '✅ Trap. You caught it.' : signed ? '❌ Trap. You signed it.' : '⚠️ That was a trap.') : (cut ? '😬 That one was fine.' : '');
        return el('li', { class: (cut ? 'struck ' : '') + (c.trap ? 'trap' : '') }, [el('span', {}, c.text), verdict ? el('div', { class: 'verdict' }, verdict + (c.why ? ' ' + c.why : '')) : '']);
      }));
      const b = el('button', { class: 'btn primary' }, 'Continue');
      b.addEventListener('click', () => { overlay.innerHTML = ''; overlay.classList.remove('show'); resolve(res); });
      overlay.innerHTML = '';
      overlay.append(el('div', { class: 'mini contract' }, [el('h2', {}, signed ? '🖊️ Signed.' : '🚪 You walked.'), el('div', { class: 'paper' }, [list]), el('div', { class: 'row' }, [b])]));
    }

    function render() {
      const list = el('ol', { class: 'clauses' }, cfg.clauses.map((c) => {
        const li = el('li', { class: (struck.has(c.id) ? 'struck' : '') + (hinted.has(c.id) ? ' hinted' : ''), 'data-id': c.id, tabindex: '0', role: 'button' }, [el('span', {}, c.text), hinted.has(c.id) ? el('div', { class: 'verdict' }, '🪪 Karen has circled this one in red.') : '']);
        const toggle = () => { if (struck.has(c.id)) struck.delete(c.id); else struck.add(c.id); sfx('strike'); render(); };
        li.addEventListener('click', toggle);
        li.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
        return li;
      }));
      const sign = el('button', { class: 'btn primary', id: 'contract-sign' }, '🖊️ Sign it');
      sign.addEventListener('click', () => reveal(true));
      const walk = el('button', { class: 'btn ghost', id: 'contract-walk' }, '🚪 Walk away');
      walk.addEventListener('click', () => reveal(false));
      overlay.innerHTML = '';
      overlay.append(el('div', { class: 'mini contract' }, [
        el('h2', {}, `📜 ${cfg.title}`),
        el('div', { class: 'dim' }, `between you and ${cfg.party}`),
        el('p', { class: 'dim' }, 'Click a clause to strike it out. Strike the traps. Strike too many fair ones and they will take offence.'),
        el('div', { class: 'paper' }, [list]),
        el('div', { class: 'row' }, [sign, walk]),
      ]));
      overlay.classList.add('show');
    }
    render();
  });
}
