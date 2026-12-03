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

// Filled in at boot from art/manifest.json: which scenes and portraits have image files.
export const artManifest = { scenes: {}, portraits: [] };

export function portraitFor(charId, g) {
  const ch = g.content.chars[charId];
  const box = el('div', { class: 'portrait', title: ch ? ch.name : '' });
  if (artManifest.portraits.includes(charId)) {
    const img = el('img', { src: `art/portraits/${charId}.webp`, alt: ch ? ch.name : '' });
    img.onerror = () => { box.innerHTML = portrait(ch); };
    box.append(img);
  } else box.innerHTML = portrait(ch);
  return box;
}
