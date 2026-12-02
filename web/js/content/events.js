// Things that happen to you between weeks. `weeklyEvents` are drawn at random
// (each at most once); the `ev_*` scenes below them are delayed consequences
// scheduled with g.later(). Every event ends with go: '@next'.

import { takeJob } from './core.js';

const next = (t, fx) => ({ t, fx, go: '@next' });

export const weeklyEvents = [
  { scene: 'wk_henderson', if: (s, g) => s.city === 'drizzleton' && !g.has('headphones') && s.tracks.length > 0 },
  { scene: 'wk_overheat', if: (s, g) => !g.has('cooler') && s.week >= 3 },
  { scene: 'wk_hdd', if: (s, g) => !g.has('backup') && s.tracks.length >= 3 && s.week >= 6 },
  { scene: 'wk_plays', if: (s) => s.tracks.length > 0 && s.hype < 20 },
  { scene: 'wk_royalty', if: (s) => s.tracks.length > 1 },
  { scene: 'wk_dad', if: (s) => s.city === 'drizzleton' && s.week >= 2 && !s.doneJobs.includes('wedding_dad') },
  { scene: 'wk_gas', if: (s) => s.cash >= 220 && s.week >= 4 },
  { scene: 'wk_bpm', if: (s) => s.tracks.length > 0 },
  { scene: 'wk_hihat', if: (s) => s.tracks.length > 0 },
  { scene: 'wk_noodles', if: (s) => s.cash < 30 && s.week >= 3 },
  { scene: 'wk_reference', if: (s) => s.tracks.length > 0 },
  { scene: 'wk_insta', if: (s) => s.week >= 2 },
  { scene: 'wk_tax', if: (s) => s.act >= 3 && s.cash >= 200 },
  { scene: 'wk_mc', if: (s) => s.flags.mc_done },
  { scene: 'wk_drizzle', if: (s, g) => g.has('drizzlecoin') },
  { scene: 'wk_midi', if: (s, g) => g.has('midi') },
  { scene: 'wk_fan', if: (s) => s.hype >= 25 },
  { scene: 'wk_ldn_flatmate', if: (s) => s.flags.moved_london },
];

