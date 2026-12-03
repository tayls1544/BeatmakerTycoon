// Acts 1 and 2: Drizzleton. Bedroom, vape shop, record shop, pawn shop,
// the pub, Drizzleton Studios, and the first taste of the dark side.

import { items, takeJob, addLocations, addWeekHook, gearBonus } from './core.js';

addLocations(
  { id: 'vape', city: 'drizzleton', icon: '💨', name: 'Drizzleton Vape Planet' },
  { id: 'phoneshack', city: 'drizzleton', icon: '📱', name: 'Phone Shack' },
  { id: 'records', city: 'drizzleton', icon: '💿', name: 'Wax Lyrical Records' },
  { id: 'pawn', city: 'drizzleton', icon: '🏪', name: 'Cash Regrettors' },
  { id: 'pub', city: 'drizzleton', icon: '🍺', name: 'The King\'s Arms' },
  { id: 'studio', city: 'drizzleton', icon: '🎚️', name: 'Drizzleton Studios', if: (s) => s.flags.studio_known },
);

const goal = (g, t) => g.flag('goal', t);
const thisWeek = (s, k) => s.flags[k] === s.week;

const GEAR = ['headphones', 'midi', 'monitors', 'cooler', 'backup', 'hivis', 'black_tee', 'earplugs'];
const SHEETS = ['sheet_techno', 'sheet_dnb', 'sheet_garage', 'sheet_hiphop', 'sheet_disco', 'sheet_dubstep'];

