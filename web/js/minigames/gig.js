// DJ gig: read the room, pick the next record. Resolves with { score, wrecks }.
//
// The crowd secretly wants an energy level from 1 to 5. The description of the
// room is the clue. Play close to it and they stay; jump three or more levels
// from the last record and you trainwreck the mix.

import { sfx } from '../audio.js';
import { el } from '../dom.js';

const CUES = {
  1: ['The room is flagging. People are leaning on things. Someone is yawning with their whole body.', 'It is very early, or very late. People are sitting down, holding their shoes.'],
  2: ['Heads are nodding. Drinks are being held rather than drunk. They want a groove, nothing scary.', 'A gentle sway has broken out. Nobody wants to be startled.'],
  3: ['A proper two-step has started near the front. Shoulders are involved. Keep it rolling.', 'The floor is half full and committed. Steady as she goes.'],
  4: ['Hands are going up. Someone has tied their jumper round their waist. Push it.', 'People are making the face. The screwed-up bass face. They want more.'],
  5: ['It is going OFF. A man is on another man\'s shoulders. Give them everything you have.', 'The walls are sweating. Someone is blowing a whistle they brought from home. Maximum.'],
};
const VAGUE = {
  1.5: 'It is subdued. Could be tired. Could be waiting for something. Hard to say.',
  2.5: 'They are moving, but politely. One wrong record either way and you lose them.',
  3.5: 'There is an energy building. Or it might just be the bar queue.',
  4.5: 'It is loud and it is sweaty. Whether they want more or a breather, you cannot tell.',
};
const CRATE = {
  1: ['Ambient whale thing', 'Chill-out compilation, track 9', 'A song with a real flute'],
  2: ['Mum-friendly disco', 'Slow-burn soul edit', 'Lounge house (lift music)'],
  3: ['Solid house roller', 'Garage classic', 'The one off the advert'],
  4: ['Big-room banger', 'Peak-time techno', 'Bassline that sets off car alarms'],
  5: ['Hardcore from 1993', '170 BPM face-melter', 'Donk'],
};
const GENRE_ENERGY = { house: 3, techno: 4, dnb: 5, garage: 3, hiphop: 2, disco: 2, dubstep: 4, pop: 3 };
const DELTA = [10, 3, -10, -20, -28];
const REACT = [
  ['Yes. That is the one. The whole room moves at once.', 'Perfect. Somebody whoops.', 'Bang on. A stranger points at you approvingly.'],
  ['Close enough. They go with it.', 'Not quite what they wanted, but nobody leaves.'],
  ['Wrong call. A few people drift to the bar.', 'The floor thins. You feel it in your stomach.'],
  ['Oof. People are putting their coats on.', 'A gap opens in front of the booth like a crop circle.'],
  ['Catastrophe. Someone is actually booing.', 'The floor empties as if a fire alarm went off.'],
];

