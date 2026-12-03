// Shared data and the scenes every act uses: home, map, laptop, jobs, rent.

import { jobs } from './commissions.js';

const every = (n, from = 0) => Array.from({ length: Math.ceil((16 - from) / n) }, (_, i) => from + i * n);
const FOUR = [0, 4, 8, 12];
const BACKBEAT = [4, 12];
const OFFBEAT = [2, 6, 10, 14];

// Step numbers in `sheet` text are 1-16, as printed above the grid.
export const genres = {
  house: {
    name: 'House', bpm: 124, energy: 3,
    rules: { kick: { req: FOUR }, snare: { req: BACKBEAT }, hat: { req: OFFBEAT }, bass: { req: OFFBEAT, ok: [3, 7, 11, 15] } },
    vague: 'Four to the floor. The hats go where the kick is not. You know this one. Probably.',
    sheet: ['Kick on 1, 5, 9, 13.', 'Clap on 5 and 13.', 'Hats on the offbeats: 3, 7, 11, 15.', 'Bass on the offbeats too, dodging the kick.'],
  },
  techno: {
    name: 'Techno', bpm: 132, energy: 4,
    rules: { kick: { req: FOUR }, snare: { none: true }, hat: { req: OFFBEAT, ok: 'any' }, bass: { req: [3, 7, 11, 15] }, stab: { none: true } },
    vague: 'Relentless. Joyless. Nothing that could be mistaken for a tune.',
    sheet: ['Kick on 1, 5, 9, 13. Always.', 'NO clap. Claps are for the happy.', 'Hats on 3, 7, 11, 15. More hats are tolerated.', 'Bass rumbles on the step before each kick: 4, 8, 12, 16.', 'NO synth. Melody is a bourgeois construct.'],
  },
  dnb: {
    name: 'Drum & Bass', bpm: 172, energy: 5,
    rules: { kick: { req: [0, 10] }, snare: { req: BACKBEAT }, hat: { req: every(2), ok: 'any' }, bass: { req: [0, 10], ok: [3, 6, 13] } },
    vague: 'Fast. The kick does a little skip. The snare does not negotiate.',
    sheet: ['Kick on 1 and 11.', 'Snare on 5 and 13.', 'Hats on every odd step: 1, 3, 5 ... 15.', 'Bass lands with the kick: 1 and 11.'],
  },
  garage: {
    name: 'UK Garage', bpm: 132, energy: 3,
    rules: { kick: { req: [0, 10] }, snare: { req: BACKBEAT }, hat: { req: OFFBEAT }, bass: { req: [3, 6, 11] } },
    vague: 'Two-step. It should feel like the beat tripped on a kerb and styled it out.',
    sheet: ['Kick on 1 and 11.', 'Snare on 5 and 13.', 'Hats on 3, 7, 11, 15.', 'Bass on 4, 7 and 12. Cheeky.'],
  },
  hiphop: {
    name: 'Trap', bpm: 140, energy: 2,
    rules: { kick: { req: [0, 7, 10] }, snare: { req: [8] }, hat: { req: every(2), ok: 'any' }, bass: { req: [0, 7, 10] } },
    vague: 'Half-time. One big snare. An unreasonable number of hi-hats.',
    sheet: ['Kick on 1, 8 and 11.', 'One snare, on 9.', 'Hats on every odd step at least. Extra hats welcome.', 'The 808 copies the kick: 1, 8, 11.'],
  },
  disco: {
    name: 'Wedding Disco', bpm: 118, energy: 2,
    rules: { kick: { req: FOUR }, snare: { req: BACKBEAT }, hat: { req: every(2) }, bass: { req: every(2) } },
    vague: 'It is 1977 and everyone has had four proseccos.',
    sheet: ['Kick on 1, 5, 9, 13.', 'Clap on 5 and 13.', 'Hats on every odd step: 1, 3, 5 ... 15.', 'Bass on every odd step too. It never stops. Neither will Auntie Jean.'],
  },
  dubstep: {
    name: 'Dubstep', bpm: 140, energy: 4,
    rules: { kick: { req: [0], ok: [6, 10] }, snare: { req: [8] }, hat: { req: FOUR }, bass: { req: [0, 3, 6, 8, 11] } },
    vague: 'Half-time and heavy. The bass should sound like a fridge falling down the stairs.',
    sheet: ['One kick, on 1.', 'One snare, on 9.', 'Hats on 1, 5, 9, 13.', 'Bass wobbles on 1, 4, 7, 9, 12.'],
  },
  pop: {
    name: 'Radio EDM', bpm: 128, energy: 3,
    rules: { kick: { req: FOUR }, snare: { req: BACKBEAT }, hat: { req: OFFBEAT }, bass: { req: FOUR }, stab: { req: [0, 3, 6, 8, 11, 14] } },
    vague: 'Whatever was number one eighteen months ago, but slightly worse.',
    sheet: ['Kick on 1, 5, 9, 13.', 'Clap on 5 and 13.', 'Hats on 3, 7, 11, 15.', 'Bass right on the kick.', 'Synth plays The Whoop: 1, 4, 7, 9, 12, 15.'],
  },
};

