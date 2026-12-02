// Act 3: London. Two label HQs, a studio, a club, and the small print.

import { items, takeJob, addLocations, addWeekHook, beatMini } from './core.js';

addLocations(
  { id: 'ldn_megalith', city: 'london', icon: '🏢', name: 'Megalith Records HQ' },
  { id: 'ldn_tinydog', city: 'london', icon: '🐕', name: 'Tiny Dog Recordings' },
  { id: 'ldn_toad', city: 'london', icon: '🎚️', name: 'Abbey Toad Studios' },
  { id: 'ldn_fabricate', city: 'london', icon: '🪩', name: 'Fabricate (club)' },
  { id: 'ldn_market', city: 'london', icon: '🛍️', name: 'Scamden Market' },
  { id: 'awards_carpet', city: 'london', icon: '🏆', name: 'The Golden Kick Drum Awards', if: (s) => s.flags.nominated },
);

const goal = (g, t) => g.flag('goal', t);
const thisWeek = (s, k) => s.flags[k] === s.week;
export const WORLD_AT = 110;   // hype + cred needed, after a release, for the world to call

// What you actually take home from a gig once everyone has had their slice.
export function gigPay(s, g, amount) {
  let pay = amount;
  if (s.flags.mega_360) pay -= Math.round(amount * 0.3);
  if (s.flags.manager && !s.flags.brad_fired) pay -= Math.round(amount * (s.flags.brad_emo ? 0.5 : 0.2));
  g.add('cash', pay);
  return pay;
}

// Putting a record out. Returns nothing; sets flags and meters.
function release(s, g, score, how) {
  g.flag('released'); g.flag('release_score', score);
  if (how === 'major') { g.add('hype', 15 + Math.round((score - 50) / 2)); g.add('cred', score >= 80 ? 3 : -3); g.add('soul', -6); }
  if (how === 'indie') { g.add('hype', 6 + Math.round((score - 50) / 3)); g.add('cred', 4 + Math.round((score - 55) / 3)); g.add('soul', 4); }
  if (how === 'self') { g.add('hype', 3 + Math.round((score - 55) / 4)); g.add('cred', 3); g.add('soul', 2); }
  if (s.flags.release_sampled) g.later(4, 'ev_lawsuit');
}