export const eventScenes = {
  wk_henderson: {
    art: 'bedroom', who: 'henderson',
    text: 'A knock at the front door. It is Mrs Henderson from next door, in a dressing gown, holding a spirit level.\n\n"I put this on my mantelpiece," she says. "The bubble *moves*. In time. I have counted. It is one hundred and twenty-four bubbles a minute."\n\n"The officer I rang asked if you were torturing small animals with a synthesiser."',
    choices: (s, g) => [
      next('Apologise for a very long time  (-10 energy)', () => g.add('energy', -10)),
      { t: 'Bring her a Battenberg and a peace treaty  (£6)', cash: 6, fx: () => { g.flag('henderson_friend'); g.add('soul', 3); }, go: 'wk_henderson2' },
      next('"It\'s called ART, Mrs Henderson."', () => { g.add('soul', 1); g.add('cred', -1); }),
    ],
  },
  wk_henderson2: { art: 'bedroom', who: 'henderson', text: 'She eyes the Battenberg. She eyes you.\n\n"...My Gerald liked a bit of jazz." She takes the cake. "Not before nine. Not after ten. And that thumpy one you did on Tuesday. I didn\'t *mind* that one."\n\nYou have made a fan. She is eighty-one and she will be your harshest critic.', choices: [next('A truce')] },

  wk_overheat: {
    art: 'laptop',
    enter: (s, g) => g.add('energy', -15),
    text: 'Your laptop is now hot enough to fry an egg. The fan is louder than your kick drum. Halfway through an export it gives a small sigh and the screen goes black.\n\nYou spend the night re-rendering with the laptop balanced on a bag of frozen peas. The four-minute track takes three hours and sounds like it was recorded underwater.\n\n*A cooling pad would stop this happening. Cash Regrettors has one.*',
    choices: [next('Eat the peas')],
  },
  wk_hdd: {
    art: 'laptop',
    enter: (s, g) => { const t = g.bestTrack(); s.ctx = { lost: t ? t.name : '' }; if (t) s.tracks.splice(s.tracks.indexOf(t), 1); },
    text: (s) => `Click. Click. Click.\n\nThat is not a hi-hat. That is your hard drive.\n\nWhen the laptop finally restarts, the folder marked FINAL_final_USE_THIS is empty. Your best track, *"${s.ctx.lost}"*, is gone. Your last backup is from six months ago, when it was only a kick drum.\n\n*A backup drive would have saved it. Cash Regrettors has one.*`,
    choices: [next('Scream into a pillow')],
  },
  wk_plays: {
    art: 'laptop',
    enter: (s, g) => g.add('hype', 1),
    text: 'Your new track has **15 plays**!\n\nYou investigate. Twelve are your family. Two are bots called "xX_promo_Xx". One is a man in Finland who clicked by accident and left a comment that just says "no".\n\nYou screenshot it anyway.',
    choices: [next('Fifteen is a number')],
  },
  wk_royalty: {
    art: 'laptop',
    enter: (s, g) => g.add('cash', 1),
    text: 'An email from your distributor! *"Your royalty statement is ready."*\n\nYou open it with shaking hands.\n\n10,412 streams. Payment: **£0.67**.\n\nYou could make more money finding coins in a sofa. You check the sofa. You find 20p and a guitar pick. The sofa is outperforming streaming.',
    choices: [next('Round it up to a pound, emotionally')],
  },
  wk_dad: {
    art: 'kitchen', who: 'jean',
    enter: (s, g) => takeJob(s, g, 'wedding_dad'),
    text: 'Your dad has told the whole family you are "basically Calvin Harris".\n\nAuntie Jean is in the kitchen. She has brought a lemon drizzle, which means she wants something.\n\n"It\'s Chantelle\'s wedding in a fortnight and the DJ\'s been arrested. We need the first dance, but *disco*, so people actually get up. Ninety pounds. I\'ve already told everyone you\'re doing it."\n\n*New commission: you were not asked.*',
    choices: [next('Eat the lemon drizzle. You have been bought.')],
  },
  wk_gas: {
    art: 'laptop',
    text: 'It is 2am. You are on a website called SynthLust. In your basket is a second-hand modular synthesiser for **£200**.\n\nYou do not need it. You do not know how it works. It has forty knobs and makes one noise. You have watched a nine-minute video of a man in a shed making that noise, and you have never wanted anything more.\n\nThe rent is due soon.',
    choices: (s, g) => [
      { t: 'BUY IT  (£200)', cash: 200, fx: () => { g.give('modular'); g.add('soul', 2); }, go: 'wk_gas2' },
      next('Close the tab. Be an adult.', () => g.add('energy', -5)),
    ],
  },
  wk_gas2: { art: 'bedroom', text: 'It arrives in a box full of someone else\'s cat hair. You plug it in. You turn a knob.\n\n*BWAAAOOOMMM.*\n\nIt is the best noise you have ever heard. It is the only noise it makes. You make it for five hours.\n\nYour landlord does not accept sick basslines as payment. But you are, undeniably, happier.', choices: [next('BWAAAOOOMMM')] },
  wk_bpm: {
    art: 'laptop',
    text: 'A stranger called **kickdrum_dave_1987** has commented on your track:\n\n*"127 BPM?? this isnt real house music. real house is 126. educate yourself."*\n\nSeventeen people have liked it. You have typed and deleted four replies. It is midnight.',
    choices: (s, g) => [
      next('Write a nine-paragraph reply with sources  (-15 energy, +3 hype)', () => { g.add('energy', -15); g.add('hype', 3); }),
      next('Log off. Touch grass.', () => g.add('soul', 2)),
      next('Reply "ok dave"', () => { g.add('hype', 1); g.add('cred', 1); }),
    ],
  },
  wk_hihat: {
    art: 'bedroom',
    enter: (s) => { s.slots = Math.max(1, s.slots - 1); },
    text: 'You sit down to "quickly fix the hi-hat".\n\nSix hours later you have nudged it left. Then right. Then left. You have tried eleven different hi-hats. You have, at one point, wept.\n\nIt now sounds exactly like it did this morning. But you are *convinced* it is better.\n\n*You have lost a block of time this week.*',
    choices: [next('It IS better, though')],
  },
  wk_noodles: {
    art: 'kitchen', who: 'sarah',
    enter: (s, g) => g.add('energy', 10),
    text: 'You have eaten instant noodles for nine days. You have started ranking the flavour sachets. Chicken is "the good times".\n\nA knock. It is Sarah, with a carrier bag.\n\n"Klaus said you came in looking like a Victorian ghost. This is a lasagne. It is not a loan. Everyone gets *one* lasagne."',
    choices: [next('Accept the lasagne with dignity')],
  },
  wk_reference: {
    art: 'laptop',
    text: 'You make the mistake of playing your track straight after a proper record. A professional one. By a famous person with a studio and a team and a compressor that costs more than your street.\n\nYours sounds like it is coming from inside a wheelie bin.',
    choices: (s, g) => [
      next('Lie on the floor and question everything  (-10 energy)', () => g.add('energy', -10)),
      next('Work out exactly WHY theirs is better  (+production)', () => { g.xp('production', 12); g.add('energy', -5); }),
    ],
  },
  wk_insta: {
    art: 'bedroom',
    enter: (s, g) => { g.add('hype', 2); s.slots = Math.max(1, s.slots - 1); },
    text: 'You spend four hours making an Instagram story about your "studio setup". You move the lamp nine times. You borrow a plant.\n\nIt gets 31 views and a fire emoji from an account selling teeth whitening.\n\nMinutes of music made: zero.\n\n*You have lost a block of time this week.*',
    choices: [next('The plant looked good, though')],
  },
  wk_tax: {
    art: 'laptop', who: (s, g) => (g.has('lawyer_card') ? 'karen' : null),
    enter: (s, g) => { if (!g.has('lawyer_card')) g.add('cash', -150); },
    text: (s, g) => (g.has('lawyer_card')
      ? 'A brown envelope. The worst kind of envelope.\n\nYou ring the number on Karen\'s card. She sighs for eleven seconds.\n\n"Send me a photo of it. And your receipts. No, *all* of them. Yes, the kebab."\n\nAn hour later: "Sorted. You were owed £12, actually. Don\'t spend it."'
      : 'A brown envelope. The worst kind of envelope.\n\nIt turns out that when people pay you for music, a department of the government would like to hear about it. You did not tell them. They found out anyway. They always do.\n\n**Fine: £150.**\n\n*Someone boring would have caught this.*'),
    choices: [next('File it under "adulthood"')],
  },
  wk_mc: {
    art: 'laptop', who: 'mc',
    enter: (s, g) => g.add('hype', 6),
    text: 'MC Exposure\'s track is out. To your amazement he *did* shout your name in the first bar. He pronounced it wrong, but he shouted it.\n\nThe video is him rapping in a car wash. It has forty thousand views. A meaningful number of them are real.\n\n"TOLD you, bro," says the voice note. "Exposure. It\'s a currency."',
    choices: [next('It turns out it was, slightly')],
  },
  wk_drizzle: {
    art: 'laptop', who: 'tarquin',
    text: 'A message from Tarquin, in capitals:\n\n*"DRZL IS UP 4,000%. YOUR BAG IS WORTH £3,100. I TOLD YOU. WE ARE ALL GOING TO MAKE IT."*\n\nYou check. He is right. On the screen, your 40,000 DrizzleCoin are worth more than everything you own.\n\nYou look for the Sell button. There is a Sell button. It is a picture of a Sell button.',
    choices: [next('Diamond hands, apparently')],
  },
  wk_midi: {
    art: 'bedroom',
    text: 'Your MIDI keyboard has achieved sentience and is playing free jazz.\n\nYou are not touching it. It is sending notes on its own: random, furious, occasionally beautiful. Your house track now sounds like a piano falling down an escalator.\n\nYou unplug it. It plays two more notes out of spite.',
    choices: (s, g) => [
      next('Record it. Call it "experimental".', () => { g.add('cred', 1); g.add('soul', 1); }),
      next('Turn it off and on again', () => g.add('energy', -5)),
    ],
  },
  wk_fan: {
    art: 'laptop',
    enter: (s, g) => { g.add('soul', 3); g.add('energy', 10); },
    text: 'A message from a stranger:\n\n*"hi. sorry this is weird. i had a really bad year and i listened to your track on the bus every day and it helped. thats all. thanks for making it."*\n\nYou read it four times. Then you sit there for a bit.\n\nAh. So *that* is what this is for.',
    choices: [next('Screenshot it. Keep it forever.')],
  },
  wk_ldn_flatmate: {
    art: 'flat',
    text: 'A note has been slid under your door by your flatmate, a management consultant called Hugo whom you have never actually seen:\n\n*"If I hear that same four-bar loop one more time I am going to put your computer in the canal. Regards, Hugo."*\n\nIt is laminated.',
    choices: (s, g) => [
      next('Switch to headphones for a week', () => g.add('energy', -5)),
      next('Slide back a note reading "it\'s an eight-bar loop, actually"', () => g.add('soul', 2)),
    ],
  },

  // ---- delayed consequences ------------------------------------------
  ev_streams: {
    art: 'laptop',
    enter: (s, g) => {
      const caught = g.n('fake') >= 2 || g.chance(0.4);
      s.ctx = { caught };
      if (caught) { g.count('scandal'); g.add('hype', -18); g.add('cred', -10); }
    },
    text: (s, g) => (s.ctx.caught
      ? `A blog called *Fader Abuse* has published a piece titled **"The Bot Farms Propping Up Your Favourite Unknown Producers"**. There is a chart. You are on the chart. You are, in fact, the example.\n\n*"...10,000 plays from a single warehouse, each lasting exactly 31 seconds..."*\n\nYour real fans feel stupid. The industry people who were starting to notice you have stopped.\n\n**That is a scandal.** ${g.n('scandal') >= 2 ? '' : 'One more and your name is poison.'}`
      : 'You hold your breath for a month. Nobody notices the 10,000 plays from a warehouse.\n\nYou got away with it. This time. The number sits on your profile, shiny and hollow, and every time you look at it you feel slightly like a fraud, on account of being one.'),
    choices: [next('Hm.')],
  },
  ev_ego_hit: {
    art: 'kebab', who: 'ego',
    enter: (s, g) => g.add('soul', -4),
    text: 'You are in Abra-Kebab-Ra at 1am when a song comes on the radio. You know it. You know every note, because you made every note.\n\n*"...and that\'s the massive new one from Leeds\' own DJ Ego-Maniac, who told us he wrote it alone in a cabin in Norway..."*\n\nThe man behind the counter is nodding along. "Tune, this," he says. "Proper talent, that lad."',
    choices: (s, g) => [
      next('"I made that." (Nobody believes you.)', () => g.add('cred', -2)),
      { t: 'Ring Ego and renegotiate, firmly  (Schmoozing 3)', need: () => (g.lvl('schmooze') < 3 ? 'Your schmoozing is not up to it' : null), fx: () => { g.add('cash', 200); g.add('soul', -2); }, go: '@next' },
      next('Say nothing. Eat your kebab. Remember this feeling.', () => g.add('soul', 3)),
    ],
  },
  ev_brad_skim: {
    art: 'laptop', who: 'brad',
    enter: (s, g) => { const lost = Math.round(s.cash * 0.3); g.add('cash', -lost); g.add('soul', -3); s.ctx = { lost }; },
    text: (s) => `Your bank app sends a notification: *"You've been busy!"*\n\nYou have not been busy. **£${s.ctx.lost}** has left your account for something called "JETSKI DEPOSIT (BRAND)".\n\nBrad answers on the ninth ring. There is splashing.\n\n"It's a *content* jet ski. It's for *your* brand. Read the contract, mate. Well. Don't. But it's in there."`,
    choices: (s, g) => [
      { t: 'Fire him  (30 days\' notice)', if: () => !s.flags.brad_term, fx: () => { g.flag('brad_fired'); g.flag('manager', false); g.add('soul', 4); }, go: 'ev_brad_fired' },
      { t: 'Cancel the contract... by fax  (£40 at the library)', if: () => s.flags.brad_term, cash: 40, fx: () => { g.flag('brad_fired'); g.flag('manager', false); g.add('soul', 4); }, go: 'ev_brad_fax' },
      { t: 'Keep him. He does open doors.', fx: () => g.later(5, 'ev_brad_skim'), go: '@next' },
    ],
  },
  ev_brad_fired: { art: 'laptop', who: 'brad', text: '"You\'re *firing* The Algorithm? You can\'t fire an algorithm. You can only... stop being recommended."\n\nA pause. A splash.\n\n"Can I keep the jet ski?"', choices: [next('Hang up')] },
  ev_brad_fax: { art: 'library', text: 'The contract says cancellation must be by fax. The only fax machine in Drizzleton is in the library, behind the large-print westerns.\n\nThe librarian watches you feed in the page with something like awe. "Nobody\'s used that since the millennium," she whispers. "We thought it was a radiator."\n\nIt screams like a dial-up ghost. Somewhere, in an office Brad has never visited, a page slides out.\n\nYou are free.', choices: [next('Never sign anything again')] },
  ev_pratt: {
    art: 'laptop', who: 'pratt',
    enter: (s, g) => { g.count('scandal'); g.add('cred', -8); g.add('hype', 4); },
    text: (s, g) => `Councillor Pratt's campaign video has gone viral, in the way a chemical spill goes viral.\n\nIt features him dancing outside the youth centre he closed, to your music, pointing at the camera. The end card reads: **MUSIC BY ${s.name.toUpperCase()}**.\n\nThe quote-tweets are not kind. Someone has made a remix. It is better than your version.\n\n**That is a scandal.** ${g.n('scandal') >= 2 ? '' : 'One more and your name is poison.'}`,
    choices: [next('The £320 is long gone, too')],
  },
};