export const items = {
  usb: { name: 'Demo USB', icon: '💾', desc: 'Your best beat, on a stick shaped like a tiny guitar. It was the only one left.' },
  headphones: { name: 'Proper headphones', icon: '🎧', desc: 'You can finally hear the mistakes. +3 to every beat. Also: silence, for Mrs Henderson.', price: 60, gear: 3 },
  midi: { name: 'MIDI keyboard', icon: '🎹', desc: 'Two octaves, one of which works. +3 to every beat.', price: 90, gear: 3 },
  monitors: { name: 'Studio monitors', icon: '🔊', desc: 'Speakers that tell the truth. Unpleasant, but useful. +5 to every beat.', price: 180, gear: 5 },
  cooler: { name: 'Laptop cooling pad', icon: '🧊', desc: 'Stops the laptop reaching the temperature of the sun during export.', price: 25 },
  backup: { name: 'Backup drive', icon: '🗄️', desc: 'Boring. Vital. Nobody thanks you for owning one until the day.', price: 40 },
  sheet_house: { name: 'House cheat sheet', icon: '📄', desc: 'How house music works, in Sarah\'s handwriting.' },
  sheet_techno: { name: 'The Techno Commandments', icon: '📜', desc: 'Klaus wrote these on the back of a flyer. He did not smile once.', price: 30 },
  sheet_dnb: { name: 'DnB cheat sheet', icon: '📄', desc: 'A diagram of a breakbeat with "FASTER" written across it.', price: 25 },
  sheet_garage: { name: 'Garage cheat sheet', icon: '📄', desc: 'Two-step explained. Smells faintly of Lynx Africa.', price: 25 },
  sheet_hiphop: { name: 'Trap cheat sheet', icon: '📄', desc: 'Mostly the word "hats" underlined.', price: 25 },
  sheet_disco: { name: 'Disco cheat sheet', icon: '📄', desc: 'From a magazine called Mobile DJ Monthly, 1994.', price: 20 },
  sheet_dubstep: { name: 'Dubstep cheat sheet', icon: '📄', desc: 'It just says WUB, then some numbers.', price: 25 },
  sheet_pop: { name: 'The Hit Formula', icon: '📈', desc: 'A laminated flowchart from Megalith Records. Every arrow leads to The Whoop.' },
  sample_vinyl: { name: 'Mystery Break 7-inch', icon: '💿', desc: 'An unlabelled record with one perfect drum break on it. Whose? Nobody knows. That is the problem.', price: 45 },
  hivis: { name: 'Hi-vis vest', icon: '🦺', desc: 'The cloak of invisibility. Nobody questions a person in hi-vis.', price: 8 },
  flat_white: { name: 'Oat flat white', icon: '☕', desc: 'Extra hot. £4.80. In London this counts as a bribe.' },
  black_tee: { name: 'Plain black T-shirt', icon: '👕', desc: 'No logo. No joy. Perfect.', price: 15 },
  lawyer_card: { name: "Karen's business card", icon: '🪪', desc: '"Karen Dobbs, Accounts. I read the small print so you don\'t cry later."' },
  drizzlecoin: { name: 'DrizzleCoin wallet', icon: '🪙', desc: '40,000 DrizzleCoin. Current value: unclear. Vibes: immaculate.' },
  earplugs: { name: 'Earplugs', icon: '👂', desc: 'Moulded. Expensive. The only thing here that will still work when you are fifty.', price: 20 },
  lanyard: { name: 'AAA lanyard', icon: '🎫', desc: 'Access All Areas. You have never felt so powerful.' },
  modular: { name: 'Modular synth', icon: '🎛️', desc: 'Forty knobs. One noise. BWAAAOOOMMM. +2 to every beat, somehow.', gear: 2 },
  golden_kick: { name: 'Golden Kick Drum', icon: '🏆', desc: 'It is heavier than it looks and has no practical use. You love it.' },
};