export const act3Scenes = {
  arrive_london: {
    art: 'train', title: 'ACT 3: GETTING SIGNED',
    enter: (s, g) => { g.flag('arrived_london'); g.flag('moved_london'); s.act = 3; goal(g, 'Get a demo into a label: Megalith Records or Tiny Dog Recordings. You need to get in the room.'); },
    text: 'The 07:14 to London, delayed by "a swan at Peterborough". You have a rucksack, a laptop, a demo USB shaped like a tiny guitar and a sandwich that cost £9.\n\nOut of the window, the country gets less green and more expensive.\n\nBy lunchtime you have a room: a converted airing cupboard in Zone 4, advertised as a "creative micro-loft". **Rent is now £380 every four weeks.** The boiler is your flatmate. The other flatmate is called Hugo and communicates by laminated note.\n\nYou are in London. Nobody has noticed.',
    choices: [{ t: 'Make them notice', go: 'home' }],
  },

  // ---- Scamden Market ------------------------------------------------
  ldn_market: {
    art: 'market',
    text: 'Scamden Market. Four hundred stalls selling the same three things: incense, band T-shirts for bands that never existed, and "vintage" jackets made last Tuesday.\n\nA coffee cart is charging £4.80 for an oat flat white and there is a queue.',
    choices: (s, g) => [
      { t: `☕ Oat flat white, extra hot  (£5)`, if: () => !g.has('flat_white'), cash: 5, fx: () => g.give('flat_white'), go: 'ldn_market' },
      ...['hivis', 'black_tee', 'earplugs'].filter((i) => !g.has(i)).map((i) => ({ t: `${items[i].icon} ${items[i].name}  (£${items[i].price})`, cash: items[i].price, fx: () => g.give(i), go: 'ldn_market' })),
      { t: '🥙 A falafel wrap the size of your forearm  (£9, +20 energy, once a week)', cash: 9, need: () => (thisWeek(s, 'falafel_week') ? 'You are still digesting the last one' : null), fx: () => { g.add('energy', 20); g.flag('falafel_week', s.week); }, go: 'ldn_market' },
      { t: 'Leave', go: 'map' },
    ],
  },

  // ---- Megalith Records ----------------------------------------------
  ldn_megalith: {
    art: 'ldn_street',
    text: (s) => (s.flags.megalith_in
      ? 'The Megalith Building. Forty floors of mirrored glass, so that the label can look at itself.'
      : 'The Megalith Building. Forty floors of mirrored glass, so that the label can look at itself. Somewhere up there is Chad Wellington-Smythe, and the deal that changes everything.\n\nBy the revolving door, a courier in hi-vis is having a cigarette and a small existential crisis.'),
    choices: (s) => [
      { t: 'Go in', go: 'lobby' },
      { t: 'Talk to the courier', if: () => !s.flags.megalith_in, go: 'courier' },
      { t: 'Leave', go: 'map' },
    ],
  },
  courier: {
    art: 'ldn_street',
    enter: (s, g) => { if (!s.flags.know_tabitha) { g.flag('know_tabitha'); g.xp('schmooze', 4); } },
    text: '"Demo, is it?" He does not wait for an answer. "You won\'t get past Tabitha. Nobody gets past Tabitha. A bloke tried to abseil in once. She had him invoiced."\n\nHe takes a long drag.\n\n"Two things get through that lobby. One: people like me. Hi-vis, parcel, look bored, walk fast. Nobody stops a delivery. Two: an **oat flat white, extra hot**. She\'s been on reception since six and they don\'t let her leave the desk. Don\'t say I told you."',
    choices: [{ t: 'Useful man', go: 'ldn_megalith' }],
  },
  lobby: {
    art: 'lobby', who: 'tabitha',
    enter: (s) => (s.flags.megalith_in ? 'lobby_known' : null),
    text: 'The lobby is the size of a cathedral and about as welcoming. A single white desk. A single white orchid. Behind them, a receptionist with a headset and the eyes of a customs officer.\n\n"Welcome to Megalith, where music becomes *assets*. Do you have an appointment?"',
    choices: (s, g) => [
      { t: '"I have a demo for Chad Wellington-Smythe."', go: 'lobby_fail_demo' },
      { t: '"I\'m his nephew."', go: 'lobby_fail_nephew' },
      { t: '☕ Put the oat flat white on the desk and say nothing', if: () => g.has('flat_white'), fx: () => { g.take('flat_white'); g.flag('megalith_in'); g.xp('schmooze', 8); }, go: 'lobby_coffee' },
      { t: '🦺 Walk past briskly in the hi-vis: "Delivery for Wellington-Smythe"', if: () => g.has('hivis'), fx: () => { g.flag('megalith_in'); g.xp('schmooze', 6); }, go: 'lobby_hivis' },
      { t: 'Charm her with pure charisma  (Schmoozing 5)', need: () => (g.lvl('schmooze') < 5 ? 'You do not have the charisma. Yet.' : null), fx: () => g.flag('megalith_in'), go: 'lobby_charm' },
      { t: 'Retreat', go: 'ldn_megalith' },
    ],
  },
  lobby_known: { art: 'lobby', who: 'tabitha', text: '"Oh. You." Tabitha does not look up. "Lift B. If anyone asks, you\'re here about the plants."', choices: [{ t: 'Lift B', go: 'lift' }, { t: 'Leave', go: 'map' }] },
  lobby_fail_demo: { art: 'lobby', who: 'tabitha', enter: (s, g) => g.add('energy', -5), text: '"A *demo*." She says it the way you would say "a rash".\n\n"Mr Wellington-Smythe does not accept unsolicited material. It can be submitted through our online portal, where it will be listened to by nobody, for ever."\n\nShe presses something under the desk. A security guard the size of a wardrobe materialises and walks you to the pavement with great gentleness.', choices: [{ t: 'Regroup', go: 'ldn_megalith' }] },
  lobby_fail_nephew: { art: 'lobby', who: 'tabitha', enter: (s, g) => g.add('energy', -5), text: '"Mr Wellington-Smythe *had* a nephew," says Tabitha. "He had him removed from the will, the family and, I believe, the photographs."\n\nThe wardrobe-shaped guard appears. You are on the pavement before you can finish the word "uncle".', choices: [{ t: 'Regroup', go: 'ldn_megalith' }] },
  lobby_coffee: { art: 'lobby', who: 'tabitha', text: 'Tabitha looks at the cup. She looks at you. She lifts the lid, checks the temperature with one finger and closes her eyes.\n\n"...Extra hot."\n\nSomething in her face changes. For a moment she is not a receptionist. She is a person who has been awake since five.\n\n"He\'s in until four. **Lift B.** I never saw you. I have never seen anyone."', choices: [{ t: 'Lift B', go: 'lift' }] },
  lobby_hivis: { art: 'lobby', who: 'tabitha', text: 'You put the vest on, pick up a cardboard box from beside the bins and walk in like someone who is late and underpaid.\n\n"Delivery for Wellington-Smythe."\n\nTabitha does not even look up. "Lift B. Twenty-three. Don\'t use the nice lift."\n\nNobody questions hi-vis. It is the closest thing humanity has to an invisibility cloak.', choices: [{ t: 'Lift B', go: 'lift' }] },
  lobby_charm: { art: 'lobby', who: 'tabitha', text: 'You lean on the desk and ask how her day is going. Not the way people ask. The way people *mean*.\n\nTabitha talks for six minutes. You learn about the orchid (plastic), the headset (chafes) and a man called Piers in Legal (dreadful).\n\n"Nobody ever asks," she says. "Lift B. Go on. And if Piers gets in, take the stairs."', choices: [{ t: 'Lift B', go: 'lift' }] },
  lift: {
    art: 'lift',
    text: 'Lift B. It smells of expensive carpet and other people\'s ambition. The buttons are unlabelled except for small brass plaques.',
    choices: (s) => [
      { t: '40: The Chairman\'s Aquarium', go: 'lift_aquarium' },
      { t: '23: Artists & Repertoire', go: 'chad_office' },
      { t: '12: Legal', go: 'lift_legal' },
      { t: 'B2: Recoupment', go: 'lift_recoup' },
      { t: 'G: Leave the building', go: 'map' },
    ],
  },
  lift_aquarium: { art: 'lift', text: 'The doors open onto a floor that is entirely fish tank.\n\nEach fish has a little brass name tag. You read a few: *The Moist Boys. Sandra K. DJ Regret.* A cleaner mopping nearby follows your gaze.\n\n"Named after the acts he\'s dropped," she says. "He likes to watch them go round."\n\nThere is one empty tank with a blank tag.', choices: [{ t: 'Back in the lift. Quickly.', go: 'lift' }] },
  lift_legal: { art: 'lift', enter: (s, g) => g.flag('legal_tip'), text: 'Floor 12. A hundred lawyers at a hundred desks, typing in total silence. One of them, eating a sad salad, glances at you.\n\n"Lost? Take some free advice, it\'s the only free thing in the building. If a contract says **in perpetuity** or **throughout the universe**, strike it. If it says anything is **recoupable**, find out exactly *what*. And if it mentions your **vibe**..." He shudders. "I wrote that clause. I\'m not proud."', choices: [{ t: 'Thank the sad lawyer', go: 'lift' }] },
  lift_recoup: { art: 'lift', enter: (s, g) => g.add('soul', -1), text: 'The basement. Strip lights. Rows of trestle tables.\n\nA dozen people in faded tour T-shirts are stuffing promotional flyers into envelopes. You recognise one of them from a festival poster, years ago.\n\n"We\'re *recouping*," he says, without stopping. "I owe them forty-eight grand for a video with a horse in it. I\'ve got it down to forty-seven nine."\n\nThe lift doors close very slowly.', choices: [{ t: 'Up. Up. Go up.', go: 'lift' }] },

  chad_office: {
    art: 'office', who: 'chad',
    enter: (s, g) => { if (s.flags.signed) return 'chad_signed'; return null; },
    text: (s, g) => (!s.flags.chad_met2
      ? '"Good lord. The *mop*."\n\nChad Wellington-Smythe does not get up. Behind him, London is spread out like something he has ordered.\n\n"I don\'t know how you got past Tabitha and I shall have someone find out. But you are here, and my two o\'clock has overdosed on kombucha, so. You have eight seconds of my ears. Play."'
      : '"You again. Has something changed, or are you simply persistent? I can\'t sign *persistent*. We tried. It toured badly."'),
    choices: (s, g) => [
      { t: '💾 Hand over the USB', if: () => g.has('usb'), fx: () => g.flag('chad_met2'), go: () => (g.best() >= 70 && s.hype >= 20 ? 'chad_offer' : g.best() < 70 ? 'chad_no_track' : 'chad_no_numbers') },
      { t: 'Leave', go: 'lift' },
    ],
  },
  chad_no_track: { art: 'office', who: 'chad', enter: (s, g) => { if (!g.has('sheet_pop')) g.give('sheet_pop'); }, text: (s, g) => `He listens for exactly eight seconds and removes one earbud between finger and thumb.\n\n"It's *fine*. I have a hundred fines in a drawer. The drawer is called 'no'."\n\nHe slides a laminated card across the desk. "This is what a hit looks like. We had a consultancy draw it. Go away and come back with something that isn't *fine*."\n\n*(He wants a track scoring 70+. Your best is ${g.best()}.)*`, choices: [{ t: 'Take the laminate', go: 'lift' }] },
  chad_no_numbers: { art: 'office', who: 'chad', text: (s) => `He listens for eight seconds. Then, to your astonishment, nine.\n\n"Hm. That is not nothing." He taps at a laptop. "But who *are* you? I've looked you up. You have the online presence of a lighthouse keeper. I don't sign music. I sign **numbers** that happen to have music attached."\n\n"Come back when strangers have heard of you."\n\n*(He wants Hype of 20+. You have ${s.hype}.)*`, choices: [{ t: 'Numbers. Right.', go: 'lift' }] },
  chad_offer: {
    art: 'office', who: 'chad',
    text: 'He listens for eight seconds. Then twenty. Then he takes the *other* earbud and puts that in as well.\n\nWhen it ends he is quiet for a moment.\n\n"Well. Damn." He says it like a man who has found a banknote in an old coat. "I can sell that. I can sell *you*, with some work on the hair."\n\nHe presses a button. A contract rises out of the desk on a little motorised tray.\n\n"**Five thousand pounds**, today. Megalith\'s standard agreement. Nobody reads it, it\'s terribly dull. Sign at the bottom, there\'s a good producer."',
    choices: (s, g) => [
      {
        t: '📜 Read it anyway',
        mini: () => ({
          type: 'contract', title: 'Exclusive Recording Agreement', party: 'Megalith Records (a division of Megalith Holdings (Cayman) Ltd)',
          hints: g.has('lawyer_card') ? 2 : 0,
          clauses: [
            { id: 'adv', text: 'The Label shall pay the Artist an advance of £5,000, recoupable from the Artist\'s royalties.', why: 'Standard. An advance is a loan against your own earnings.' },
            { id: 'perp', trap: true, text: 'The Label shall own all master recordings in perpetuity, throughout the universe, in all formats now known or yet to be invented.', why: 'For ever. Everywhere. Including space.' },
            { id: 'deliver', text: 'The Artist shall deliver one single within eight weeks of signing.' },
            { id: '360', trap: true, text: 'The Label shall receive 30% of the Artist\'s income from live performance, merchandise, DJ fees and personal gifts, including birthdays.', why: 'A "360 deal". They take a cut of everything, including your birthday.' },
            { id: 'rate', text: 'The Artist shall receive a royalty of 18% of net receipts.', why: 'Low, but normal for a major.' },
            { id: 'costs', trap: true, text: 'All costs incurred by the Label, including executive travel, lunches and wellbeing, shall be recoupable from the Artist.', why: 'You would be paying for Chad\'s lunches. All of them.' },
            { id: 'promo', text: 'The Label shall release and promote the single in good faith.' },
            { id: 'vibe', trap: true, text: 'The Label may alter the Artist\'s name, sound, appearance or general vibe at its sole discretion.', why: 'Your NAME. Your VIBE.' },
          ],
          done: (r) => {
            g.xp('schmooze', 10);
            s.ctx = { c: r };
            if (!r.signed) { g.add('soul', 4); return 'chad_walk'; }
            if (r.wrong >= 2) return 'chad_withdraw';
            g.flag('signed', 'major'); r.missed.forEach((m) => g.flag('mega_' + m));
            const clean = r.missed.length === 0;
            g.add('cash', clean ? 3000 : 5000); g.add('hype', 10); g.add('cred', 4); g.add('soul', clean ? 0 : -3 * r.missed.length);
            takeJob(s, g, 'single_major');
            if (!g.has('sheet_pop')) g.give('sheet_pop');
            if (r.missed.includes('vibe')) g.later(3, 'ev_rebrand');
            if (r.missed.includes('costs')) g.later(7, 'ev_statement');
            goal(g, 'Deliver your first single for Megalith (Work on a commission). They want Radio EDM.');
            return clean ? 'chad_signed_clean' : 'chad_signed_bad';
          },
        }),
      },
      { t: '"I need to think about it."', go: 'lift' },
    ],
  },
  chad_walk: { art: 'office', who: 'chad', text: '"You\'re *leaving*?" Chad looks genuinely puzzled, like a man whose dog has started speaking French. "People don\'t leave. People cry and sign."\n\nHe recovers. "The offer stands until I forget your face. So, roughly Thursday."', choices: [{ t: 'Walk out with your vibe intact', go: 'lift' }] },
  chad_withdraw: { art: 'office', who: 'chad', text: 'Chad looks at the contract. There is more crossing-out than contract.\n\n"You have struck the clause where we *promote your record*. You have struck the clause where we *pay you*."\n\nHe presses the button. The contract descends into the desk.\n\n"Megalith does not negotiate with talent. Come back when you have learned to read, or not at all."\n\n*(Strike only the traps. You can try again.)*', choices: [{ t: 'Too much pen', go: 'lift' }] },
  chad_signed_clean: { art: 'office', who: 'chad', text: 'Chad reads your amendments. A muscle moves in his jaw.\n\n"You\'ve taken out the universe. You\'ve taken out my *lunches*."\n\nHe makes a call. You hear the word "Legal" and a long sigh.\n\n"Fine. Without those, the advance is three thousand, not five. That is what a spine costs." He signs. "Welcome to Megalith. Try to be a hit, it makes the paperwork so much nicer."\n\n*You are signed to a major label, and you still own your name. £3,000 advance. They want a single.*', choices: [{ t: 'Signed!', go: 'lift' }] },
  chad_signed_bad: { art: 'office', who: 'chad', text: '"Splendid." The contract is whisked away before the ink is dry. Somewhere a printer starts up. It sounds like it is laughing.\n\n"Welcome to the Megalith family. The money will be in your account by five. Do try to enjoy it. It is, technically, *yours*. For now."\n\n*You are signed to a major label. £5,000 advance. You may have missed something in the small print. They want a single.*', choices: [{ t: 'Five grand! What could go wrong', go: 'lift' }] },
  chad_signed: {
    art: 'office', who: 'chad',
    text: (s) => (s.flags.signed === 'major'
      ? (s.flags.released ? '"Ah, the asset. The single is *performing*. That\'s the word the spreadsheet uses. Go and be seen somewhere."' : '"Where is my single? I have a release slot and a marketing budget. Which, incidentally, you are paying for."')
      : s.flags.signed === 'self' ? '"You released it *yourself*?" Chad looks at you the way one looks at a man selling batteries from a suitcase. "How enterprising. Do send a postcard from obscurity."'
      : '"You signed with the *dog* woman." Chad looks at you with something close to pity. "How adorable. Do send a postcard from obscurity."'),
    choices: [{ t: 'Leave', go: 'lift' }],
  },
  single_done: {
    art: 'office', who: 'chad',
    enter: (s, g) => { g.flag('release_sampled', !!s.flags.use_sample); release(s, g, s.ctx.result.score, 'major'); goal(g, 'Your single is out. Build your name: you need Hype + Cred of 110 before the wider world calls.'); },
    text: (s) => `Megalith releases your single on a Friday, with a marketing plan called **"Project Earworm"**.\n\nBy Monday it is on a playlist called *Beats to Reply to Emails To*. By Wednesday it is in an advert for car insurance. Your mum hears it in a supermarket and tells the entire queue.\n\n${s.ctx.result.score >= 80 ? 'It is, annoyingly, a genuinely good record. Even the purists say so, quietly.' : 'The purists call it "wallpaper". They are not entirely wrong.'}\n\nYour royalty statement says you have earned £0.00, because you are "unrecouped". You look this word up. It means: *they get paid first*.`,
    choices: [{ t: 'A hit! Sort of!', go: 'home' }],
  },

  // ---- Tiny Dog Recordings -------------------------------------------
  ldn_tinydog: {
    art: 'arch', who: 'priya',
    enter: (s) => (s.flags.signed ? 'tinydog_signed' : null),
    text: (s) => (!s.flags.met_priya
      ? 'A railway arch in Peckham. Trains rumble overhead every four minutes. Inside: a desk, a wall of records, a kettle, and a small scruffy dog asleep on a pile of unsold vinyl.\n\n"Mind Biscuit, she bites A&Rs." The woman at the desk grins. "I\'m **Priya**. This is Tiny Dog Recordings. It\'s me, the dog and an overdraft. We put out records we love and then we worry about it."\n\n"You\'ve got a stick in your hand. Go on, then."'
      : '"Hiya! Biscuit, look who it is." The dog opens one eye and closes it again. "Got something new for me?"'),
    choices: (s, g) => [
      { t: '💾 Play her your best track', if: () => g.has('usb'), fx: () => g.flag('met_priya'), go: () => (g.best() >= 72 || s.cred >= 40 ? 'priya_offer' : 'priya_no') },
      { t: 'Leave', go: 'map' },
    ],
  },
  priya_no: { art: 'arch', who: 'priya', text: (s, g) => `Priya listens to the whole thing. All of it. With her eyes shut. A train goes over and she waits for it to pass, then rewinds eight bars so she does not miss anything.\n\n"Okay. I like *you*. There's something in there. But it's not finished cooking, is it? You know it's not."\n\n"Come back when it's the one you'd play your mum AND your worst enemy."\n\n*(She wants a track scoring 72+, or Cred of 40+. Your best is ${g.best()}, your cred is ${s.cred}.)*`, choices: [{ t: 'She listened to the whole thing', fx: (s, g) => g.add('soul', 1), go: 'map' }] },
  priya_offer: {
    art: 'arch', who: 'priya',
    text: 'Priya listens to the whole thing with her eyes shut. When it finishes she does not say anything. She plays it again.\n\nBiscuit has woken up and is wagging at the speaker.\n\n"Well, the dog likes it, and she hated the last four." Priya opens a drawer and pulls out two pieces of paper, slightly coffee-stained.\n\n"I can\'t give you Megalith money. I can give you **£400**, half of everything it makes, and my word. Read it properly. I *want* you to read it."',
    choices: (s, g) => [
      {
        t: '📜 Read it',
        mini: () => ({
          type: 'contract', title: 'Single Release Agreement', party: 'Tiny Dog Recordings (Priya, and a dog)',
          hints: g.has('lawyer_card') ? 2 : 0,
          clauses: [
            { id: 'split', text: 'Profits shall be split 50/50 between the Artist and the Label after agreed costs.' },
            { id: 'adv', text: 'The Label shall pay the Artist an advance of £400.' },
            { id: 'licence', text: 'The Label licenses the recording for seven years, after which all rights return to the Artist.', why: 'A licence, not ownership. This is the good version.' },
            { id: 'dog', text: 'The Artist shall walk Biscuit (the dog) on release day, for luck.', why: 'Odd, but harmless. Striking it hurts her feelings.' },
            { id: 'vinyl', trap: true, text: 'The Artist shall pay in advance for the pressing of 500 vinyl copies (£900).', why: 'An honest mistake from an old template. It would still have cost you £900.' },
            { id: 'exit', text: 'Either party may walk away after the first single with no hard feelings.' },
          ],
          done: (r) => {
            g.xp('schmooze', 8);
            s.ctx = { c: r };
            if (!r.signed) return 'priya_walk';
            if (r.wrong >= 2) return 'priya_hurt';
            g.flag('signed', 'indie'); g.add('cash', 400); g.add('cred', 5); g.add('soul', 4);
            if (r.missed.includes('vinyl')) g.later(2, 'ev_vinyl');
            const t = g.bestTrack(); g.flag('release_sampled', !!(t && t.sampled));
            release(s, g, g.best(), 'indie');
            goal(g, 'Your record is out. Build your name: you need Hype + Cred of 110 before the wider world calls.');
            return 'priya_signed';
          },
        }),
      },
      { t: '"Let me think about it."', go: 'map' },
    ],
  },
  priya_walk: { art: 'arch', who: 'priya', text: '"No worries. Honestly." She means it, which is disorientating. "If it\'s not right, it\'s not right. The kettle\'s always on."\n\nBiscuit watches you leave, betrayed.', choices: [{ t: 'Leave', go: 'map' }] },
  priya_hurt: { art: 'arch', who: 'priya', text: 'Priya looks at the crossings-out. Her face does something complicated.\n\n"You\'ve struck the bit where the rights come *back* to you. And... the dog walk."\n\nShe puts the pen down. "I think maybe you\'ve spent too long around the other lot. Have a think, and come back when you can tell a trap from a kindness."\n\n*(Strike only the traps. You can try again.)*', choices: [{ t: 'Oof', go: 'map' }] },
  priya_signed: { art: 'arch', who: 'priya', text: (s) => `You sign. Priya signs. Biscuit puts a paw on it, which is legally meaningless but feels binding.\n\nTwo weeks later five hundred records arrive at the arch in boxes. You and Priya sleeve them by hand, with tea. On release day you walk the dog round Peckham Rye as contractually obliged, and she wees on a Megalith billboard.\n\nIt does not chart. But a DJ in Glasgow plays it. Then one in Lisbon. Then a radio show you have actually heard of.\n\n*You are signed to an indie. You keep half, and your rights come back. Royalties now arrive every week.*`, choices: [{ t: 'A record. With your name on it.', go: 'home' }] },
  tinydog_signed: {
    art: 'arch', who: 'priya',
    text: (s) => (s.flags.signed === 'indie'
      ? '"There\'s our star! Sold another thirty this week. Biscuit\'s been insufferable about it." She hands you a tea without asking.'
      : s.flags.signed === 'major' ? '"Megalith, eh?" Priya smiles, a bit sadly. "No, good for you. Really. Just... read your statements. All of them. And if it goes wrong, the kettle\'s on."' : '"You put it out yourself? Brave. Proper brave. Respect."'),
    choices: (s, g) => [
      { t: '☕ Have the tea  (+10 energy, once a week)', if: () => s.flags.signed === 'indie', need: () => (thisWeek(s, 'priya_tea') ? 'One a week. The overdraft only stretches to one box of teabags.' : null), fx: () => { g.add('energy', 10); g.flag('priya_tea', s.week); }, go: 'tinydog_signed' },
      { t: 'Leave', go: 'map' },
    ],
  },

  // ---- Abbey Toad Studios --------------------------------------------
  ldn_toad: {
    art: 'toad',
    text: (s, g) => `Abbey Toad Studios. Everyone famous has recorded here, and there is a zebra crossing outside where tourists get run over recreating an album cover.\n\nThe house engineer is a man called Old Ron who has not been surprised by anything since 1974.\n\n"Sessions pay one-seventy if you can handle a desk. If you can't, don't touch it, it's worth more than you."${g.lvl('mixing') < 3 ? `\n\n*(Old Ron wants Mixing level 3. You are level ${g.lvl('mixing')}. Shifts at Soggy Bottom build it.)*` : ''}`,
    choices: (s, g) => [
      { t: '🎚️ Assist on a session  (2 time blocks, £170)', slots: 2, energy: 30, need: () => (g.lvl('mixing') < 3 ? 'Old Ron will not let you near the desk yet' : null), fx: () => { g.add('cash', 170); g.xp('mixing', 14); g.count('toad'); if (g.n('toad') <= 5) g.add('cred', 1); }, go: 'toad_session' },
      {
        t: '🎛️ Hire Studio 2 for the night and make something  (£120, +8 quality)', slots: 1, energy: 20, cash: 120,
        mini: () => beatMini(s, g, { genre: 'house', title: 'Studio 2, Abbey Toad', bonus: 8, lines: ['A room where four hundred hit records were made. No pressure.', 'House. Make it count.'], done: (r) => {
          g.xp('production', 14); const t = { name: 'Toad ' + (g.n('toad_tracks') + 1), genre: 'house', score: r.score, sampled: !!s.flags.use_sample };
          g.count('toad_tracks'); s.tracks.push(t); if (!g.has('usb')) g.give('usb'); s.ctx = { result: r, track: t, genre: 'house' }; return 'jam_result';
        } }),
      },
      { t: 'Leave', go: 'map' },
    ],
  },
  toad_session: {
    art: 'toad',
    text: (s, g) => g.pick([
      'You spend eleven hours recording a string quartet for a crisp advert. The cellist asks if you are "the tea". You say you are the assistant engineer. She asks for a tea.',
      'A famous rock band is in. They have been making this album for nine years. Today they record one tambourine hit. It takes all day. They are not happy with it.',
      'A pop star\'s "vocal session" turns out to be the pop star\'s assistant, on the phone, describing how the pop star would like it to sound. Old Ron tunes a vocal that does not yet exist.',
      'An indie band argue for six hours about whether the snare is "too honest". You learn that the correct answer to any question from a guitarist is "that was the one".',
    ]),
    choices: [{ t: 'One-seventy is one-seventy', go: 'ldn_toad' }],
  },

  // ---- Fabricate -----------------------------------------------------
  ldn_fabricate: {
    art: 'fabricate',
    text: (s) => (s.hype < 25 && !(s.flags.manager && !s.flags.brad_fired)
      ? `Fabricate. Three rooms, a bodysonic dancefloor and a queue of people who have been told they are not on the list.\n\nThe booker glances at her tablet. "Never heard of you. That's not an insult, it's a database result. Come back with a following or a manager."\n\n*(You need Hype 25+, or a manager. You have ${s.hype}.)*`
      : 'Fabricate. Three rooms, a bodysonic dancefloor and a sound system that can rearrange your organs.\n\nThe booker checks her tablet. "Room Three, midnight till two. **£180.** Don\'t play anything with a saxophone."'),
    choices: (s, g) => [
      {
        t: '🎧 Play Room Three  (night)', slots: 1, energy: 30,
        if: () => s.hype >= 25 || (s.flags.manager && !s.flags.brad_fired),
        need: () => (thisWeek(s, 'gig_week') ? 'You have already played this week' : null),
        mini: () => ({
          type: 'gig', venue: 'Fabricate, Room Three', rounds: 7, hard: 1, peak: 5, crowd0: 32, level: g.lvl('djing'), tracks: s.tracks,
          intro: 'Midnight. Two hundred people who paid £25 to get in and intend to get their money\'s worth. London crowds are harder to read. Watch closely.',
          done: (r) => {
            g.flag('gig_week', s.week); g.count('gigs'); g.count('fab_gigs'); g.xp('djing', 14 + Math.round(r.score / 10));
            g.add('cred', r.score >= 75 ? 3 : r.score >= 50 ? 1 : -1); g.add('hype', r.score >= 75 ? 6 : r.score >= 50 ? 3 : 0);
            s.ctx = { gig: r };
            if (g.n('fab_gigs') === 1) { g.later(2, 'ev_promoter'); s.ctx.pay = 0; } else s.ctx.pay = gigPay(s, g, r.score >= 40 ? 180 : 90);
            return 'fab_result';
          },
        }),
      },
      { t: 'Leave', go: 'map' },
    ],
  },
  fab_result: {
    art: 'fabricate',
    text: (s) => {
      const r = s.ctx.gig;
      const line = r.score >= 75 ? 'When the lights come up, strangers are hugging you. A girl with glitter on her face says you "changed her whole night" and then is sick in a bin, which in London is a five-star review.'
        : r.score >= 50 ? 'A solid set. Nobody will remember it, nobody will forget to mention you were on. In this city that is how careers are built: one unmemorable success at a time.'
        : 'It did not go well. At one point you could hear the bar staff talking. The booker writes something on her tablet. You suspect it is one word.';
      const pay = s.ctx.pay ? `You take home **£${s.ctx.pay}**${s.flags.mega_360 ? ' after Megalith\'s 30%' : ''}${s.flags.manager && !s.flags.brad_fired ? ' and Brad\'s cut' : ''}.` : '"We pay by bank transfer," says the booker. "Invoice us. It\'ll be with you Monday."\n\nShe does not say which Monday.';
      return `${line}\n\n**Crowd: ${r.score}/100**${r.wrecks ? `  ·  Trainwrecks: ${r.wrecks}` : ''}\n\n${pay}`;
    },
    choices: [{ t: 'Someone is shouting about an afterparty', go: 'afterparty' }, { t: 'Night bus home', go: 'home' }],
  },
  afterparty: {
    art: 'megaclub',
    text: 'The afterparty is in a flat in Dalston owned by someone called Milo whom nobody has met. There are forty people, one bathroom and a bowl of crisps that everyone is too cool to eat.\n\nA man is telling you he is "basically in A&R". A woman says she knows Lars van der Drop\'s *dog walker*. The contacts are real. So is the sunrise, in about three hours.',
    choices: (s, g) => [
      { t: 'One drink, three conversations, home by two', fx: () => { g.xp('schmooze', 8); g.add('cred', 1); g.add('energy', -8); }, go: 'home' },
      { t: 'Stay until the birds start', fx: () => { g.xp('schmooze', 16); g.add('hype', 4); g.add('cred', 2); g.add('soul', -3); g.flag('hungover'); g.add('energy', -25); }, go: 'afterparty_big' },
      { t: 'Eat the crisps and leave', fx: () => { g.add('soul', 2); g.add('energy', 5); }, go: 'home' },
    ],
  },
  afterparty_big: { art: 'megaclub', text: 'At 6am you are on a roof explaining sidechain compression to a man who turns out to be quite important. He puts your number in his phone under "SIDECHAIN GUY".\n\nAt 7am you are on a night bus that has become a day bus, holding one shoe.\n\nYou made real contacts. You will also feel like a damp sock for most of next week.\n\n*Hungover: you will recover much less energy this week.*', choices: [{ t: 'Worth it? Ask again on Thursday.', go: 'home' }] },

  // ---- delayed consequences ------------------------------------------
  ev_promoter: {
    art: 'laptop',
    text: 'It has been two Mondays. Fabricate have not paid your £180.\n\nYou have sent three invoices. You got one reply, from an address called accounts-noreply, which said: *"Hi hun, this is with finance x"*.',
    choices: (s, g) => [
      { t: 'Send a fourth, extremely polite invoice', fx: () => { s.ctx = { paid: g.chance(0.5) }; if (s.ctx.paid) gigPay(s, g, 90); }, go: 'ev_promoter_polite' },
      { t: 'Turn up at their office and be charming until paid  (Schmoozing 4)', need: () => (g.lvl('schmooze') < 4 ? 'Your schmoozing is not up to it' : null), fx: () => gigPay(s, g, 180), go: '@next' },
      { t: 'Post about it publicly', fx: () => { gigPay(s, g, 180); g.add('hype', 3); g.add('cred', -3); }, go: 'ev_promoter_public' },
      { t: 'Write it off', fx: () => g.add('soul', -1), go: '@next' },
    ],
  },
  ev_promoter_polite: { art: 'laptop', text: (s) => (s.ctx.paid ? 'Three weeks later, some money arrives. It is half. The reference says "FULL & FINAL x".\n\nYou decide half is a win. This is how they get you.' : 'Nothing arrives. Not money, not a reply, not even another "hi hun". You have been filed under "will give up eventually".'), choices: [{ t: 'Lesson learned', go: '@next' }] },
  ev_promoter_public: { art: 'laptop', text: 'You post: *"Lovely night at Fabricate. Would be lovelier if they paid me."*\n\nThe money arrives in nineteen minutes.\n\nSo do four messages from other promoters saying you seem "difficult". In this industry, "difficult" means "asked to be paid".', choices: [{ t: 'Difficult and solvent', go: '@next' }] },
  ev_vinyl: { art: 'arch', who: 'priya', enter: (s, g) => g.add('cash', -900), text: '"Oh no. Oh, *no*." Priya is holding an invoice from the pressing plant. "That vinyl clause. It\'s from the old template, I meant to take it out. The plant\'s billed you directly."\n\n"I\'m so sorry. I\'ll pay you back out of sales, I swear. It might take... a while."\n\n**£900.** She did tell you to read it properly.', choices: [{ t: 'Read. Every. Clause.', go: '@next' }] },
  ev_rebrand: {
    art: 'office', who: 'chad',
    enter: (s, g) => { s.ctx = { old: s.name }; s.name = 'YUNG ' + s.name.replace(/^dj\s+/i, '').toUpperCase() + 'Z'; g.add('soul', -10); g.add('hype', 8); },
    text: (s) => `An email from Megalith Brand Strategy, subject: **"Exciting news about who you are!"**\n\n*"Following consumer testing, '${s.ctx.old}' did not resonate with our key demographic (males 14-17 who like energy drinks). Effective immediately, you are **${s.name}**. New logo attached. It is on fire. Please also be 22."*\n\nYou check the contract. The vibe clause. There it is. They can do this.`,
    choices: [{ t: 'You have a new name. It is terrible.', go: '@next' }],
  },
  ev_statement: {
    art: 'laptop',
    enter: (s, g) => { g.flag('unrecouped'); g.add('soul', -4); },
    text: 'Your first royalty statement from Megalith arrives. It is eleven pages long. On the last page:\n\n**Balance owed to Label: £48,216.**\n\nYou read the itemised costs. *Marketing. Video (inc. horse). Executive wellbeing. Lunch. Lunch. Lunch. Helicopter (lunch).*\n\nYou have had a hit single. You owe forty-eight thousand pounds. Both of these are true.',
    choices: [{ t: 'The recoupable costs clause', go: '@next' }],
  },
  ev_lawsuit: {
    art: 'laptop',
    text: 'A letter arrives from a firm called **Grabbit & Runne LLP**.\n\n*"We act for the estate of the late Funky Clive Braithwaite, whose 1973 drum break appears, uncleared, in your recording. Our client did not get paid in 1973 and intends to get paid now."*\n\nKlaus did warn you. Somebody always owns the break.',
    choices: (s, g) => [
      { t: '🪪 Ring Karen', if: () => g.has('lawyer_card'), cash: 300, fx: () => g.flag('release_sampled', false), go: 'ev_lawsuit_karen' },
      { t: 'Pay them off  (£1,500)', fx: () => { g.add('cash', -1500); g.flag('release_sampled', false); }, go: '@next' },
      { t: 'Give them all the royalties from the record', fx: () => { g.flag('no_royalties'); g.add('soul', -2); }, go: '@next' },
    ],
  },
  ev_lawsuit_karen: { art: 'laptop', who: 'karen', text: '"Grabbit and Runne? I was at school with Runne. He cheated at conkers."\n\nTwo phone calls later: "Settled. Three hundred quid and a credit on the sleeve. Funky Clive\'s widow is delighted, she says it\'s the first cheque he\'s ever produced."\n\n"Next time, clear it *first*. I\'m sending you a spreadsheet."', choices: [{ t: 'Boring people save careers', go: '@next' }] },
  ev_world: {
    art: 'laptop', title: 'ACT 4: THE WORLD',
    enter: (s, g) => { g.flag('world'); s.act = 4; goal(g, 'Win two of three: Helga Hertz at Bergwerk (Berlin), a residency at Amnesiac (Ibiza), a session with KAYLA K (Los Angeles).'); },
    text: 'Your inbox, which normally contains Gigslave alerts and a newsletter about hi-hats, has three emails from people with *signatures*.\n\n**Berlin.** "Helga Hertz played your record at Bergwerk. She does not play records. She wants to know who you are. Come to the door. Wear black."\n\n**Ibiza.** "Señor Paco is auditioning residents for Amnesiac. He has heard your name. Bring your best."\n\n**Los Angeles.** "KAYLA K is looking for a new producer for her next era. Her people have seen your numbers. Fly out."\n\nThe Golden Kick Drum Awards take nominations from people who have done something worth noticing. **Pull off two of these three and you are in the room.**',
    choices: [{ t: 'Find your passport', go: '@next' }],
  },
};