export const act1Scenes = {
  // ---- opening -------------------------------------------------------
  intro: {
    art: 'bedroom', title: 'ACT 1: THE BEDROOM',
    text: (s) => `Drizzleton. A town twinned with nowhere, because nowhere declined.\n\nYou are **${s.name}**: bedroom producer, future legend, current owner of £80 and a copy of BeatStation whose free trial ended in 2019.\n\nTonight you finished a track. You uploaded it. It has been live for six hours and has four plays. You are three of them.`,
    choices: [{ t: 'Refresh the page', go: 'intro2' }],
  },
  intro2: {
    art: 'bedroom',
    text: 'Five plays.\n\nYou punch the air. Then you check who it was.\n\nIt was Mum.',
    choices: [{ t: 'Still counts', go: 'intro3' }],
  },
  intro3: {
    art: 'kitchen', who: 'mum',
    enter: (s, g) => goal(g, 'Earn some money. Darren at Vape Planet wants "someone who does music".'),
    text: '"Lovely song, sweetheart. Very... busy." Mum puts the kettle on, which means a Talk.\n\n"Now. You\'re twenty-four. I\'m not charging you what your cousin Dean pays, but it\'s **£90 rent every four weeks** from now on, and I want it in the biscuit tin."\n\n"Darren at the vape shop was asking if I knew anyone who *does music*. I said you do something on the computer. Go and see him."',
    choices: [
      { t: '"I\'m an artist, Mum."', go: 'intro4' },
      { t: '"...Is the vape shop hiring?"', go: 'intro4' },
    ],
  },
  intro4: {
    art: 'kitchen', who: 'mum',
    text: '"You\'re whatever pays £90, love."\n\nShe hands you a tea. It is perfect. It is always perfect. This is the only reliable thing in your life.\n\n*Each week you get three blocks of time. Making music, working and gigging all cost time and energy. Run out of energy and keep pushing, and you will burn out. When you are done for the week, go home and call it a week.*\n\n*Nominations for the Golden Kick Drum Awards close in week 52. You have one year.*',
    choices: [{ t: 'Drink the tea. Begin the legend.', go: 'home' }],
  },

  // ---- Mum -----------------------------------------------------------
  mum: {
    art: 'kitchen', who: 'mum',
    text: (s, g) => g.pick([
      '"Look who it is. Mozart." She does not look up from the crossword. "Seven letters, *unpaid creative type*."',
      '"Mrs Henderson says the wall was vibrating again. I told her it\'s your job. She laughed for quite a long time."',
      '"Your dad told his golf friends you\'re a music producer. They asked if you know Ed Sheeran. He said yes."',
      '"I listened to your new one in the car. I turned it up at the lights so people would hear."',
    ]),
    choices: (s, g) => [
      { t: '☕ "Any chance of a tea?"  (+15 energy, once a week)', need: () => (thisWeek(s, 'tea_week') ? 'She has already made you one this week. "I\'m not a café."' : null), fx: () => { g.add('energy', 15); g.flag('tea_week', s.week); }, go: 'mum_tea' },
      { t: '"Mum, can I borrow £50?"', if: () => !s.flags.mum_loan && s.cash < 40, fx: () => { g.add('cash', 50); g.flag('mum_loan'); g.add('soul', -2); }, go: 'mum_loan' },
      { t: '"Mum, I\'m moving to London."', if: () => s.flags.london && !s.flags.moved_london, go: 'mum_london' },
      { t: 'Back upstairs', go: 'home' },
    ],
  },
  mum_tea: { art: 'kitchen', who: 'mum', text: 'She makes the tea. You drink the tea. For ninety seconds, nothing is wrong with anything.', choices: [{ t: 'Thanks, Mum', go: 'home' }] },
  mum_loan: { art: 'kitchen', who: 'mum', text: 'She gets the biscuit tin down without a word and counts out fifty pounds in fivers, slowly, so you can feel each one.\n\n"That\'s a loan. Not a *loan* loan. A *mum* loan. They\'re worse."', choices: [{ t: 'You feel about nine years old', go: 'home' }] },

  // ---- Vape Planet ---------------------------------------------------
  vape: {
    art: 'vape', who: 'darren',
    text: (s) => (!s.flags.met_darren
      ? 'Vape Planet. A shop the size of a wardrobe, inside a cloud the size of a weather system. Somewhere in the mango-scented fog, a man in a snapback is restocking something called "Unicorn Milk".\n\n"Alright! You\'re the music one? Your mum said. I need a **jingle**, mate. For the telly screen. Something that says *flavour*. Something that says *up to 600 puffs*. Forty quid."'
      : s.jobs.some((j) => j.id === 'vape_jingle') ? '"How\'s my jingle coming? No rush. Well. Some rush. The screen\'s just showing the Windows logo at the minute."'
      : '"Here we go! Drizzleton\'s Hans Zimmer. Fancy a Tropical Thunder? Four quid. It\'s mostly caffeine and a thing that\'s banned in Norway."'),
    choices: (s, g) => [
      { t: '"Forty quid? I\'m in."', if: () => !s.flags.met_darren, fx: () => { g.flag('met_darren'); takeJob(s, g, 'vape_jingle'); goal(g, 'Go home and make Darren\'s jingle (Work on a commission).'); }, go: 'vape_brief' },
      { t: '🥤 Buy a Tropical Thunder  (£4, +15 energy, once a week)', if: () => s.flags.met_darren, cash: 4, need: () => (thisWeek(s, 'thunder_week') ? 'One a week. "Health and safety, mate. And my insurance."' : null), fx: () => { g.add('energy', 15); g.flag('thunder_week', s.week); }, go: 'vape' },
      { t: 'Leave, smelling of mango', go: 'map' },
    ],
  },
  vape_brief: {
    art: 'vape', who: 'darren',
    text: '"Lovely. I\'ve written down what I want." He hands you a till receipt with biro on the back.\n\n"Kick drum like a heartbeat. Clap. That synth sound, three notes: *Vape. Pla. Net.* And NO hi-hats. They sound like a leak, and in this trade that\'s bad for business."\n\n*New commission. Work on it from your bedroom. Read the brief: the client is always right, especially when they are wrong.*',
    choices: [{ t: 'Pocket the receipt', go: 'map' }],
  },
  vape_done: {
    art: 'vape', who: 'darren',
    enter: (s, g) => { g.flag('kev_intro'); goal(g, 'Get a gig. Big Kev at The King\'s Arms needs a DJ on Thursdays.'); },
    text: '"Here, listen. My mate Big Kev runs the King\'s Arms. His Thursday DJ has got too big for his boots. Literally, he bought boots. Go and see Kev. Tell him Darren sent you."\n\nHe taps the side of his nose and vanishes into a cloud of Blue Razz.',
    choices: [{ t: 'Your first industry contact', go: 'home' }],
  },

  // ---- Phone Shack ---------------------------------------------------
  phoneshack: {
    art: 'map_drizzleton', who: 'dean',
    text: (s, g) => (!s.flags.met_dean
      ? 'Phone Shack. Phones, repairs, contracts, and leaning in the doorway in a company fleece, your cousin **Dean**.\n\n"Alright, superstar." He says it the way people say "alright, mate" to a dog that has just been sick. "Still doing the beats? Mum says you\'re doing *jingles* now. For a *vape shop*."\n\n"No shame. Everyone starts somewhere. I started on the till. Now I\'m Team Leader." He taps his badge. It says TEAM LEADER. "There\'s always a polo shirt here with your name on it, cuz. Literally. I had one printed. Just in case."'
      : g.pick([
        '"Cuz! Still making the bleeps?" He leans on the doorframe. "We\'ve got targets this month. Screen protectors. I could get you in by Friday."',
        '"Mum says you played a pub. Nice. We had a *regional* away day. Bowling. I came second."',
        '"Heard your tune in the car park. Gary from Repairs said it was \'alright\'. That\'s high praise. Gary hates everything."',
        '"Your polo\'s still in the back, cuz. Just saying. Medium. I guessed."',
      ])),
    choices: (s, g) => [
      { t: '"I\'m doing fine, Dean."', fx: () => { if (!s.flags.met_dean) { g.flag('met_dean'); g.add('soul', 2); } }, go: 'phoneshack_fine' },
      { t: '📱 Get your cracked screen fixed  (£15, +5 energy: you can finally read your emails)', if: () => !s.flags.screen_fixed, cash: 15, fx: () => { g.flag('screen_fixed'); g.flag('met_dean'); g.add('energy', 5); }, go: 'phoneshack_screen' },
      { t: 'Walk on, briskly', fx: () => g.flag('met_dean'), go: 'map' },
    ],
  },
  phoneshack_fine: { art: 'map_drizzleton', who: 'dean', text: '"Course you are. Course you are." Dean nods for slightly too long. "Polo\'s there if you need it. No questions. Well. Some questions. Mostly from your mum."\n\nYou walk away with your head held high, and decide that the polo shirt is the single most frightening object in Drizzleton.', choices: [{ t: 'Never wear the polo', go: 'map' }] },
  phoneshack_screen: { art: 'map_drizzleton', who: 'dean', text: 'Dean fixes the screen himself, in four minutes, with the calm of a surgeon. It is genuinely impressive.\n\n"See? A *skill*," he says. "Pays every month, this. Every single month." He gives you the family discount, which is a 5% surcharge "for the admin".', choices: [{ t: 'Your screen is beautiful', go: 'map' }] },

  // ---- Wax Lyrical ---------------------------------------------------
  records: {
    art: 'records',
    text: (s) => (!s.flags.met_klaus
      ? 'Wax Lyrical Records. It smells of dust, cardboard and opinions. Behind the counter a man in a black polo neck is pricing a record with the care of a surgeon.\n\nIn the corner, a woman in a blue jacket is flicking through the house section at tremendous speed.'
      : 'Wax Lyrical Records. Klaus is behind the counter, disapproving of a customer\'s purchase. Sarah is in the corner, digging.'),
    choices: (s) => [
      { t: 'Talk to the man at the counter', go: 'klaus' },
      { t: 'Talk to the woman in the blue jacket', go: 'sarah' },
      { t: 'Leave', go: 'map' },
    ],
  },
  klaus: {
    art: 'records', who: 'klaus',
    enter: (s, g) => { if (!s.flags.met_klaus) { g.flag('met_klaus'); g.xp('schmooze', 4); } },
    text: (s, g) => (s.flags.klaus_respect
      ? '"Ah. The one who understands." Klaus inclines his head by one centimetre. From him, this is a hug.'
      : g.pick([
        '"You make music *on a laptop*." He lets the words sit there, like something the cat brought in. "I sell cheat sheets. For people like you. They are not cheating. They are *mercy*."',
        '"Someone asked me today for something *uplifting*. I gave them directions to the garden centre."',
        '"In Berlin, I once danced for nineteen hours to one kick drum. It was the best conversation I have ever had."',
      ])),
    choices: (s, g) => [
      ...SHEETS.filter((i) => !g.has(i)).map((i) => ({ t: `Buy: ${items[i].name}  (£${items[i].price})`, cash: items[i].price, fx: () => g.give(i), go: 'klaus_buy' })),
      { t: `Buy: ${items.sample_vinyl.name}  (£${items.sample_vinyl.price})`, if: () => !g.has('sample_vinyl') && s.act >= 2, cash: items.sample_vinyl.price, fx: () => g.give('sample_vinyl'), go: 'klaus_vinyl' },
      { t: '🎧 Play him your best techno', if: () => !s.flags.klaus_respect && s.tracks.some((t) => t.genre === 'techno'), go: 'klaus_listen' },
      { t: 'Back away from the counter', go: 'records' },
    ],
  },
  klaus_buy: { art: 'records', who: 'klaus', text: '"Study it. Then burn it. A true producer needs no instructions." He pauses. "Do not actually burn it. No refunds."', choices: [{ t: 'Noted', go: 'klaus' }] },
  klaus_vinyl: { art: 'records', who: 'klaus', text: '"This one has no label. No name. One perfect drum break. I do not know who made it." He slides it over.\n\n"Sample it if you like. But somebody, somewhere, owns that break. They always do. And they always find out *after* it is a hit."\n\n*You can now switch the Mystery Break on when making a beat. +8 quality. Consequences: pending.*', choices: [{ t: 'It will probably be fine', go: 'klaus' }] },
  klaus_listen: {
    art: 'records', who: 'klaus',
    enter: (s, g) => { const best = Math.max(...s.tracks.filter((t) => t.genre === 'techno').map((t) => t.score)); s.ctx = { best }; if (best >= 70) { g.flag('klaus_respect'); g.add('cred', 3); g.xp('schmooze', 8); } },
    text: (s) => (s.ctx.best >= 70
      ? 'Klaus puts on the shop headphones. He closes his eyes. For three minutes he does not move. A customer tries to pay and is ignored.\n\nHe takes the headphones off.\n\n"No melody. No clap. No joy." A long pause. "It is *good*."\n\nHe writes something on a scrap of sleeve. "If you ever go to Berlin, to Bergwerk, the man on the door will ask who you came to see. The answer is **Helga Hertz**. Say nothing else."'
      : 'Klaus listens for eleven seconds and removes the headphones as if they were damp.\n\n"I can hear you *trying to be liked*. Come back when you have stopped." (He wants techno scoring 70 or more.)'),
    choices: [{ t: 'Right', go: 'klaus' }],
  },
  sarah: {
    art: 'records', who: 'sarah',
    enter: (s, g) => {
      s.ctx = { first: !s.flags.met_sarah };
      if (!s.flags.met_sarah) { g.flag('met_sarah'); g.give('sheet_house'); g.xp('schmooze', 6); return null; }
      if (!s.flags.studio_known && s.doneJobs.includes('vape_jingle') && g.n('gigs') >= 1) return 'sarah_studio';
      if (s.flags.studio_known && !s.flags.london && s.cred >= 30 && g.best() >= 68) return 'sarah_london';
      return null;
    },
    text: (s, g) => (s.ctx.first
      ? '"Oh hey! You\'re the one who made the vape thing? No? Not yet? Well, you look like someone who makes things."\n\nShe is **Sarah \'Vinyl\' Chen**. She had a record in the actual charts in 2009 and has been politely refusing to talk about it since.\n\n"Can I be honest? Most people starting out don\'t know where the hi-hats go. No shame. Here." She scribbles on the back of a flyer. "House music, on one page. Free. Pay it forward when you\'re famous."'
      : g.pick([
        '"The secret? Finish things. A finished bad track teaches you more than forty perfect eight-bar loops."',
        '"If a client says \'make it pop more\', turn it up 1dB and send it back. Works every time."',
        '"Read every contract twice. Then get someone boring to read it. Boring people save careers."',
        '"Don\'t play anyone your track in the car. It always sounds amazing in the car. The car lies."',
        '"After a bad score, look at which part was cold and which was hot. The feedback is telling you exactly what to fix."',
      ])),
    choices: (s, g) => [
      { t: '"How do I actually get anywhere?"', go: 'sarah_advice' },
      { t: 'Let her get back to digging', go: 'records' },
    ],
  },
  sarah_advice: {
    art: 'records', who: 'sarah',
    text: (s, g) => (!s.doneJobs.includes('vape_jingle') ? '"Do the paid thing first. Even if it\'s a vape jingle. *Especially* if it\'s a vape jingle. Nobody tells you this, but ninety percent of music careers are built on jingles and lies."'
      : g.n('gigs') < 1 ? '"Play out. Anywhere. A pub, a wedding, a car park. You learn more from one empty dancefloor than a year of tutorials. Make a beat first so you\'ve got a demo to hand over."'
      : !s.flags.london ? `"You're doing it right. Keep stacking credits. When your name means something round here and you've got one properly good track, we'll talk about London." *(Cred 30+ and a track scoring 68+. You have cred ${s.cred} and a best of ${g.best()}.)*`
      : '"You know what to do now. Go and be a nuisance in London. Read the contracts."'),
    choices: [{ t: 'Thanks, Sarah', fx: (s, g) => g.xp('schmooze', 2), go: 'records' }],
  },
  sarah_studio: {
    art: 'records', who: 'sarah', title: 'ACT 2: THE LOCAL SCENE',
    enter: (s, g) => { g.flag('studio_known'); s.act = 2; g.add('cred', 2); goal(g, 'Go to Drizzleton Studios and ask Mike about the runner job.'); },
    text: '"I heard about your set at the King\'s Arms. And the jingle. Darren plays it on a loop, I can hear it from here."\n\n"Listen. My mate Mike runs **Drizzleton Studios**, out by the retail park. He needs a runner. It\'s tea and cables and being shouted at, but you\'ll be in a real room with real people making real records. That is how every single person I know got started."\n\n"Tell him I sent you. And whatever he says about the roof, do not go up on the roof."',
    choices: [{ t: 'A real studio!', go: 'records' }],
  },
  sarah_london: {
    art: 'records', who: 'sarah',
    enter: (s, g) => { g.flag('london'); goal(g, 'Get to London (Go out → Leave town) and get your demo to a label.'); },
    text: '"Okay. Sit down. I listened to your new one properly, on the big speakers."\n\nShe looks at you for a moment.\n\n"It\'s *good*. Not Drizzleton good. Good good. You\'ve outgrown this place. It\'s time to go to **London** and make yourself somebody\'s problem."\n\n"Two labels worth your time. **Megalith Records**: huge, shiny, will try to own your organs. And **Tiny Dog Recordings**: one woman, a railway arch, an actual dog. Nobody answers demo emails. You have to get *in the room*."\n\n"Train\'s sixty quid. Rent down there is... well. You\'ll see. Go."',
    choices: [{ t: 'London!', go: 'records' }],
  },
  mum_london: {
    art: 'kitchen', who: 'mum',
    text: '"London."\n\nShe puts the crossword down. This has never happened before.\n\n"Your room stays exactly as it is. I\'m not turning it into a gym, whatever your father says."\n\nShe presses something into your hand. It is a twenty-pound note folded around a teabag.\n\n"For emergencies. The teabag, I mean. They don\'t do proper tea down there."\n\n*Once you rent a place in London, rent will be £380 every four weeks instead of Mum\'s rate.*',
    choices: [{ t: 'Hug your mum', fx: (s, g) => { g.add('cash', 20); g.add('soul', 5); g.flag('mum_blessing'); }, go: 'home' }],
  },

  // ---- Cash Regrettors -----------------------------------------------
  pawn: {
    art: 'pawn',
    text: (s, g) => `Cash Regrettors. Every abandoned hobby in Drizzleton ends up here: guitars, drones, a bread maker, forty-one ukuleles.\n\nThe man behind the grille does not speak. He only points at price tags.${gearBonus(s) ? `\n\n*Your gear adds +${gearBonus(s)} to every beat.*` : ''}`,
    choices: (s, g) => [
      ...GEAR.filter((i) => !g.has(i)).map((i) => ({ t: `${items[i].icon} ${items[i].name}  (£${items[i].price})`, cash: items[i].price, fx: () => { g.give(i); s.ctx = { item: i }; }, go: 'pawn_buy' })),
      { t: 'Sell something', if: () => GEAR.some((i) => g.has(i)), go: 'pawn_sell' },
      { t: 'Leave', go: 'map' },
    ],
  },
  pawn_buy: { art: 'pawn', text: (s) => `He slides it under the grille.\n\n**${items[s.ctx.item].name}.** ${items[s.ctx.item].desc}`, choices: [{ t: 'Keep browsing', go: 'pawn' }] },
  pawn_sell: {
    art: 'pawn',
    text: 'He looks at what you are holding. He looks at you. He holds up some fingers. It is always fewer fingers than you hoped.',
    choices: (s, g) => [
      ...GEAR.filter((i) => g.has(i)).map((i) => ({ t: `Sell ${items[i].name} for £${Math.floor(items[i].price / 2)}`, fx: () => { g.take(i); g.add('cash', Math.floor(items[i].price / 2)); }, go: 'pawn_sell' })),
      { t: 'Keep your dignity', go: 'pawn' },
    ],
  },

  // ---- The King's Arms ----------------------------------------------
  pub: {
    art: 'pub',
    text: (s) => 'The King\'s Arms. A sticky carpet, a fruit machine that plays the first four notes of a song nobody can place, and a DJ booth made from a converted carvery station. You can still see where the gravy went.',
    choices: (s, g) => [
      { t: 'Talk to the landlord', go: 'kev' },
      { t: 'Talk to the DJ in the sunglasses', go: 'ego' },
      { t: 'A man in a headset is waving at you', if: () => s.flags.brad_waiting && !s.flags.brad_done, go: 'brad' },
      { t: 'Leave', go: 'map' },
    ],
  },
  kev: {
    art: 'pub', who: 'kev',
    text: (s, g) => (!s.flags.kev_intro ? '"We\'ve got a DJ, pal." Big Kev nods at the booth without looking up from the glass he is polishing. The glass is not getting cleaner. "Unless someone I trust says otherwise, we\'ve got a DJ."'
      : !g.has('usb') ? '"Darren sent you? Darren\'s alright. Bring us something to listen to, though. I\'m not putting you on blind. I did that once. Morris dancers."\n\n*(Make a beat at home first. Anything you save goes on your demo USB.)*'
      : g.n('gigs') === 0 ? '"Darren says you\'re decent. I\'ve had a listen to your stick. Didn\'t hate it." For Kev this is poetry.\n\n"Thursday. Nine till eleven. **Forty quid and a pint.** Rules: no swearing on the mic, no dubstep before ten, and if Wendy asks for Whitney, you play Whitney."'
      : '"Thursday again? Forty quid. Same rules. Wendy\'s in."'),
    choices: (s, g) => [
      {
        t: '🎧 Play the Thursday slot  (evening)', if: () => s.flags.kev_intro && g.has('usb'), slots: 1, energy: 25,
        need: () => (thisWeek(s, 'gig_week') ? 'You have already played this week' : null),
        mini: () => ({
          type: 'gig', venue: 'The King\'s Arms', rounds: 6, hard: 0, crowd0: 35, level: g.lvl('djing'), tracks: s.tracks, crowdKind: 'pub',
          intro: 'Nine o\'clock. Eleven people, one dog, and Wendy, who is already asking for Whitney. Watch the room and pick what to play next.',
          done: (r) => {
            g.flag('gig_week', s.week); g.count('gigs'); g.xp('djing', 12 + Math.round(r.score / 10));
            const pay = r.score >= 40 ? 40 : 20;
            g.add('cash', pay); g.add('cred', r.score >= 75 ? 2 : r.score >= 50 ? 1 : 0); g.add('hype', r.score >= 75 ? 3 : r.score >= 50 ? 1 : 0);
            if (r.score >= 55 && !s.flags.brad_done) g.flag('brad_waiting');
            if (r.score >= 55 && !s.flags.ego_offer) g.flag('ego_jealous');
            s.ctx = { gig: r, pay };
            return 'pub_gig_result';
          },
        }),
      },
      { t: 'Leave him to his glass', go: 'pub' },
    ],
  },
  pub_gig_result: {
    art: 'pub', who: 'kev',
    enter: (s, g) => { if (g.n('gigs') === 1) goal(g, s.flags.met_sarah ? 'Tell Sarah at Wax Lyrical how it went.' : 'Meet the woman in the blue jacket at Wax Lyrical Records.'); },
    text: (s) => {
      const r = s.ctx.gig;
      const line = r.score >= 75 ? '"Well." Kev is almost smiling. "Wendy danced. Wendy hasn\'t danced since the Jubilee. The *first* Jubilee." He counts out forty quid and pours the pint himself.'
        : r.score >= 50 ? '"Not bad. Nobody left, nobody cried, nobody rang the council. That\'s a good Thursday." Forty quid, and a pint with slightly too much head.'
        : r.score >= 40 ? '"It was... a set. You played songs, in an order." He hands over the forty quid like a man tipping a taxi that got lost.'
        : '"I\'m giving you twenty. The other twenty is going to Wendy, for what she went through."';
      return `${line}\n\n**Crowd: ${r.score}/100**${r.wrecks ? `  ·  Trainwrecks: ${r.wrecks}` : ''}`;
    },
    choices: [{ t: 'Pack up your USB', go: 'pub' }],
  },
  ego: {
    art: 'pub', who: 'ego',
    enter: (s, g) => { if (s.flags.ego_jealous && !s.flags.ego_offer) return 'ego_offer'; return null; },
    text: (s, g) => g.pick([
      '"You know who I am, right? I\'m basically the king of this scene." The scene, at present, is four people and a dog.',
      '"Have you seen my Instagram? Eight hundred and forty-seven followers. Organic. Mostly."',
      '"I\'d give you advice but honestly my advice is a paid course now. Five hundred quid. There\'s a PDF."',
      '"I played a tune last night so deep the smoke alarm went off. That\'s not a joke. It was the toaster. But still."',
    ]),
    choices: [{ t: 'Nod and escape', fx: (s, g) => g.xp('schmooze', 1), go: 'pub' }],
  },
  ego_offer: {
    art: 'pub', who: 'ego',
    enter: (s, g) => { g.flag('ego_offer'); },
    text: 'DJ Ego-Maniac takes his sunglasses off. You did not know they came off.\n\n"Alright. I heard your set. It was fine. Whatever. Look." He leans in. He smells of Lynx and ambition.\n\n"I\'ve got a label in Leeds sniffing around, and I need a track by next month. I haven\'t got *time* to make one, I\'m too busy being a brand. You make it. I put my name on it. **Two hundred and fifty quid, cash.** Nobody ever knows."\n\n*That is nearly three months of Mum\'s rent. It is also your work with his face on it.*',
    choices: (s, g) => [
      { t: '"Deal. Cash up front."  (take the ghost job)', fx: () => { g.add('cash', 125); takeJob(s, g, 'ghost_ego'); g.add('soul', -4); }, go: 'ego_yes' },
      { t: '"My name goes on my music."', fx: () => { g.add('soul', 5); g.flag('ego_refused'); }, go: 'ego_no' },
    ],
  },
  ego_yes: { art: 'pub', who: 'ego', text: '"Smart." He peels off half the money. The notes are warm. "Rest on delivery. House. Proper four-to-the-floor. And if anyone asks, I made it in a cabin. In Norway. Alone."\n\n*New commission: a ghost-produced track for DJ Ego-Maniac.*', choices: [{ t: 'Put the sunglasses back on him', go: 'pub' }] },
  ego_no: { art: 'pub', who: 'ego', text: '"Your *name*?" He laughs. "Mate, nobody knows your name. That\'s the whole point of you."\n\nHe puts the sunglasses back on. "Offer\'s gone. Remember this when I\'m headlining."\n\nYou walk away two hundred and fifty pounds poorer than you could have been and, somehow, slightly taller.', choices: [{ t: 'Worth it. Probably.', go: 'pub' }] },

  // ---- Brad and the first contract ------------------------------------
  brad: {
    art: 'pub', who: 'brad',
    text: '"BIG fan. Huge. I caught the last four minutes of your set and I said to myself: *that\'s content*."\n\nHe is wearing a headset that is not connected to anything.\n\n"Brad. They call me **The Algorithm**, because I\'m always optimising. I manage talent. Well. I will, from today, if you sign. I\'ve got a contract right here, totally standard, don\'t even need to read it, my cousin did it and he nearly passed the bar."\n\n*A manager could open doors. Or empty your account. Strike out any clause you do not like, then sign or walk.*',
    choices: (s, g) => [
      {
        t: '📜 Read the contract',
        mini: () => ({
          type: 'contract', title: 'Artist Management Agreement', party: 'Brad "The Algorithm" Management Solutions (a sole trader)',
          hints: g.has('lawyer_card') ? 2 : 0,
          clauses: [
            { id: 'cut', text: 'The Manager shall receive 20% of the Artist\'s gross income from music.', why: 'Steep but standard. Striking it insults him.' },
            { id: 'term', trap: true, text: 'This Agreement lasts for a term of 25 years and renews automatically unless cancelled by fax.', why: 'Twenty-five years. By fax.' },
            { id: 'meet', text: 'The Artist agrees to attend reasonable meetings arranged by the Manager.' },
            { id: 'emo', trap: true, text: 'Commission rises to 50% on any income to which the Manager has "emotionally contributed".', why: 'He will have emotionally contributed to all of it.' },
            { id: 'best', text: 'The Manager will use his best efforts to advance the Artist\'s career.' },
            { id: 'poa', trap: true, text: 'The Artist grants the Manager full control of the Artist\'s bank account, passwords and legal name.', why: 'Your NAME.' },
            { id: 'exit', text: 'Either party may end this Agreement with 30 days\' written notice.', why: 'This one protects you. Do not strike it.' },
          ],
          done: (r) => {
            g.flag('brad_done'); g.xp('schmooze', 8);
            s.ctx = { c: r };
            if (!r.signed) { g.add('soul', 3); return 'brad_walk'; }
            if (r.wrong >= 2) return 'brad_huff';
            g.flag('manager');
            if (r.missed.length) { g.flag('brad_bad'); r.missed.forEach((m) => g.flag('brad_' + m)); g.later(4, 'ev_brad_skim'); return 'brad_signed_bad'; }
            g.add('hype', 5);
            return 'brad_signed_ok';
          },
        }),
      },
      { t: '"I\'ll think about it."', go: 'pub' },
    ],
  },
  brad_walk: { art: 'pub', who: 'brad', text: '"You\'re walking away? From *this*?" Brad gestures at himself, top to bottom. "Okay. Okay. No, that\'s fine. I\'ve got a lot of other artists. I\'ve got a guy who does bird noises."\n\nHis headset beeps. It is not connected to anything.', choices: [{ t: 'Leave him to the bird guy', go: 'pub' }] },
  brad_huff: { art: 'pub', who: 'brad', text: '"You\'ve crossed out *everything*. You\'ve crossed out the bit where I try my best! Who crosses out best efforts?"\n\nBrad snatches the contract back, wounded.\n\n"I don\'t think we\'re aligned. I\'m going to go and find someone who believes in The Algorithm."', choices: [{ t: 'Fair', go: 'pub' }] },
  brad_signed_ok: { art: 'pub', who: 'brad', text: (s) => `Brad looks at the crossed-out clauses. His lip wobbles.\n\n"You read it. *Nobody* reads it." A pause. "Respect. Honestly. Fine. Twenty percent, thirty days\' notice, and I do my best."\n\nHe shakes your hand for slightly too long and immediately posts a photo of it.\n\n*You have a manager. He is not good, but he is yours, and the contract is clean. Some doors open for people with managers.*`, choices: [{ t: 'What have you done', go: 'pub' }] },
  brad_signed_bad: { art: 'pub', who: 'brad', text: '"BOOM. Signed. We\'re a *family* now."\n\nBrad folds the contract into his jacket very quickly, like a man pocketing a found wallet.\n\n"I\'ll need your online banking login. For synergy. Don\'t worry about it. Don\'t even think about it. Thinking\'s *my* job now."\n\n*You have a manager. You may have missed something in the small print.*', choices: [{ t: 'It is probably fine', go: 'pub' }] },

  // ---- Drizzleton Studios -------------------------------------------
  studio: {
    art: 'studio', who: 'mike',
    text: (s, g) => (!s.flags.met_gaz
      ? 'Drizzleton Studios is a converted carpet warehouse between a trampoline park and a place that sells hot tubs. There is a bucket in the live room. Nobody mentions the bucket.\n\nA man in a beanie, with a soldering iron and a lot of rings, looks up.\n\n"Sarah\'s mate? Right. I\'m **Mike**. I don\'t need a producer, I need a runner. You make tea, you coil cables, you tell the drummer he sounds great. Do that right and maybe you touch a fader by Christmas."\n\n"Trial first. Tea round. Listen carefully, I\'m only saying it once."'
      : !s.flags.studio_hired ? '"Back for another go at the tea? Kettle\'s where you left it. So\'s my disappointment."'
      : s.flags.studio_access ? '"Alright, superstar. Key\'s under the hot tub brochure if you want the live room after hours."'
      : `"Morning. Kettle\'s on, cables are in a knot, and the singer\'s crying in the car park. Standard." *(Shifts worked: ${g.n('shifts')}/3 before Mike trusts you with a key.)*`),
    choices: (s, g) => [
      { t: 'Take the tea order', if: () => !s.flags.studio_hired, slots: 1, energy: 10, fx: () => g.flag('met_gaz'), go: 'tea1' },
      {
        t: '🧹 Work a shift  (2 time blocks, £70)', if: () => s.flags.studio_hired, slots: 2, energy: 30,
        fx: () => { g.add('cash', 70); g.xp('mixing', 14); g.count('shifts'); if (g.n('shifts') <= 6) g.add('cred', 1); },
        go: () => (g.n('shifts') === 1 ? 'shift_mc' : g.n('shifts') === 2 ? 'shift_chad' : g.n('shifts') === 3 ? 'shift_key' : 'shift_generic'),
      },
      { t: 'Chat to the woman doing the books', if: () => s.flags.studio_hired && g.n('shifts') >= 2, go: 'karen' },
      { t: 'Chat to MC Exposure', if: () => s.flags.met_mc && !s.doneJobs.includes('mc_exposure') && !s.jobs.some((j) => j.id === 'mc_exposure'), go: 'mc_offer' },
      { t: 'Leave', go: 'map' },
    ],
  },
  tea1: {
    art: 'studio', who: 'mike',
    text: '"Right. **Me:** builder\'s tea, two sugars, milk in FIRST. I know. I don\'t care."\n\n"**Delphine**, the singer: hot water and lemon, but take the lemon OUT before you bring it. She says the lemon *watches* her."\n\n"**Animal**, the drummer: anything at all, but in the BIG mug, and only half full. He\'ll spill it. He always spills it. Half full, it lands on the snare. Full, it lands on the desk."\n\n"Got it? Off you go."',
    choices: [{ t: 'Got it. Probably.', go: 'tea2' }],
  },
  tea2: {
    art: 'kitchenette',
    text: 'The studio kitchen. There is one teaspoon, chained to the wall. The kettle contains more limescale than water. A sign says PLEASE WASH YOUR MUG, and under it, in a different pen, *no*.\n\nWhile it boils you read the noticeboard: a bassist seeking a band, a band seeking "a bassist who is not Kevin", and a flyer for something called a Breathwork Rave.\n\nThe kettle clicks. Now, what did he say?',
    choices: [{ t: 'Make Mike\'s tea', go: 'tea_mike' }],
  },
  tea_mike: {
    art: 'kitchenette', text: '**Mike\'s tea:**',
    choices: [
      { t: 'Builder\'s, two sugars, milk in last like a normal person', go: 'tea_del' },
      { t: 'Builder\'s, two sugars, milk in first', fx: (s, g) => g.count('tea_ok'), go: 'tea_del' },
      { t: 'Builder\'s, no sugar, milk in first', go: 'tea_del' },
    ],
  },
  tea_del: {
    art: 'kitchenette', text: '**Delphine\'s:**',
    choices: [
      { t: 'Hot water with a nice slice of lemon floating in it', go: 'tea_animal' },
      { t: 'Lemon and ginger teabag, left in', go: 'tea_animal' },
      { t: 'Hot water, lemon dunked then removed', fx: (s, g) => g.count('tea_ok'), go: 'tea_animal' },
    ],
  },
  tea_animal: {
    art: 'kitchenette', text: '**Animal\'s:**',
    choices: [
      { t: 'Big mug, half full', fx: (s, g) => g.count('tea_ok'), go: 'tea_result' },
      { t: 'Big mug, filled generously to the brim', go: 'tea_result' },
      { t: 'Small mug, half full', go: 'tea_result' },
    ],
  },
  tea_result: {
    art: 'studio', who: 'mike',
    enter: (s, g) => {
      const ok = g.n('tea_ok'); s.counters.tea_ok = 0; s.ctx = { ok };
      if (ok === 3) { g.flag('studio_hired'); g.add('cred', 2); g.xp('schmooze', 6); goal(g, 'Work shifts at Drizzleton Studios. Build your name: commissions, gigs, good tracks.'); }
    },
    text: (s) => (s.ctx.ok === 3
      ? 'Mike sips. Delphine sips, lemon-free and unobserved. Animal knocks his over immediately. It lands on the snare.\n\n"...Huh." Mike looks at you properly for the first time. "Nobody gets Animal\'s right. Start Monday. **Seventy quid a shift.** Don\'t touch the bucket."'
      : s.ctx.ok === 2 ? 'It nearly works. Then somebody takes a sip of the wrong one and the room goes very quiet.\n\n"Close," says Mike. "Close gets you a job at a different studio. Come back next week and *listen* this time."'
      : 'Delphine has locked herself in the vocal booth because the lemon looked at her. Animal\'s tea is inside the mixing desk. Mike is drinking his with the expression of a man reviewing his life choices.\n\n"Come back next week," he says. "Bring a notebook."'),
    choices: [{ t: 'Right', go: 'studio' }],
  },
  shift_mc: {
    art: 'studio', who: 'mc',
    enter: (s, g) => g.flag('met_mc'),
    text: 'Your first shift. You coil forty cables. You learn that the big fader does not go above the red line "unless you\'re buying new speakers".\n\nIn the booth is a rapper called **MC Exposure**, who has been recording the same four bars for six hours.\n\n"Yo, tea guy. You make beats? Everyone says they make beats. I need a beat. I can\'t pay *money* money, but I\'ll pay you in something better." He spreads his hands. "**Exposure.**"',
    choices: [{ t: 'Of course he will', go: 'studio' }],
  },
  mc_offer: {
    art: 'studio', who: 'mc',
    text: '"So you in? One beat. Trap. I shout your name on the track and my nine thousand followers hear it. Half of them are real. That\'s a good ratio, you can ask anyone."\n\n*No cash. But hype is hard to come by in Drizzleton.*',
    choices: (s, g) => [
      { t: '"Fine. For the exposure."', fx: () => takeJob(s, g, 'mc_exposure'), go: 'studio' },
      { t: '"My landlord doesn\'t take exposure."', fx: () => g.add('soul', 1), go: 'studio' },
    ],
  },
  shift_chad: {
    art: 'studio', who: 'chad',
    enter: (s, g) => g.flag('met_chad'),
    text: 'A Range Rover the size of a chapel pulls into the car park. Out steps a man in a cravat who looks at Drizzleton Studios the way you would look at a verruca.\n\n"**Chad Wellington-Smythe.** Megalith Records. A-and-R." He does not shake hands; he sort of presents his. "I\'m here to hear a band. I\'m told they are *raw*. I do hope it washes off."\n\nHe notices you holding a mop. "And you are? No, don\'t tell me, I shan\'t retain it. If you are ever in London..." He hands you nothing. "...don\'t."',
    choices: [
      { t: 'Offer him a tea', go: 'shift_chad2' },
      { t: 'Mop pointedly near his shoes', fx: (s, g) => g.add('soul', 2), go: 'shift_chad2' },
    ],
  },
  shift_chad2: { art: 'studio', who: 'mike', text: 'Chad listens to the band for one verse, says "charming, like a car boot sale" and leaves.\n\nGaz watches the Range Rover go. "That man signed four acts off this desk. Dropped three before the album came out. The fourth owes him money for the rest of her life."\n\n"If you ever sit across a table from him: read *everything*."', choices: [{ t: 'Noted', go: 'studio' }] },
  shift_key: {
    art: 'studio', who: 'mike',
    enter: (s, g) => { g.flag('studio_access'); g.add('cred', 2); },
    text: 'End of your third shift. You have fixed a patch bay, talked a guitarist down from a ninth overdub and found out what is in the bucket (rain; the roof; do not go on the roof).\n\nGaz tosses you a key on a hot tub keyring.\n\n"Live room\'s free after ten most nights. Proper monitors. Proper desk. Don\'t eat in there."\n\n*Studio access: +3 to every beat you make while you are in Drizzleton.*',
    choices: [{ t: 'A key! To a studio!', go: 'studio' }],
  },
  shift_generic: {
    art: 'studio', who: 'mike',
    text: (s, g) => g.pick([
      'A long shift. A metal band records eleven takes of a song called "Wrath of the Ring Road". You learn where to put a microphone so the guitarist stops complaining. (Anywhere. Then tell him you moved it.)',
      'You spend the day editing a podcast for a man who says "um" every four seconds. You remove nine hundred "ums". The episode is now six minutes long.',
      'A folk duo break up mid-session, then get back together, then break up again during the playback. Mike bills them for all three.',
      'Animal has brought a second drum kit. Nobody asked him to. You mic all of it. Your mixing is definitely improving.',
    ]),
    choices: [{ t: 'Seventy quid is seventy quid', go: 'studio' }],
  },
  karen: {
    art: 'studio', who: 'karen',
    text: (s, g) => (g.has('lawyer_card')
      ? '"Still solvent? Good. Keep your receipts. All of them. I mean it. Even that one."'
      : '"Karen. Accounts. I do Mike\'s books, which is like doing a jigsaw someone has eaten."\n\nShe peers at you over her glasses.\n\n"You\'re new. You\'ll be offered a contract soon, they always are. When it happens, the trick is this: they hide the bad clause next to a boring one, so you nod off before you reach it."\n\nShe hands you a card. "Wave that at them. It makes them nervous."\n\n*With Karen\'s card, two of the traps in any contract will be marked for you.*'),
    choices: [{ t: 'Thank her', fx: (s, g) => { if (!g.has('lawyer_card')) { g.give('lawyer_card'); g.xp('schmooze', 5); } }, go: 'studio' }],
  },
};