// Portrait parameters are read by art.js.
export const chars = {
  mum: { name: 'Mum', skin: '#e8b796', hair: '#8a5a3c', style: 'bob', top: '#c96f8e' },
  darren: { name: 'Darren', role: 'Drizzleton Vape Planet', skin: '#f0c8a8', hair: '#3a3a3a', style: 'cap', top: '#39c06e', acc: 'vape' },
  kev: { name: 'Big Kev', role: 'Landlord, The King\'s Arms', skin: '#e3a98a', hair: '#777', style: 'bald', top: '#444', acc: 'beard' },
  ego: { name: 'DJ Ego-Maniac', role: 'Resident DJ', skin: '#f2cdb0', hair: '#f5e642', style: 'spike', top: '#e23b6d', acc: 'shades' },
  klaus: { name: 'Klaus the Purist', role: 'Wax Lyrical Records', skin: '#eed3bf', hair: '#111', style: 'flat', top: '#111', acc: 'glasses' },
  sarah: { name: "Sarah 'Vinyl' Chen", role: 'Producer', skin: '#edc9a2', hair: '#1c1c2e', style: 'long', top: '#3d7fd9' },
  mike: { name: 'Mike', role: 'Drizzleton Studios, The Wire Room', skin: '#7a4a2e', hair: '#c9a24a', style: 'cap', top: '#2a2a32', acc: 'beard' },
  dean: { name: 'Cousin Dean', role: 'Team Leader, Phone Shack', skin: '#e9bfa0', hair: '#3a2a1a', style: 'cap', top: '#2a4f9a', acc: 'beard' },
  brad: { name: "Brad 'The Algorithm'", role: 'Manager (self-described)', skin: '#f3cfb5', hair: '#c9a36a', style: 'slick', top: '#2b2b40', acc: 'headset' },
  karen: { name: 'Karen from Accounts', role: 'Accountant', skin: '#e9bfa0', hair: '#a8492f', style: 'bob', top: '#5a6b7d', acc: 'glasses' },
  chad: { name: 'Chad Wellington-Smythe', role: 'A&R, Megalith Records', skin: '#f5d6c0', hair: '#d9b56c', style: 'slick', top: '#1d2f55', acc: 'cravat' },
  priya: { name: 'Priya', role: 'Tiny Dog Recordings', skin: '#b98056', hair: '#1a1a1a', style: 'long', top: '#e89a2d' },
  mc: { name: 'MC Exposure', role: 'Rapper', skin: '#8d5a3b', hair: '#111', style: 'cap', top: '#b03030', acc: 'chain' },
  henderson: { name: 'Mrs Henderson', role: 'Next door', skin: '#ecc7b0', hair: '#d8d8d8', style: 'perm', top: '#7b5ea7', acc: 'glasses' },
  tabitha: { name: 'Tabitha', role: 'Reception, Megalith Records', skin: '#f1cdb4', hair: '#b5462f', style: 'long', top: '#f0f0f0', acc: 'headset' },
  sven: { name: 'Sven', role: 'Door, Bergwerk', skin: '#e4bfa3', hair: '#222', style: 'bald', top: '#0c0c0c', acc: 'beard' },
  helga: { name: 'Helga Hertz', role: 'Techno legend', skin: '#f0d8c8', hair: '#e8e8e8', style: 'flat', top: '#0c0c0c', acc: 'shades' },
  crystal: { name: 'Crystal Moonbeam', role: 'Sound healer', skin: '#f4d2bc', hair: '#c7a2e8', style: 'long', top: '#7fd6c2' },
  paco: { name: 'Señor Paco', role: 'Owner, Amnesiac', skin: '#c98f66', hair: '#eee', style: 'slick', top: '#f5f5f5', acc: 'shades' },
  kayleigh: { name: 'KAYLA K', role: 'Pop star', skin: '#f0c9ae', hair: '#ff6fb5', style: 'long', top: '#ffe14d', acc: 'shades' },
  lars: { name: 'Lars van der Drop', role: 'Superstar DJ', skin: '#f3d3bc', hair: '#e9d27a', style: 'spike', top: '#ffffff', acc: 'headset' },
  jean: { name: 'Auntie Jean', skin: '#ecc3a8', hair: '#c9772f', style: 'perm', top: '#3fa7a0' },
  dale: { name: 'Dale', role: "Dale's Iron Temple", skin: '#d99a76', hair: '#222', style: 'bald', top: '#e03a2f' },
  podcaster: { name: 'Two Blokes, One Shed', role: 'Podcast', skin: '#f0cdb3', hair: '#7a5a3a', style: 'flat', top: '#6d8f4e', acc: 'headset' },
  dadclient: { name: "Jaxon's dad", skin: '#e6bb9c', hair: '#4a3a2a', style: 'flat', top: '#8aa0b8', acc: 'glasses' },
  estate: { name: 'Tamsin', role: 'Fox & Gable Estates', skin: '#f3d0b8', hair: '#e6c36a', style: 'bob', top: '#b5243c' },
  tarquin: { name: 'Tarquin', role: 'Founder, DrizzleCoin', skin: '#f4d3bd', hair: '#b9814a', style: 'slick', top: '#141414', acc: 'chain' },
  pratt: { name: 'Cllr. Nigel Pratt', role: 'Drizzleton Council', skin: '#f0b9a0', hair: '#999', style: 'bald', top: '#2a3f6e', acc: 'cravat' },
  adexec: { name: 'Jonty', role: 'Glue Factory', skin: '#f2cfb6', hair: '#3a2a1a', style: 'spike', top: '#ff7a59', acc: 'glasses' },
  designer: { name: 'Ø', role: 'HAUS OF NOTHING', skin: '#eeddd0', hair: '#0a0a0a', style: 'flat', top: '#0a0a0a', acc: 'shades' },
  gamedev: { name: 'Product Manager', role: 'Dopamine Ltd', skin: '#d9a57f', hair: '#2a2a2a', style: 'flat', top: '#5b6ee1', acc: 'headset' },
  host: { name: 'The Host', role: 'Golden Kick Drum Awards', skin: '#e9c3a6', hair: '#333', style: 'slick', top: '#7a1f2b', acc: 'cravat' },
};