const EVENTS = {
  whitney: {
    text: 'A woman with a large glass of rosé is leaning into the booth. "Play some WHITNEY, love." It is Wendy. She is not going away.',
    opts: [
      { t: 'Play Whitney', d: 9, set: 2, say: 'The whole pub sings. It is not cool. It is, however, a triumph.' },
      { t: '"Maybe later!"', d: -5, say: 'Wendy returns to her table to tell people about you.' },
      { t: '"I only play underground music."', d: -12, say: 'Wendy says a word you did not know she knew.' },
    ],
  },
  cdj: {
    text: 'The left CDJ makes a noise like a kettle and dies. The music stops. Three hundred people turn to look at you.',
    opts: [
      { t: 'Arms up. Pretend it is a breakdown.', skill: 2, d: 12, fail: -10, say: 'They BUY it. When the beat comes back they lose their minds.', sayFail: 'You hold your arms up for nine seconds of total silence. Somebody coughs.' },
      { t: 'Apologise on the mic', d: -6, say: '"Sorry about that, technical issue." The magic dies a little, but the music returns.' },
      { t: 'Hit it', d: 2, say: 'You thump the top of it. It works. Nobody is more surprised than you.' },
    ],
  },
  phone: {
    text: 'A lad is holding his phone up to your face. On the screen, in large letters: "PLAY DRAKE".',
    opts: [
      { t: 'Nod and ignore him', d: -2, say: 'He returns with a brighter phone.' },
      { t: 'Type "NO" on your own phone and hold it up', d: 4, say: 'His mates fall about laughing. You have won the room.' },
      { t: 'Play Drake', d: 3, set: 2, say: 'He films himself the whole time and leaves immediately afterwards.' },
    ],
  },
  fire: {
    text: 'Smoke is coming out of the mixer. Not smoke-machine smoke. Smoke smoke.',
    opts: [
      { t: 'Keep mixing. Commit.', d: 14, say: 'The crowd thinks it is part of the show and starts chanting. A bouncer puts it out with a pint. Legendary.' },
      { t: 'Stop the music and shout "FIRE"', d: -18, say: 'It was a very small fire. The night does not recover.' },
    ],
  },
  usb: {
    text: 'Your USB stick has just shown the words "UNREADABLE DEVICE". You have a backup stick. It contains your folder of unfinished ideas.',
    opts: [
      { t: 'Play the unfinished ideas with total confidence', skill: 3, d: 8, fail: -14, say: 'An eight-bar loop with no drums turns out to be "a moment". You are a genius.', sayFail: 'Track one is called "idea 4 FINAL v2 (bad)". It is.' },
      { t: 'Borrow the last DJ\'s records', d: -3, say: 'You play forty minutes of someone else\'s taste. It is fine.' },
    ],
  },
};