export const act3Jobs = {
  single_major: {
    title: 'Your first single for Megalith', client: 'chad', genre: 'pop', pay: 0, weeks: 8, pass: 64, cred: 0,
    lines: ['Megalith wants Radio EDM. The Hit Formula is in your bag.', '"Make it sound like money. Other people\'s money, becoming ours."'],
    great: '"Now *that* is a product." Chad plays it to a room of people in gilets. They nod in unison, like a field of wheat. "Schedule it. Friday. Everywhere."',
    ok: '"It will do. It has a beginning, a whoop and an end. The algorithm asks for nothing more."',
    bad: '"No. I can hear *ideas* in it. Take them out. The Formula, dear thing. Follow the Formula."',
    fired: '"Three attempts. Three disappointments." Chad sighs. "We shall have one of our in-house people finish it and put your name on it. You will be billed for his time."',
    after: 'single_done',
  },
};

export function laptopExtras3(s, g) {
  return [
    { t: '📤 Self-release your best track', if: () => s.act >= 3 && !s.flags.signed && !s.flags.released && g.best() >= 65, go: 'self_release' },
  ];
}

export const act3Extra = {
  self_release: {
    art: 'laptop',
    text: (s, g) => `No label. No advance. No Chad. Just you, a distributor that takes 9%, and an upload button.\n\nYou would keep everything and owe nobody. You would also be doing the marketing, the artwork, the press and the crying yourself.\n\nYour best track is *"${g.bestTrack().name}"* (${g.best()}/100).`,
    choices: (s, g) => [
      { t: 'Upload it. Own it.', fx: () => { g.flag('signed', 'self'); const t = g.bestTrack(); g.flag('release_sampled', !!t.sampled); release(s, g, t.score, 'self'); g.flag('goal', 'Your record is out. Build your name: you need Hype + Cred of 110 before the wider world calls.'); }, go: 'self_release_done' },
      { t: 'Not yet', go: 'laptop' },
    ],
  },
  self_release_done: { art: 'laptop', text: 'You design the cover yourself in a free app. You write a press release and send it to two hundred blogs. Four reply. One is a scam.\n\nBut it is out. It is yours, completely, down to the last decimal of a penny. Nobody can rename you, recoup you or own you in space.\n\n*You have released a record independently. Royalties now arrive every week. They are small. They are yours.*', choices: [{ t: 'Refresh the stats page', go: 'laptop' }] },
};

// The world notices once the record is out and enough people know your name.
addWeekHook((s, g) => {
  if (s.flags.released && !s.flags.world && !s.flags.world_sent && s.hype + s.cred >= WORLD_AT) { g.flag('world_sent'); g.enqueue('ev_world'); }
});

// Weekly royalties for people who still own their record.
addWeekHook((s, g) => {
  if (!s.flags.released || s.flags.no_royalties) return;
  if (s.flags.signed === 'indie') g.add('cash', Math.round(s.hype * 1.2));
  if (s.flags.signed === 'self') g.add('cash', Math.round(s.hype * 1.8));
});