export const cities = {
  drizzleton: { name: 'Drizzleton', fare: 30 },
  london: { name: 'London', fare: 60, if: (s) => s.flags.london },
  berlin: { name: 'Berlin', fare: 140, if: (s) => s.flags.world },
  ibiza: { name: 'Ibiza', fare: 180, if: (s) => s.flags.world },
  la: { name: 'Los Angeles', fare: 420, if: (s) => s.flags.world },
};

// Places on the map. `id` is the scene you arrive at.
export const locations = [];
export const addLocations = (...l) => locations.push(...l);

// ---- helpers ---------------------------------------------------------
export const gearBonus = (s) => s.inv.reduce((t, i) => t + ((items[i] && items[i].gear) || 0), 0);

const NAME_A = ['Moist', 'Sad', 'Legally Distinct', 'Damp', 'Furious', 'Beige', 'Accidental', 'Lukewarm', 'Forbidden', 'Emotional', 'Budget', 'Haunted', 'Semi-Detached', 'Unpaid', 'Tactical'];
const NAME_B = ['Forklift', 'Algorithm', 'Gravy', 'Roundabout', 'Meal Deal', 'Printer', 'Lasagne', 'Invoice', 'Pigeon', 'Spreadsheet', 'Radiator', 'Ringtone', 'Cul-de-Sac', 'Voicemail', 'Kebab'];
export const trackName = (g) => `${g.pick(NAME_A)} ${g.pick(NAME_B)}`;

export function rowFeedback(rows) {
  const names = { kick: 'Kick', snare: 'Clap', hat: 'Hats', bass: 'Bass', stab: 'Synth' };
  return Object.keys(names).filter((r) => rows[r] !== null && rows[r] !== undefined)
    .map((r) => `${names[r]} ${rows[r] >= 0.9 ? '🔥' : rows[r] >= 0.5 ? '😐' : '🥶'}`).join('  ·  ');
}
// Where the score came from, so a perfect pattern at a low level makes sense.
export const scoreBreakdown = (r) => (r.parts ? `*Groove ${r.parts.groove}/55  ·  Skill +${r.parts.skill}  ·  Gear +${r.parts.gear}*${r.parts.groove >= 54 && r.score < 70 ? '\n*The pattern was spot on. Better scores now need more skill (make more beats) and better gear.*' : ''}` : '');

