// Small DOM helpers shared by the UI and the minigames.

import { portrait } from './art.js';

export function el(tag, attrs = {}, children = []) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === false || v === null || v === undefined) continue;
    if (k === 'html') n.innerHTML = v; else n.setAttribute(k, v === true ? '' : v);
  }
  (Array.isArray(children) ? children : [children]).forEach((ch) => n.append(ch));
  return n;
}

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// **bold**, *italic*, blank line = new paragraph.
export function rich(text) {
  return esc(text).split(/\n\n+/).map((para) => `<p>${para.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>').replace(/\n/g, '<br>')}</p>`).join('');
}

export function portraitFor(charId, g) {
  const ch = g.content.chars[charId];
  return el('div', { class: 'portrait', html: portrait(ch), title: ch ? ch.name : '' });
}