// Act 2 dark-side extras on the laptop.
export function laptopExtras(s, g) {
  return [
    { t: '🚀 Ad: "StreamBoost Pro: 10,000 REAL* plays, £80"', if: () => s.week >= 4 && g.n('fake') < 3, go: 'streamboost' },
  ];
}

export const act1Extra = {
  streamboost: {
    art: 'laptop',
    text: (s, g) => `**StreamBoost Pro™.** *"Are you tired of being talented but invisible? Our network of 100% REAL* listeners will play your track 10,000 times while you sleep!"*\n\n*\\*Listeners may be located in a warehouse. Listeners may be phones.*\n\nLabels do ask about your numbers. Everybody does it. Probably. ${g.n('fake') ? 'You have done this before, and the more you do it, the more obvious it looks.' : ''}`,
    choices: (s, g) => [
      { t: 'Buy the plays  (£80, +14 hype)', cash: 80, fx: () => { g.add('hype', 14); g.add('soul', -5); g.count('fake'); g.later(5, 'ev_streams'); }, go: 'streamboost_done' },
      { t: 'Close the tab', fx: () => { if (!s.flags.resisted_fake) { g.flag('resisted_fake'); g.add('soul', 2); } }, go: 'laptop' },
    ],
  },
  streamboost_done: { art: 'laptop', text: 'You enter your card details on a website with a padlock icon that is, on closer inspection, a JPEG of a padlock.\n\nBy morning your track has ten thousand new plays, all from a town in a country you have never been to, all at 3:14am, all for exactly thirty-one seconds.\n\nIt looks incredible. As long as nobody looks.', choices: [{ t: 'Nobody will look', go: 'laptop' }] },
};