// Build the config for a beat minigame.
export function beatMini(s, g, { genre, title, client, lines = [], rules, explicit, start, bonus = 0, done }) {
  const G = genres[genre];
  return {
    type: 'beat',
    title: title || G.name,
    client,
    bpm: G.bpm,
    rules: rules || G.rules,
    lines: [...lines, ...(lines.length ? [] : [G.vague])],
    sheet: !rules && g.has('sheet_' + genre) ? G.sheet : null,
    explicit: !!explicit,
    start: start || null,
    level: g.lvl('production'),
    gear: gearBonus(s) + (s.flags.studio_access && s.city === 'drizzleton' ? 3 : 0),
    // (sequencer caps gear at 15)
    bonus: bonus + (s.flags.use_sample ? 8 : 0),
    done,
  };
}

export function saveTrack(s, g, genre, result) {
  const t = { name: trackName(g), genre, score: result.score, sampled: !!s.flags.use_sample };
  s.tracks.push(t);
  if (s.tracks.length > 8) {
    const worst = s.tracks.reduce((m, x) => (x.score < m.score ? x : m));
    s.tracks.splice(s.tracks.indexOf(worst), 1);
  }
  if (!g.has('usb')) g.give('usb');
  return t;
}

export function takeJob(s, g, id) {
  if (s.jobs.some((j) => j.id === id) || s.doneJobs.includes(id)) return;
  s.jobs.push({ id, due: s.week + jobs[id].weeks, tries: 0 });
  s.board = s.board.filter((b) => b !== id);
}

export function refreshBoard(s, g) {
  const pool = Object.keys(jobs).filter((id) => {
    const j = jobs[id];
    return j.board && !s.doneJobs.includes(id) && !s.jobs.some((x) => x.id === id) && (!j.if || j.if(s, g));
  });
  const board = [];
  while (pool.length && board.length < 3) board.push(pool.splice(Math.floor(g.rand() * pool.length), 1)[0]);
  s.board = board;
}

export const rentFor = (s) => (s.flags.moved_london ? 380 : s.act >= 2 ? 120 : 90);
export const homeHub = () => 'home';

export function failCheck(s) {
  if (s.burnout >= 3) return 'end_burnout';
  if (s.rentStrikes >= 2) return 'end_phoneshop';
  if ((s.counters.scandal || 0) >= 2) return 'end_cancelled';
  if (s.soul <= 0) return 'end_soulless';
  return null;
}

const hooks = [];
export const addWeekHook = (fn) => hooks.push(fn);
export function weekHooks(s, g) {
  // missed deadlines
  const late = s.jobs.filter((j) => j.due < s.week);
  s.jobs = s.jobs.filter((j) => j.due >= s.week);
  late.forEach((j) => { s.doneJobs.push(j.id); g.enqueue('job_expired', { job: j.id }); });
  refreshBoard(s, g);
  hooks.forEach((h) => h(s, g));
}

const weeksLeft = (s, j) => { const n = j.due - s.week; return n <= 0 ? 'due THIS week' : n === 1 ? 'due next week' : `due in ${n} weeks`; };

const HOME_TEXT = {
  drizzleton: (s) => (s.act === 1
    ? 'Your bedroom. Also your studio, your office and, on a bad week, your dining room. A laptop hums on a desk made from two speakers you cannot afford to replace. The poster says DREAM BIG. The ceiling says DAMP.'
    : 'Your bedroom. Same damp, same poster, but there is now a second monitor and a small feeling of momentum. Mum has started calling it "the studio" in the voice people use for "the incident".'),
  london: () => 'Your room in London: a converted airing cupboard in Zone 4 that the listing called a "creative micro-loft". You can touch all four walls from the bed. The rent could buy a horse.',
  berlin: () => 'A hostel bunk in Berlin. Somewhere below, a kick drum has been playing since Thursday. Nobody knows who is responsible. Nobody wants it to stop.',
  ibiza: () => 'A box room above a moped rental place in San Antonio. It is 34 degrees. The fan has two settings: off, and helicopter.',
  la: () => 'A motel off Sunset with a pool the colour of an energy drink. Everyone you have met today is "also a producer". The valet has a better publishing deal than you.',
};