export function runGig(cfg, g, overlay) {
  return new Promise((resolve) => {
    const rnd = () => g.rand();
    const pick = (a) => a[Math.floor(rnd() * a.length)];
    const peak = cfg.peak || 4;
    const rounds = cfg.rounds || 6;
    const hard = cfg.hard || 0;
    const lvl = cfg.level || 1;
    let crowd = cfg.crowd0 || 35;
    let round = 0;
    let last = null;
    let wrecks = 0;
    let want = 2;
    let log = cfg.intro || '';
    const evRounds = {};
    const pool = (cfg.events || (cfg.crowdKind === 'pub' ? ['whitney', 'phone'] : ['cdj', 'phone', 'fire', 'usb'])).slice();
    const nEv = Math.min(pool.length, hard >= 2 ? 2 : 1);
    for (let i = 0; i < nEv; i++) {
      const at = 1 + Math.floor(rnd() * (rounds - 2));
      if (!evRounds[at]) evRounds[at] = pool.splice(Math.floor(rnd() * pool.length), 1)[0];
    }

    const own = (cfg.tracks || []).map((t) => ({ name: `★ ${t.name}`, e: GENRE_ENERGY[t.genre] || 3, own: t.score }));
    const draw = () => {
      if (own.length && rnd() < 0.3) return own[Math.floor(rnd() * own.length)];
      const e = 1 + Math.floor(rnd() * 5);
      return { name: pick(CRATE[e]), e };
    };
    const hand = [];
    for (let e = 1; e <= 5; e++) hand.push({ name: pick(CRATE[e]), e });   // a fair opening hand
    if (own.length) hand[own[0].e - 1] = own[Math.floor(rnd() * own.length)];

    const newWant = () => {
      const f = round / Math.max(1, rounds - 1);
      const arc = f < 0.75 ? 2 + (peak - 2) * (f / 0.75) : peak - (peak - 2) * ((f - 0.75) / 0.25) * 0.6;
      want = Math.max(1, Math.min(5, Math.round(arc + pick([-1, 0, 0, 1]))));
    };
    const cue = () => {
      if (hard && rnd() < 0.25 * hard) {
        const k = Math.max(1.5, Math.min(4.5, want + (rnd() < 0.5 ? -0.5 : 0.5)));
        return VAGUE[k];
      }
      return pick(CUES[want]);
    };

    function finish() {
      const score = Math.max(0, Math.min(100, Math.round(crowd)));
      sfx(score >= 55 ? 'good' : 'bad');
      overlay.innerHTML = '';
      overlay.classList.remove('show');
      resolve({ score, wrecks });
    }

    function render(body) {
      const people = Array.from({ length: 24 }, (_, i) => (i < Math.round(crowd / 100 * 24) ? '<i class="dancer"></i>' : '<i class="dancer gone"></i>')).join('');
      overlay.innerHTML = '';
      overlay.append(el('div', { class: 'mini gig' }, [
        el('h2', {}, `🎧 ${cfg.venue}`),
        el('div', { class: 'dim' }, `Record ${Math.min(round + 1, rounds)} of ${rounds}${last ? `  ·  last played: energy ${'⚡'.repeat(last)}` : ''}`),
        el('div', { class: 'meter big' }, [el('div', { class: 'fill', style: `width:${Math.max(0, Math.min(100, crowd))}%` }), el('span', {}, `Crowd ${Math.max(0, Math.round(crowd))}`)]),
        el('div', { class: 'floor', html: people }),
        ...body,
      ]));
      overlay.classList.add('show');
    }

    function turn() {
      if (crowd <= 0 || round >= rounds) {
        return render([el('p', {}, log), el('p', {}, crowd <= 0 ? 'The floor is empty. The bar staff are stacking chairs around you. You play your last record to a mop.' : 'Last record. The lights come up. People blink at each other like they have been rescued.'),
          el('div', { class: 'row' }, [btn('Lights up', finish, 'primary')])]);
      }
      if (evRounds[round]) {
        const ev = EVENTS[evRounds[round]];
        evRounds[round] = null;
        return render([el('p', {}, log), el('p', { class: 'event' }, ev.text),
          el('div', { class: 'col' }, ev.opts.map((o) => btn(o.t + (o.skill ? `  (DJing ${o.skill}+)` : ''), () => {
            const ok = !o.skill || lvl >= o.skill;
            crowd += ok ? o.d : o.fail;
            if (o.set) last = o.set;
            log = ok ? o.say : o.sayFail;
            sfx(ok && o.d > 0 ? 'coin' : 'bad');
            turn();
          })))]);
      }
      newWant();
      const c = cue();
      render([el('p', {}, log), el('p', { class: 'cue' }, c), el('div', { class: 'dim' }, 'What do you play next?'),
        el('div', { class: 'hand' }, hand.map((card, i) => btn(`${card.name}\n${'⚡'.repeat(card.e)}`, () => play(i), 'card' + (card.own ? ' own' : ''))))]);
    }

    function play(i) {
      const card = hand[i];
      const diff = Math.abs(card.e - want);
      let d = DELTA[diff];
      if (d > 0) d += (lvl - 1) - hard * 2; else d += Math.min(4, lvl - 1);
      if (card.own) d += Math.max(-3, Math.min(5, Math.round((card.own - 55) / 8)));
      let msg = pick(REACT[diff]);
      if (last && Math.abs(card.e - last) >= 3) { d -= 8; wrecks += 1; msg = 'TRAINWRECK. The two records collide like shopping trolleys. ' + msg; }
      if (card.own && diff <= 1) msg += ' And it is YOUR tune. Nobody knows that. You know that.';
      crowd = Math.min(100, crowd + d);
      last = card.e;
      log = msg;
      hand[i] = draw();
      round += 1;
      sfx(d > 0 ? 'coin' : 'bad');
      turn();
    }

    function btn(label, fn, cls = '') {
      const b = el('button', { class: 'btn ' + cls }, label);
      b.addEventListener('click', fn);
      return b;
    }

    turn();
  });
}