// The ghost job lives here because it is story, not board.
export const act1Jobs = {
  ghost_ego: {
    title: 'Ghost track for DJ Ego-Maniac', client: 'ego', genre: 'house', pay: 125, weeks: 4, pass: 55, cred: 0,
    lines: ['"House. Big. Obvious. It should sound like me walking into a room."', '*Your name will not be on this.*'],
    great: 'He listens with his eyes closed, nodding, already practising how he will describe making it.\n\n"Yeah. That\'s me. That\'s *so* me. I really found something in the studio that day." He hands over the rest. "We never met."',
    ok: '"It\'ll do. I\'ll say the mix was a creative choice." He hands over the rest of the cash without looking at you.',
    bad: '"This doesn\'t sound like me. I sound *better* than this. Do it again, ghost."',
    fired: '"Forget it. I\'ll get a kid off the internet to do it for thirty quid. Keep the deposit. You\'ll need it."',
    onDone: (s, g) => { g.add('soul', -8); g.count('ghost'); g.later(6, 'ev_ego_hit'); },
  },
};

// Brad's bad contract quietly drains you every week until you deal with it.
addWeekHook((s, g) => {
  if (s.flags.brad_bad && !s.flags.brad_fired && s.cash > 40) g.add('cash', -Math.round(s.cash * 0.12));
});