// ---- scenes ----------------------------------------------------------
export const coreScenes = {
  home: {
    hub: true,
    art: (s) => ({ drizzleton: 'bedroom', london: 'flat', berlin: 'hostel', ibiza: 'boxroom', la: 'motel' }[s.city]),
    text: (s) => HOME_TEXT[s.city](s),
    choices: (s, g) => [
      { t: '🎛️ Make a beat', go: 'jam_pick' },
      { t: `📋 Work on a commission (${s.jobs.length})`, if: () => s.jobs.length > 0, go: 'job_pick' },
      { t: '💻 Open the laptop', go: 'laptop' },
      { t: '👩 Go downstairs and talk to Mum', if: () => s.city === 'drizzleton', go: 'mum' },
      { t: '🛋️ Have a lie down  (+30 energy)', slots: 1, fx: () => g.add('energy', 30), go: 'home' },
      { t: '🏖️ Take the whole week off  (full energy, cools burnout)', if: () => s.burnout > 0 || s.energy < 40, need: () => (s.slots < 3 ? 'Needs a whole free week' : null), slots: 3, fx: () => { g.add('energy', 100); if (s.burnout > 0) s.burnout -= 1; }, go: 'weekoff' },
      { t: '🚪 Go out', go: 'map' },
      { t: '🌙 Call it a week', go: '@sleep' },
    ],
  },
  weekoff: {
    text: 'You do nothing. Gloriously, aggressively nothing. You watch a nine-part documentary about bridges. By Sunday you can feel your face again.',
    choices: [{ t: 'Right. Back to it.', go: '@sleep' }],
  },
  map: {
    art: (s) => 'map_' + s.city,
    text: (s) => `${cities[s.city].name}. Where to?`,
    choices: (s, g) => [
      ...locations.filter((l) => l.city === s.city && (!l.if || l.if(s, g))).map((l) => ({ t: `${l.icon} ${l.name}`, go: l.id })),
      { t: '✈️ Leave town', if: () => Object.keys(cities).some((c) => c !== s.city && (!cities[c].if || cities[c].if(s, g))) && (s.flags.london || s.flags.world), go: 'travel' },
      { t: '🏠 Go home', go: 'home' },
    ],
  },
  travel: {
    text: 'Departures. Every option costs money, takes most of a day and involves a sandwich priced like jewellery.',
    choices: (s, g) => [
      ...Object.keys(cities).filter((c) => c !== s.city && (!cities[c].if || cities[c].if(s, g))).map((c) => ({
        t: `${cities[c].name}  (£${cities[c].fare}, half a day)`, cash: cities[c].fare, slots: 1,
        fx: () => { s.city = c; }, go: (st, gg) => (!st.flags['arrived_' + c] && gg.content.scenes['arrive_' + c] ? 'arrive_' + c : 'home'),
      })),
      { t: 'Actually, no', go: 'map' },
    ],
  },

  // ---- making beats --------------------------------------------------
  jam_pick: {
    text: (s) => `You crack your knuckles and open a blank project. The cursor blinks. It is judging you.${s.flags.use_sample ? '\n\n*The Mystery Break is loaded and ready. Legally, this is a decision.*' : ''}`,
    choices: (s, g) => [
      ...Object.keys(genres).filter((id) => id === 'house' || g.has('sheet_' + id) || s.flags['know_' + id]).map((id) => ({
        t: `Make some ${genres[id].name}`, slots: 1, energy: 20,
        mini: () => beatMini(s, g, {
          genre: id, title: 'Free jam: ' + genres[id].name,
          done: (r) => {
            g.xp('production', 10 + Math.round(r.score / 10));
            s.ctx = { result: r, genre: id, track: r.score >= 40 ? saveTrack(s, g, id, r) : null };
            return 'jam_result';
          },
        }),
      })),
      { t: `💿 Mystery Break sample: ${s.flags.use_sample ? 'ON (+8, legally spicy)' : 'off'}`, if: () => g.has('sample_vinyl'), fx: () => g.flag('use_sample', !s.flags.use_sample), go: 'jam_pick' },
      { t: 'Close the laptop', go: 'home' },
    ],
  },
  jam_result: {
    text: (s) => {
      const { result: r, track } = s.ctx;
      const verdict = r.score >= 85 ? 'You listen back. You get goosebumps. You check it is not just the draught. It is not the draught.'
        : r.score >= 70 ? 'You listen back and catch yourself nodding. That is... actually good? You look around for someone to tell. There is only the poster.'
        : r.score >= 55 ? 'It is fine. It is a beat. It has the same relationship to a banger that a sandwich has to a wedding.'
        : r.score >= 40 ? 'It sounds like a washing machine with a grievance. But it is finished, which puts you ahead of most producers.'
        : 'You listen back. Then you lower the laptop lid slowly, the way you would cover something that had died.';
      return `${verdict}\n\n**Score: ${r.score}/100**\n${rowFeedback(r.rows)}\n${scoreBreakdown(r)}\n\n${track ? `Saved to your crate as *"${track.name}"*.` : 'You do not save it. Nobody must ever know.'}`;
    },
    choices: [{ t: 'Onwards', go: 'home' }],
  },

  // ---- laptop --------------------------------------------------------
  laptop: {
    art: 'laptop',
    text: (s) => `You have 47 tabs open. Three are playing audio. You cannot find which.\n\n**Gigslave.com** — *"Freelance music work for people who hate money"* — has ${s.board.length ? `${s.board.length} new request${s.board.length > 1 ? 's' : ''}` : 'nothing new. Check back next week'}.`,
    choices: (s, g) => [
      ...s.board.map((id) => ({ t: `📨 ${jobs[id].title}  (£${jobs[id].pay}, ${jobs[id].weeks} wk)`, fx: () => { s.ctx = { job: id }; }, go: 'job_offer' })),
      { t: '📊 Check your numbers', go: 'numbers' },
      ...(g.content.laptopExtras ? g.content.laptopExtras(s, g) : []),
      { t: 'Close the laptop', go: 'home' },
    ],
  },
  numbers: {
    art: 'laptop',
    text: (s, g) => {
      const plays = Math.round(15 + s.hype * s.hype * 12);
      const best = g.bestTrack();
      return `**Week ${s.week}.** ${best ? `Your best track is *"${best.name}"* (${best.score}/100). You have ${s.tracks.length} in the crate.` : 'You have not finished a single track. Statistically, this makes you a producer.'}\n\nTotal plays: **${plays.toLocaleString()}**. ${s.hype < 5 ? 'Twelve are from your family, two are bots, and one is someone who clicked by accident.' : s.hype < 30 ? 'Some of them are from people you have never met. You find this thrilling and slightly unsafe.' : 'Strangers have opinions about you now. A man called "kickdrum_dave_1987" hates your hi-hats and has said so eleven times.'}\n\nStreaming income this month: **£${(plays * 0.00007).toFixed(2)}**.\n\nProduction lvl ${g.lvl('production')}  ·  Mixing lvl ${g.lvl('mixing')}  ·  DJing lvl ${g.lvl('djing')}  ·  Schmoozing lvl ${g.lvl('schmooze')}${s.debt ? `\n\nYou owe **£${s.debt}**. The next money you earn goes straight to it.` : ''}`;
    },
    choices: [{ t: 'Close the tab. And the feelings.', go: 'laptop' }],
  },

  // ---- commissions ---------------------------------------------------
  job_offer: {
    who: (s) => jobs[s.ctx.job].client,
    text: (s) => { const j = jobs[s.ctx.job]; return `${j.pitch}\n\n**£${j.pay}**, due in ${j.weeks} week${j.weeks > 1 ? 's' : ''}. Genre: ${genres[j.genre].name}.`; },
    choices: (s, g) => [
      { t: 'Take the job', fx: () => takeJob(s, g, s.ctx.job), go: 'laptop' },
      { t: 'Leave it', go: 'laptop' },
    ],
  },
  job_pick: {
    text: 'Paid work. The reason you got into music: other people\'s opinions.',
    choices: (s, g) => [
      ...s.jobs.map((job) => {
        const j = jobs[job.id];
        return {
          t: `${j.title}  (${weeksLeft(s, job)}${job.tries ? `, revision ${job.tries}` : ''})`, slots: 1, energy: 20,
          mini: () => beatMini(s, g, {
            genre: j.genre, title: j.title, client: j.client, lines: j.lines, rules: j.rules, explicit: j.explicit, start: job.pattern,
            done: (r) => {
              const pass = j.pass || 60;
              const tier = r.score >= pass + 12 ? 'great' : r.score >= pass ? 'ok' : 'bad';
              job.pattern = r.pattern;
              g.xp('production', 10 + Math.round(r.score / 10));
              g.flag('know_' + j.genre);
              s.ctx = { job: job.id, result: r, tier };
              if (tier === 'bad') {
                job.tries += 1;
                if (job.tries >= 3) { s.ctx.fired = true; g.add('cred', -3); s.jobs = s.jobs.filter((x) => x !== job); s.doneJobs.push(job.id); }
              } else {
                g.add('cash', tier === 'great' ? Math.round(j.pay * 1.25) : j.pay);
                g.add('cred', (j.cred === undefined ? 1 : j.cred) + (tier === 'great' ? 1 : 0));
                s.jobs = s.jobs.filter((x) => x !== job); s.doneJobs.push(job.id);
                g.count('jobs_done');
                if (j.onDone) j.onDone(s, g, tier);
              }
              return 'job_result';
            },
          }),
        };
      }),
      { t: 'Not right now', go: 'home' },
    ],
  },
  job_result: {
    who: (s) => jobs[s.ctx.job].client,
    text: (s) => {
      const j = jobs[s.ctx.job]; const { result: r, tier, fired } = s.ctx;
      const line = tier === 'great' ? j.great : tier === 'ok' ? j.ok : fired ? (j.fired || 'I have decided to go in a different direction. The direction is "someone else". Do not contact me again.') : j.bad;
      return `${line}\n\n**Score: ${r.score}/100** (needed ${j.pass || 60})\n${rowFeedback(r.rows)}\n${scoreBreakdown(r)}${tier === 'bad' && !fired ? '\n\n*Your pattern is saved. Tweak it and try again. Three strikes and they walk.*' : ''}`;
    },
    choices: (s) => [{ t: s.ctx.tier === 'bad' ? 'Back to the drawing board' : 'Invoice sent', go: (st) => jobs[st.ctx.job].after && st.ctx.tier !== 'bad' ? jobs[st.ctx.job].after : 'home' }],
  },
  job_expired: {
    who: (s) => jobs[s.ctx.job].client,
    enter: (s, g) => { g.add('cred', -2); },
    text: (s) => `*An email, subject line in capitals.*\n\n"${jobs[s.ctx.job].title}" was due last week. I have left you a one-star review. It says "ghosted me". I added a ghost emoji so people know I am serious.`,
    choices: [{ t: 'Ah.', go: '@next' }],
  },

  // ---- rent ----------------------------------------------------------
  rent: {
    art: (s) => (s.flags.moved_london ? 'flat' : 'kitchen'),
    who: (s) => (s.flags.moved_london ? null : 'mum'),
    enter: (s, g) => {
      const amount = rentFor(s);
      g.add('cash', -amount);
      s.ctx = { rent: amount, short: s.debt > 0 };
      if (s.debt > 0) s.rentStrikes += 1; else s.rentStrikes = 0;
    },
    text: (s) => {
      const { rent, short } = s.ctx;
      if (s.flags.moved_london) {
        return short
          ? `Rent day. £${rent}. You do not have it.\n\nYour landlord, a property company called "Hearth & Soul Living Solutions", sends an automated email with the subject line "We're sad :(" and a PDF titled FINAL_NOTICE_1.\n\n**You owe £${s.debt}. Be short again next month and it is over.**`
          : `Rent day. £${rent} leaves your account with the quiet efficiency of a pickpocket. The airing cupboard is yours for another month.`;
      }
      return short
        ? `"Rent, love. £${rent}."\n\nYou explain about cash flow. Mum listens with the face she uses for the news.\n\n"I'm not angry," she says, which is worse. "But your cousin Dean says they're hiring at Phone Shack. He's a *team leader* now."\n\n**You owe £${s.debt}. Be short again next month and it is Phone Shack.**`
        : `"Rent, love. £${rent}."\n\nYou hand it over. Mum counts it, tucks it in the biscuit tin and gives you a look that is 60% pride and 40% surprise.`;
    },
    choices: [{ t: 'Another month survived', go: '@next' }],
  },
};
