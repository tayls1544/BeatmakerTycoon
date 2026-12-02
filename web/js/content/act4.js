// Acts 4 and 5: Berlin, Ibiza, Los Angeles, then awards night and the endings.

import { takeJob, addLocations, addWeekHook, beatMini, saveTrack } from './core.js';
import { gigPay } from './act3.js';

addLocations(
  { id: 'ber_door', city: 'berlin', icon: '🚪', name: 'Bergwerk' },
  { id: 'ber_spati', city: 'berlin', icon: '🏪', name: 'Späti (corner shop)' },
  { id: 'ibz_amnesiac', city: 'ibiza', icon: '🌴', name: 'Amnesiac' },
  { id: 'ibz_villa', city: 'ibiza', icon: '🔮', name: 'Crystal\'s Sound Sanctuary' },
  { id: 'ibz_yacht', city: 'ibiza', icon: '🛥️', name: 'A very large yacht', if: (s) => s.hype >= 40 },
  { id: 'la_studio', city: 'la', icon: '🌇', name: 'Sunset Sounds-Like Studios' },
);

const goal = (g, t) => g.flag('goal', t);
const thisWeek = (s, k) => s.flags[k] === s.week;
export const wins = (s) => ['win_berlin', 'win_ibiza', 'win_la', 'win_lars'].filter((k) => s.flags[k]).length;
const DEADLINE = 52;
const LABEL = (s) => s.flags.signed === 'major' || s.flags.signed === 'indie';

function win(s, g, key) {
  g.flag(key);
  if (wins(s) >= 2 && !s.flags.nominated) g.enqueue('ev_nominated');
}

export const act4Scenes = {
  // ---- Berlin --------------------------------------------------------
  ber_spati: {
    art: 'spati',
    text: 'A Späti: a corner shop that never closes, selling beer, crisps and a fizzy tea drink that tastes like a battery.\n\nThe owner is doing a crossword and listening to techno at conversation volume.\n\n"Bergwerk? Ja. Sven is on the door. He turned away a prince once. A real prince. The prince said thank you."',
    choices: (s, g) => [
      { t: '🧃 Klub-Mate  (£3, +20 energy, once a week)', cash: 3, need: () => (thisWeek(s, 'mate_week') ? 'More than one a week and you can hear colours' : null), fx: () => { g.add('energy', 20); g.flag('mate_week', s.week); }, go: 'ber_spati' },
      { t: '👕 Plain black T-shirt  (£15)', if: () => !g.has('black_tee'), cash: 15, fx: () => g.give('black_tee'), go: 'ber_spati' },
      { t: '👂 Earplugs  (£20)', if: () => !g.has('earplugs'), cash: 20, fx: () => g.give('earplugs'), go: 'ber_spati' },
      { t: '"How do I get past Sven?"', fx: () => g.flag('sven_tip'), go: 'ber_spati_tip' },
      { t: 'Leave', go: 'map' },
    ],
  },
  ber_spati_tip: { art: 'spati', text: 'He puts the pen down.\n\n"Three things. **Black.** Only black. A logo is a cry for help."\n\n"He will ask who you came for. Do not say *techno*. Everybody says techno. Say a *name*. Tonight, and every night since 1998, it is **Helga Hertz**."\n\n"Then he will look at you. A long time. Do not smile. Do not talk. Do not look at your phone. **Look back, and be nothing.** Sven respects nothing."', choices: [{ t: 'Be nothing. Got it.', go: 'ber_spati' }] },
  ber_door: {
    art: 'berg_door',
    enter: (s) => (s.flags.berg_in ? 'berg_inside' : null),
    text: 'Bergwerk. A former power station the colour of a headache. The queue goes round the corner, past a canal and, by the look of it, into last week.\n\nAt the front stands **Sven**. He has turned away celebrities, billionaires and, once, the DJ.\n\nThe queue takes most of a night. He will decide in four seconds.',
    choices: [
      { t: 'Join the queue', slots: 1, energy: 10, go: 'sven1' },
      { t: 'Not tonight', go: 'map' },
    ],
  },
  sven1: {
    art: 'berg_door', who: 'sven',
    enter: (s, g) => (g.has('black_tee') ? null : 'sven_fail_clothes'),
    text: 'Four hours later you reach the front. Sven looks you up and down. Black T-shirt. No logo. No joy.\n\nHe gives no sign of approval. But he gives no sign of anything, so this may be approval.\n\n"Who are you here to see?"',
    choices: [
      { t: '"Whoever\'s on! I just love techno!"', go: 'sven_fail' },
      { t: '"Helga Hertz."', go: 'sven2' },
      { t: '"My friends are already inside."', go: 'sven_fail' },
      { t: '"Is DJ Ego-Maniac playing?"', go: 'sven_fail' },
    ],
  },
  sven2: {
    art: 'berg_door', who: 'sven',
    text: 'Sven says nothing.\n\nHe looks at you.\n\nHe continues to look at you. Ten seconds. Twenty. A bird lands on his shoulder and thinks better of it.',
    choices: [
      { t: 'Smile politely', go: 'sven_fail' },
      { t: 'Check your phone', go: 'sven_fail' },
      { t: 'Look back. Be nothing.', fx: (s, g) => { g.flag('berg_in'); g.add('cred', 4); }, go: 'sven_pass' },
      { t: '"Big fan of your door work."', go: 'sven_fail' },
    ],
  },
  sven_fail_clothes: { art: 'berg_door', who: 'sven', text: 'Four hours later you reach the front. Sven looks at your top.\n\nIt has a colour on it.\n\n"Heute nicht," says Sven. *Not today.* He does not say it unkindly. He says it the way a mountain says no.\n\n*(Wear plain black. The Späti sells it.)*', choices: [{ t: 'The walk of shame, past the whole queue', go: 'map' }] },
  sven_fail: { art: 'berg_door', who: 'sven', text: 'Something behind Sven\'s eyes closes, like a shop.\n\n"Heute nicht."\n\nThe couple behind you, who have flown in from Melbourne, look at you with pity and then get turned away as well.\n\n*(The man in the Späti knows how the door works.)*', choices: [{ t: 'Back to the hostel', go: 'map' }] },
  sven_pass: { art: 'berg_door', who: 'sven', text: 'Thirty seconds. Forty. You think about nothing. You become a grey wall. You *are* a former power station.\n\nSven moves his head two degrees to the left.\n\nIt is the single greatest moment of acceptance in your life. A man puts a sticker over your phone camera. The door opens, and the sound comes out and hits you like weather.', choices: [{ t: 'Go in', go: 'berg_inside' }] },
  berg_inside: {
    art: 'berg_in',
    text: (s) => (s.flags.win_berlin
      ? 'Bergwerk. The kick drum has not stopped since you were last here. It is possible it has never stopped. Sven nodded at you on the way in, and the queue gasped.'
      : 'Inside, it is dark, vast and exactly as loud as the inside of a kick drum. Two thousand people in black are dancing as if it were a job they take seriously.\n\nIn the booth, small and motionless, white hair, sunglasses: **Helga Hertz**. She has played the same eleven-hour set, differently, every Sunday for twenty-five years.'),
    choices: (s, g) => [
      { t: 'Wait by the booth until she finishes', if: () => !s.flags.win_berlin, slots: 1, energy: 15, go: () => (g.has('earplugs') ? 'helga' : 'helga_deaf') },
      {
        t: '🎧 Play the closing set  (night)', if: () => s.flags.win_berlin, slots: 1, energy: 30,
        need: () => (thisWeek(s, 'gig_week') ? 'You have already played this week' : null),
        mini: () => ({
          type: 'gig', venue: 'Bergwerk, main floor', rounds: 8, hard: 2, peak: 5, crowd0: 40, level: g.lvl('djing'), tracks: s.tracks, events: ['cdj', 'usb'],
          intro: 'Sunday, 4am. Two thousand people who can smell fear. Nobody here will tell you what they want. You have to feel it.',
          done: (r) => { g.flag('gig_week', s.week); g.count('gigs'); g.xp('djing', 18); g.add('cred', r.score >= 70 ? 6 : 1); g.add('hype', r.score >= 70 ? 4 : 0); s.ctx = { gig: r, pay: gigPay(s, g, r.score >= 40 ? 450 : 200) }; return 'berg_gig_result'; },
        }),
      },
      { t: 'Leave (it is daylight; you were not ready for daylight)', go: 'map' },
    ],
  },
  berg_gig_result: { art: 'berg_in', text: (s) => `${s.ctx.gig.score >= 70 ? 'You play until the sun comes through the high windows. Nobody cheers. In Bergwerk, nobody cheers. But at the end, two thousand people raise one hand each, in silence, and that is worth more than any cheer you have ever had.' : 'They do not boo. They simply continue dancing, slightly *at* you rather than with you. It is the most polite humiliation of your career.'}\n\n**Crowd: ${s.ctx.gig.score}/100**  ·  You take home **£${s.ctx.pay}**.`, choices: [{ t: 'Into the daylight', go: 'map' }] },
  helga_deaf: { art: 'berg_in', who: 'helga', enter: (s, g) => g.add('energy', -15), text: 'Six hours later Helga Hertz steps out of the booth. She looks at you. She says something.\n\nYou hear: *EEEEEEEEEEEEEEEEEEEE.*\n\nYou have stood beside the main speaker for six hours without earplugs. Her lips are moving. It could be a job offer. It could be directions to the toilets. You will never know.\n\nShe shrugs and leaves.\n\n*(Buy earplugs. The Späti or Scamden Market sell them.)*', choices: [{ t: 'WHAT?', go: 'map' }] },
  helga: {
    art: 'berg_in', who: 'helga',
    enter: (s) => { const t = s.tracks.filter((x) => x.genre === 'techno').sort((a, b) => b.score - a.score)[0]; s.ctx = { techno: t ? t.score : 0 }; },
    text: (s) => `Six hours later Helga Hertz steps out of the booth. She takes out one earplug. You take out one of yours. This is how professionals say hello.\n\n"You are the one from the record. Klaus's town." Her voice is very quiet. Everyone leans in when Helga speaks; it is why she is still powerful.\n\n"Play me your techno. Not the best thing you have. The *techno*."${s.ctx.techno ? '' : '\n\n*You have no techno in your crate. Go and make some.*'}`,
    choices: (s, g) => [
      { t: '💾 Play her your techno', if: () => s.ctx.techno > 0, go: () => (s.ctx.techno >= 75 ? 'helga_yes' : 'helga_no') },
      { t: 'Promise to come back with techno', go: 'berg_inside' },
    ],
  },
  helga_no: { art: 'berg_in', who: 'helga', text: (s) => `She listens on one side of a pair of headphones, perfectly still.\n\n"There is a person in this track who wants to be liked." She hands the headphones back. "Remove them."\n\n*(She wants techno scoring 75+. Your best techno is ${s.ctx.techno}.)*`, choices: [{ t: 'Remove the person', go: 'berg_inside' }] },
  helga_yes: {
    art: 'berg_in', who: 'helga',
    text: 'She listens to all of it. At one point her foot moves. People nearby notice and are visibly shaken.\n\n"Good. Now we make one together. My studio is behind the cloakroom. I have **rules**."\n\nShe holds up fingers.\n\n"Kick, every beat. Bass, before each kick. And that is *all*. No clap. No synth. And *no hats*. Hats are decoration."\n\nA pause. Something almost like a smile.\n\n"One clap. On the very last step. It is my only joke."',
    choices: (s, g) => [
      {
        t: '🎛️ Make a record with Helga Hertz', slots: 1, energy: 25,
        mini: () => beatMini(s, g, {
          genre: 'techno', title: 'Hertz & You', client: 'helga', explicit: true, bonus: 4,
          rules: { kick: { req: [0, 4, 8, 12] }, snare: { req: [15] }, hat: { none: true }, bass: { req: [3, 7, 11, 15] }, stab: { none: true } },
          lines: ['Helga\'s rules:', '• Kick on 1, 5, 9, 13.', '• Bass on the step before each kick: 4, 8, 12, 16.', '• NO hats. NO synth.', '• Exactly one clap, on step 16. "My only joke."'],
          done: (r) => { g.xp('production', 20); s.ctx = { result: r }; if (r.score >= 80) { saveTrack(s, g, 'techno', r); g.add('cred', 12); g.add('hype', 6); g.add('soul', 5); win(s, g, 'win_berlin'); return 'helga_win'; } return 'helga_retry'; },
        }),
      },
      { t: 'Not yet', go: 'berg_inside' },
    ],
  },
  helga_retry: { art: 'berg_in', who: 'helga', text: (s) => `Helga listens. She removes one thing from the mix with a single finger, then puts it back.\n\n"No. You decorated it." She is not angry. Helga has never been angry; anger is a melody.\n\n"Again, when you are ready. I will be here. I am always here."\n\n**Score: ${s.ctx.result.score}/100** (she wants 80)`, choices: [{ t: 'Again', go: 'helga_yes' }, { t: 'Later', go: 'berg_inside' }] },
  helga_win: { art: 'berg_in', who: 'helga', text: (s) => `Helga plays it back once, on the big system, to an empty club at noon.\n\nKick. Rumble. Kick. Rumble. And at the very end of the bar, one single, stupid, perfect clap.\n\nHelga Hertz laughs. It is a short dry sound, like a book closing. The cloakroom attendant drops a coat.\n\n"This we press. Two hundred copies. No name on the label, only a number. Everyone will know anyway."\n\n**Score: ${s.ctx.result.score}/100.** *You made a record with Helga Hertz. In certain circles you are now untouchable. You can also play Bergwerk whenever you like.*`, choices: [{ t: 'Walk out past Sven. He nods.', go: '@next' }] },

  // ---- Ibiza ---------------------------------------------------------
  ibz_amnesiac: {
    art: 'amnesiac', who: 'paco',
    text: (s, g) => (s.flags.win_ibiza
      ? '"My resident!" Señor Paco embraces you like a man hugging a profitable asset. "Every week, the terrace is yours. The people, they ask for you by name. Or by a name. It is close to yours."'
      : `Amnesiac. An open-air terrace, a thousand people, a sunrise that the club has somehow trademarked.\n\n**Señor Paco** has owned it since the sixties. He wears white linen and has never been seen to sweat.\n\n"So. The English producer. Everybody wants my terrace. I give you one night. You make them stay until the sun, you are my resident. You lose them..." He looks toward the airport.${g.lvl('djing') < 4 ? `\n\n*(Paco will not book anyone below DJing level 4. You are level ${g.lvl('djing')}. Play more gigs.)*` : ''}`),
    choices: (s, g) => [
      {
        t: s.flags.win_ibiza ? '🎧 Play your residency  (night)' : '🎧 Play the trial night', slots: 1, energy: 30,
        need: () => (g.lvl('djing') < 4 ? 'Your DJing is not up to it' : thisWeek(s, 'gig_week') ? 'You have already played this week' : null),
        mini: () => ({
          type: 'gig', venue: 'Amnesiac, the terrace', rounds: 8, hard: 2, peak: 5, crowd0: 30, level: g.lvl('djing'), tracks: s.tracks, events: ['cdj', 'fire', 'phone'],
          intro: 'Three in the morning. A thousand people from forty countries, all of whom have been awake since Tuesday. Keep them until the sun comes up.',
          done: (r) => {
            g.flag('gig_week', s.week); g.count('gigs'); g.xp('djing', 18);
            const first = !s.flags.win_ibiza && r.score >= 70;
            s.ctx = { gig: r, first, pay: gigPay(s, g, first ? 1500 : r.score >= 50 ? 400 : 150) };
            if (first) { g.add('hype', 15); g.add('cred', 5); win(s, g, 'win_ibiza'); } else g.add('hype', r.score >= 60 ? 4 : 0);
            return 'ibz_gig_result';
          },
        }),
      },
      { t: 'Leave', go: 'map' },
    ],
  },
  ibz_gig_result: {
    art: 'amnesiac', who: 'paco',
    text: (s) => `${s.ctx.first ? 'The sun comes up over the terrace on the last record and a thousand people scream at it as if you personally had arranged it.\n\nSeñor Paco appears at your elbow, dry as paper. "The sun, she came for you. You are my resident. **Fifteen hundred** tonight, and every week you want it."\n\n*You have a residency at Amnesiac.*'
      : s.ctx.gig.score >= 50 ? '"Good," says Paco. "Not *the sun*. But good." He pays you in cash from a linen pocket.' + (s.flags.win_ibiza ? '' : ' "Come again. Make them stay."')
      : 'By five the terrace is half empty. Paco watches the taxis leaving. "The island," he says gently, "is not for everyone."'}\n\n**Crowd: ${s.ctx.gig.score}/100**  ·  You take home **£${s.ctx.pay}**.`,
    choices: [{ t: 'A stranger says there is a villa party', go: 'ibz_after' }, { t: 'Bed. Actual bed.', go: () => '@next' }],
  },
  ibz_after: {
    art: 'villa',
    text: 'The villa belongs to someone\'s friend\'s investor. There is an infinity pool, a DJ nobody is listening to and a man in a kaftan explaining a business idea to a lizard.\n\nEveryone important on the island is here. It is 8am. Somebody hands you something in a coconut.',
    choices: (s, g) => [
      { t: 'One coconut. Meet people. Leave.', fx: () => { g.xp('schmooze', 10); g.add('hype', 2); g.add('energy', -10); }, go: '@next' },
      { t: 'Stay for the boat', fx: () => { g.xp('schmooze', 20); g.add('hype', 6); g.add('soul', -5); g.flag('hungover'); g.add('energy', -30); }, go: 'ibz_boat' },
      { t: 'Hand back the coconut', fx: () => g.add('soul', 3), go: '@next' },
    ],
  },
  ibz_boat: { art: 'yacht', text: 'You wake up on a pedalo.\n\nIt is Thursday. You do not know which Thursday. You are wearing someone else\'s kaftan and there is a phone number written on your arm with the word "PUBLISHING??".\n\nIn your pocket is a receipt for a one-eighth share in a jet ski. The other seven-eighths belong to a man called Brad.\n\n*Hungover: you will recover much less energy this week.*', choices: [{ t: 'Pedal for shore', go: '@next' }] },
  ibz_villa: {
    art: 'villa', who: 'crystal',
    text: '"Namaste, creator. I *knew* you would come. Well. My booking system knew."\n\nCrystal Moonbeam has left the Drizzleton scout hut far behind. She now runs a Sound Sanctuary in the hills, where burnt-out DJs lie on the floor while she hits a gong at them.\n\n"Your aura is the colour of an unpaid invoice. Sixty pounds. I take card."',
    choices: (s, g) => [
      { t: '🔮 A full sound bath  (£60, takes a day: full energy, cools burnout, +soul)', cash: 60, slots: 1, need: () => (thisWeek(s, 'bath_week') ? 'One a week. "The gong needs to rest."' : null), fx: () => { g.add('energy', 100); if (s.burnout > 0) s.burnout -= 1; g.add('soul', 5); g.flag('bath_week', s.week); }, go: 'ibz_bath' },
      { t: 'Leave, aura unimproved', go: 'map' },
    ],
  },
  ibz_bath: { art: 'villa', who: 'crystal', text: 'You lie on a mat. Crystal hits a gong the size of a satellite dish.\n\nYou go in sceptical. Ninety minutes later you wake up having dribbled on the mat, feeling better than you have felt since you were about eleven.\n\n"That\'ll be the gong," says Crystal. "Or the lying down. People forget about lying down."', choices: [{ t: 'Float out', go: 'map' }] },
  ibz_yacht: {
    art: 'yacht', who: 'lars',
    enter: (s) => (s.flags.lars_done ? 'lars_after' : null),
    text: 'The yacht is called *DROP IT LIKE IT\'S YACHT*. It has a helipad, a smaller yacht inside it, and on the top deck, in a white suit, the most famous DJ in the world.\n\n"Hey! You\'re the new one. I\'m **Lars**." Lars van der Drop shakes your hand with both of his. He has eleven million followers and the eyes of a man who has not been alone in a room since 2014.\n\n"I\'ll be straight with you. I haven\'t opened a laptop in ten years. I have *people*. I need a track for the summer. You make it, I play it to two hundred thousand people. **Four thousand pounds.** Your name appears nowhere."',
    choices: (s, g) => [
      { t: '"Four grand. Deal."  (ghost job)', fx: () => { g.flag('lars_done'); takeJob(s, g, 'ghost_lars'); g.add('cash', 1000); g.add('soul', -5); }, go: 'lars_ghost' },
      { t: '"Put my name next to yours, or no."  (Cred 55, Schmoozing 5)', need: () => (s.cred < 55 ? 'You do not have the standing to ask. Yet.' : g.lvl('schmooze') < 5 ? 'You cannot quite find the nerve' : null), fx: () => { g.flag('lars_done'); takeJob(s, g, 'collab_lars'); g.add('soul', 4); }, go: 'lars_collab' },
      { t: '"No thanks."', fx: () => { g.add('soul', 4); }, go: 'map' },
    ],
  },
  lars_ghost: { art: 'yacht', who: 'lars', text: '"Beautiful. A thousand now, the rest when I have it." A man in a headset materialises and hands you an NDA the thickness of a paperback.\n\n"You\'re one of my people now," says Lars warmly. He already cannot remember your name.\n\n*New commission: a ghost-produced track for Lars van der Drop.*', choices: [{ t: 'Sign the NDA', go: 'map' }] },
  lars_collab: { art: 'yacht', who: 'lars', text: 'Lars stops smiling. For a second you see the person underneath: tired, about forty, quite lonely.\n\n"Nobody\'s asked me that in years. They just take the money." He looks at the sea.\n\n"You know what? Yes. *Lars van der Drop and you.* My people will hate it." He seems delighted. "Make it good. Make it so I can stand next to it."\n\n*New commission: a real collaboration, with your name on it.*', choices: [{ t: 'Shake on it', go: 'map' }] },
  lars_after: { art: 'yacht', who: 'lars', text: (s) => (s.flags.win_lars ? '"My collaborator!" Lars hugs you. "I told a journalist I *learned* something. They thought I was having a breakdown."' : '"Hey... you!" Lars points at you with both hands, searching for a name that is not there. "My guy! One of my guys!"'), choices: [{ t: 'Leave', go: 'map' }] },

  // ---- Los Angeles ---------------------------------------------------
  la_studio: {
    art: 'la_studio',
    enter: (s) => (s.flags.la_done ? 'la_after' : null),
    text: (s) => (s.hype < 45 && !LABEL(s)
      ? `Sunset Sounds-Like Studios. Gold records on every wall and a receptionist who is, she tells you, also an actor, a model and a doula.\n\n"KAYLA K? Are you on the list? I don't have you on the list. I have a *list* of people who aren't on the list, and you're not on that either."\n\n*(You need to be signed to a label, or have Hype of 45+. You have ${s.hype}.)*`
      : 'Sunset Sounds-Like Studios. Gold records on every wall. Through the glass, surrounded by nine assistants and a small dog in a hoodie, is **KAYLA K**: forty million monthly listeners, and no vowels wasted.\n\nHer manager, a man with very white teeth, steers you in.\n\n"She\'s in her *radio era*. She wants a banger. Big, obvious, expensive. You have the room for the afternoon."'),
    choices: (s, g) => [
      {
        t: '🎛️ Make KAYLA K a pop banger', if: () => s.hype >= 45 || LABEL(s), slots: 1, energy: 25,
        mini: () => beatMini(s, g, { genre: 'pop', title: 'KAYLA K: radio era', client: 'kayleigh', bonus: 3, lines: ['"Like, a banger? But make it *me*."', 'Radio EDM. The Whoop is expected.'], done: (r) => { g.xp('production', 16); s.ctx = { result: r }; return r.score >= 68 ? 'la_switch' : 'la_fail'; } }),
      },
      { t: 'Leave', go: 'map' },
    ],
  },
  la_fail: { art: 'la_studio', who: 'kayleigh', text: (s) => `KAYLA K listens for a verse, looking at her phone.\n\n"It's giving... *elevator*." Nine assistants nod. The dog nods.\n\n"Can you come back when it's good? Love you. Who is this?"\n\n**Score: ${s.ctx.result.score}/100** (she wants 68). *You can try again another day.*`, choices: [{ t: 'Back to the motel', go: 'map' }] },
  la_switch: {
    art: 'la_studio', who: 'kayleigh',
    text: (s) => `KAYLA K listens. She puts her phone *down*. Nine assistants gasp.\n\n"Oh my god. I love it. It's perfect." **(${s.ctx.result.score}/100)**\n\nA pause.\n\n"So I've actually just decided I'm in my **drum & bass era**? As of now. So can you make it that. Same song, but, like, fast and British. You have until my nail appointment."\n\nHer manager shrugs with his whole body. This is, apparently, normal.`,
    choices: (s, g) => [
      {
        t: '🎛️ Fine. Drum & bass. Now.', energy: 20,
        mini: () => beatMini(s, g, { genre: 'dnb', title: 'KAYLA K: drum & bass era', client: 'kayleigh', bonus: 3, lines: ['"Fast and British. Like a car chase with tea."', 'Drum & Bass.'], done: (r) => { g.xp('production', 16); s.ctx = { result: r }; g.flag('know_dnb'); return r.score >= 66 ? 'la_contract' : 'la_fail2'; } }),
      },
    ],
  },
  la_fail2: { art: 'la_studio', who: 'kayleigh', text: (s) => `"Hm." KAYLA K tilts her head. "It's not *fast and British*. It's kind of medium and Canadian."\n\nShe leaves for her nail appointment. The manager pats your shoulder. "She liked the first one. Come back, we'll go again."\n\n**Score: ${s.ctx.result.score}/100** (she wants 66).`, choices: [{ t: 'Back to the motel', go: 'map' }] },
  la_contract: {
    art: 'la_studio', who: 'kayleigh',
    text: (s) => `"YES. That's the era." KAYLA K films eleven seconds of herself dancing to it and posts it before you have even saved the project. It has a million views by the time you have found your coat. **(${s.ctx.result.score}/100)**\n\nThe manager with the teeth produces a document.\n\n"Standard producer agreement. Super standard. We just need it signed before she changes eras again, which could be any minute."`,
    choices: (s, g) => [
      {
        t: '📜 Read it',
        mini: () => ({
          type: 'contract', title: 'Producer Agreement', party: 'K Holdings LLC (f/s/o KAYLA K)',
          hints: g.has('lawyer_card') ? 2 : 0,
          clauses: [
            { id: 'fee', text: 'The Producer shall be paid a fee of $4,000 on delivery of the master.' },
            { id: 'wfh', trap: true, text: 'The work is a "work made for hire". The Producer waives all credit, authorship and royalties, and agrees never to say they made it.', why: 'No credit, no royalties, no name. You would be a ghost.' },
            { id: 'points', text: 'The Producer shall receive 3 points (3%) on the record.', why: 'Standard producer points. Keep these.' },
            { id: 'credit', text: 'The Producer shall be credited as "Produced by" wherever credits appear.', why: 'This is the whole reason you came.' },
            { id: 'content', trap: true, text: 'The Producer shall appear, unpaid and whenever required, in the Artist\'s social media content, in perpetuity.', why: 'You would be dancing in the background of her videos until you die.' },
            { id: 'recoup', trap: true, text: 'The Producer\'s fee shall be recoupable from the Producer\'s own royalties at 200%.', why: 'You would be paying yourself back, twice.' },
            { id: 'deliver', text: 'The Producer shall deliver stems within seven days.' },
          ],
          done: (r) => {
            g.flag('la_done'); g.xp('schmooze', 10); s.ctx = { c: r };
            if (!r.signed) { g.add('soul', 5); g.add('cred', 3); return 'la_walk'; }
            if (r.wrong >= 2) return 'la_huff';
            if (r.missed.includes('wfh')) { g.add('cash', 3000); g.count('ghost'); g.add('soul', -10); return 'la_ghosted'; }
            g.add('cash', r.missed.includes('recoup') ? 1000 : 3000); g.add('hype', 20); g.add('cred', 5);
            if (r.missed.includes('content')) { g.add('soul', -6); g.flag('kayla_content'); }
            win(s, g, 'win_la');
            return 'la_win';
          },
        }),
      },
    ],
  },
  la_walk: { art: 'la_studio', text: 'You put the pen down. The manager\'s smile does not change, but the temperature of the room does.\n\n"Sure. Totally. We respect that."\n\nBy the time you reach the car park, a nineteen-year-old in a bucket hat is being led into the studio to "finish" your track.\n\nYou lost the credit. But word gets round, in this town, about people who do not sign rubbish. It is a short list and you are on it.', choices: [{ t: 'Drive into the sunset, technically', go: '@next' }] },
  la_huff: { art: 'la_studio', text: '"You struck the *fee*? You struck the *credit*?" The manager looks at the page as if it has been sneezed on.\n\n"I\'m sensing you\'re not a contracts person. We\'ll get someone else to finish it. Validate your parking on the way out."', choices: [{ t: 'That went badly', go: '@next' }] },
  la_ghosted: { art: 'la_studio', text: 'You sign. The manager\'s teeth get wider.\n\nThe record comes out. It is everywhere. It is in a film trailer. Under "Produced by" it says **KAYLA K**.\n\nYou made the biggest song of the summer and you are contractually forbidden from saying so. You got three thousand pounds.\n\n*The "work for hire" clause. You are a ghost, again.*', choices: [{ t: 'Hum it in the supermarket, anonymously', go: '@next' }] },
  la_win: { art: 'la_studio', who: 'kayleigh', text: (s) => `The record comes out on a Friday. By Saturday it is everywhere: radios, shops, a film trailer, a video of a dog on a skateboard.\n\nAnd under the title, in small grey letters that you screenshot four hundred times: **Produced by ${s.name}**.\n\nKAYLA K sends you a voice note. "Babe. We ATE." She has already moved on to her *folk era*.${s.flags.kayla_content ? '\n\nYou are also, per the contract, now required to dance in the background of her videos. For ever. You are surprisingly good at it.' : ''}\n\n*A hit record with your name on it.*`, choices: [{ t: 'Call your mum', go: '@next' }] },
  la_after: { art: 'la_studio', text: 'The receptionist-actor-model-doula looks up. "KAYLA\'s in her *Gregorian chant* era now. She\'s recording in a monastery. Do you chant?"', choices: [{ t: 'You do not chant', go: 'map' }] },

  // ---- nomination and the clock --------------------------------------
  ev_nominated: {
    art: 'laptop', title: 'ACT 5: AWARDS NIGHT',
    enter: (s, g) => { g.flag('nominated'); s.act = 5; goal(g, 'Go to London. The Golden Kick Drum Awards are waiting (it is on the map).'); },
    text: 'An email. Gold border. Embossed, somehow, despite being an email.\n\n*"The Academy of Recorded Thumping is delighted to inform you that you have been nominated for* ***Breakthrough Producer of the Year*** *at the Golden Kick Drum Awards."*\n\n*"Black tie. No plus-ones. No DrizzleCoin."*\n\nYou read it eleven times. Then you ring your mum. She already knows. Mrs Henderson told her. Nobody knows how Mrs Henderson found out.',
    choices: [{ t: 'Find a suit', go: '@next' }],
  },
  ev_clock: { art: 'kitchen', who: 'mum', text: (s) => `Your mum rings. "I'm not nagging. But the Golden Kick Drum nominations close in **${DEADLINE - s.week} weeks**, I saw it on the telly. And your cousin Dean's been made *Regional* Team Leader."\n\n"I just think it'd be nice to have something to tell Jean."`, choices: [{ t: 'No pressure, then', go: '@next' }] },
  ev_deadline: {
    art: 'laptop',
    text: 'The Golden Kick Drum nominations are announced.\n\nYou scroll the list. You scroll it again, slower. You search the page for your name.\n\nNot this year.',
    choices: [{ t: 'Close the laptop', go: (s) => (s.flags.released ? 'end_working' : 'end_bedroom') }],
  },

  // ---- awards night --------------------------------------------------
  awards_carpet: {
    art: 'carpet',
    text: 'The red carpet. Four hundred cameras, none of which know who you are. A presenter with a microphone the size of a marrow lunges at you.\n\n"And here\'s... someone! Tell us, who are you *wearing*?"',
    choices: (s, g) => [
      { t: '"Cash Regrettors. It\'s vintage."', fx: () => { g.add('hype', 3); g.add('soul', 2); }, go: 'awards_backstage' },
      { t: '"My mum ironed it."', fx: () => g.add('soul', 4), go: 'awards_backstage' },
      { t: '"I\'d like to talk about streaming royalties."', fx: () => { g.add('cred', 3); g.add('hype', -2); }, go: 'awards_backstage' },
    ],
  },
  awards_backstage: {
    art: 'awards',
    text: (s, g) => {
      const bits = ['Backstage. Everyone you have met on the way up is here, holding a tiny burger.'];
      if (g.n('ghost') > 0 && s.doneJobs.includes('ghost_ego')) bits.push('**DJ Ego-Maniac** is nominated for Best Newcomer, for the track you made him. He walks straight past you. He is wearing two pairs of sunglasses.');
      if (s.flags.signed === 'major') bits.push(`**Chad** raises a glass from across the room. "Our asset! Do smile. It's in the contract."`);
      if (s.flags.signed === 'indie') bits.push('**Priya** has brought Biscuit in a handbag. The dog is wearing a bow tie and has already bitten an A&R.');
      if (s.flags.win_berlin) bits.push('**Helga Hertz** is standing motionless by the fire exit. She nods at you. Three journalists write this down.');
      if (s.flags.met_sarah) bits.push('**Sarah** grabs your arm. "Whatever happens: you finished things. That\'s all this ever was."');
      bits.push(s.flags.mum_blessing ? 'And in row Q, in her best coat, with sandwiches in foil: **your mum**.' : 'Your phone buzzes. Mum: *"watching on the telly. you look thin. so proud x"*');
      return bits.join('\n\n');
    },
    choices: [{ t: 'Take your seat', go: 'awards_result' }],
  },
  awards_result: {
    art: 'awards', who: 'host',
    enter: (s, g) => { const pts = s.cred + s.hype + wins(s) * 10; s.ctx = { won: pts >= 165 && g.n('ghost') < 2, pts }; if (s.ctx.won) g.give('golden_kick'); },
    text: (s) => `"And now... **Breakthrough Producer of the Year**."\n\n"The nominees are: **Lars van der Drop**, for the ninth year running. **DJ Ego-Maniac**. An artificial intelligence called **PRODUCR.ai**, which is here tonight in a small box. And **${s.name}**."\n\nThe host opens the envelope. It takes about four years.\n\n${s.ctx.won ? `"The Golden Kick Drum goes to... **${s.name}!**"\n\nThe room goes white. You are standing. You do not remember standing.` : '"The Golden Kick Drum goes to... **PRODUCR.ai!**"\n\nA man from a tech company carries the small box to the stage. The box says "THANK. YOU. I. AM. HUMBLED." You clap. Everybody claps. Nobody knows why.'}`,
    choices: (s, g) => (s.ctx.won ? [
      { t: '🎤 "This is for my mum, and her biscuit tin."', fx: () => g.add('soul', 6), go: 'awards_end' },
      { t: '🎤 "I\'d like to thank my label, my brand partners..."', fx: () => { g.add('hype', 5); g.add('soul', -8); }, go: 'awards_end' },
      { t: '🎤 "Half the people in this room owe a producer money."', fx: () => { g.add('cred', 8); g.add('soul', 6); g.add('hype', -6); }, go: 'awards_end' },
    ] : [{ t: 'Clap for the box', go: 'awards_end' }]),
  },
  awards_end: {
    art: 'awards',
    enter: (s, g) => {
      if (g.n('ghost') >= 2) return 'end_ghost';
      if (s.ctx.won && s.soul >= 70 && s.cred >= 70 && s.hype >= 70) return 'end_unicorn';
      if (s.hype >= 60 && s.soul < 45) return 'end_sellout';
      if (s.cred >= 65 && s.soul >= 55) return 'end_legend';
      return 'end_working';
    },
    text: '', choices: [],
  },
};

const epilogue = (s, g) => {
  const bits = [];
  if (g.has('golden_kick')) bits.push('The Golden Kick Drum lives on your mum\'s mantelpiece. She dusts it on Sundays.');
  if (s.flags.mega_perp) bits.push('Megalith Records still owns your masters throughout the universe. If humans ever reach Mars, they will owe Chad money.');
  if (s.flags.unrecouped) bits.push('You are, at time of writing, unrecouped by £48,216.');
  if (s.flags.henderson_friend) bits.push('Mrs Henderson has your record on her mantelpiece, next to Gerald.');
  if (g.has('drizzlecoin')) bits.push('Your 40,000 DrizzleCoin is now worth **£0.67**.');
  if (s.flags.brad_bad && !s.flags.brad_fired) bits.push('Brad still takes his cut. He has two jet skis now.');
  return bits.length ? '\n\n' + bits.join(' ') : '';
};

export const act4Endings = {
  end_unicorn: { ending: true, art: 'end_good', title: 'THE UNICORN', text: (s, g) => `You did the thing nobody does.\n\nThe crowds know your name *and* the heads respect it, and you can still look at yourself in the bathroom mirror of a service station at 4am.\n\nYou never ghosted, never faked it, and read every clause. You are famous, credible and intact, which in this industry is roughly as common as a unicorn doing its own tax return.\n\nNext week you are back in the bedroom in Drizzleton, because the damp gives the kick drum something.${epilogue(s, g)}\n\n**The best ending.** *It took ${s.week} weeks.*` },
  end_legend: { ending: true, art: 'end_good', title: 'UNDERGROUND LEGEND', text: (s, g) => `You will never play a stadium. You will never be in an advert for car insurance.\n\nBut in a certain kind of record shop, in a certain kind of city, people say your name quietly, the way they say the name of a good restaurant they do not want to get busy.\n\nYour records sell two hundred copies each. All two hundred people would take a bullet for you. Klaus has put one of them *in the window*.\n\nYou kept your soul. It turns out it was worth keeping.${epilogue(s, g)}\n\n*It took ${s.week} weeks.*` },
  end_sellout: { ending: true, art: 'end_good', title: 'SELLOUT SUPERSTAR', text: (s, g) => `You are enormous.\n\nYour face is on a bus. Your song is the hold music for a bank. You have a signature energy drink called *Unrecouped* and a fragrance that smells of new trainers.\n\nYou cannot remember the last time you made a sound just because you liked it. You have people for that now.\n\nSometimes, late, on the jet, you open the old laptop and look at a folder called FINAL_final_USE_THIS. Then somebody brings you a smoothie, and you close it.${epilogue(s, g)}\n\n*It took ${s.week} weeks.*` },
  end_ghost: { ending: true, art: 'awards', title: 'THE GHOSTWRITER', text: (s, g) => `You watch the ceremony from your seat.\n\nBest Newcomer. Song of the Summer. Record of the Year. One after another, people walk up and thank God, their fans and their *vision* for music that came out of your laptop.\n\nYou know every note. You are contractually forbidden from humming.\n\nYou are the most successful producer in the room. You are rich. You are booked solid for three years. Nobody here knows your name, and nobody ever will.\n\nOn the way out a waiter asks if you work in the industry. "Sort of," you say.${epilogue(s, g)}\n\n*It took ${s.week} weeks.*` },
  end_working: { ending: true, art: 'end_good', title: 'WORKING PRODUCER', text: (s, g) => `No stadiums. No scandal. No golden statue.\n\nWhat you have instead is this: you make music, and people pay you, and at the end of the month there is enough. You have regular clients, a decent pair of monitors and a spreadsheet Karen would be proud of.\n\nIt does not sound like much. It is, statistically, the rarest outcome there is. Most people who start in a bedroom never get to say the sentence "I make music for a living" without their voice going up at the end.\n\nYours does not go up at the end.${epilogue(s, g)}\n\n*It took ${s.week} weeks.*` },
  end_bedroom: { ending: true, art: 'bedroom', title: 'NEXT YEAR', text: (s, g) => `The year is up. You are still in the bedroom.\n\nThe poster still says DREAM BIG. The ceiling still says DAMP. Dean has been made Regional Team Leader and brings it up at every family occasion.\n\nBut you have a crate of finished tracks, which is more than you had. You know where the hi-hats go. You know what a contract can do to a person.\n\nMum puts a tea down next to the laptop without saying anything.\n\nNext year.${epilogue(s, g)}` },
};

export const act4Jobs = {
  ghost_lars: {
    title: 'Ghost track for Lars van der Drop', client: 'lars', genre: 'pop', pay: 3000, weeks: 4, pass: 68, cred: 0,
    lines: ['"Big. Festival. Hands in the air. You know, a *Lars* track."', '*Your name will not be on this. Two hundred thousand people will scream at it anyway.*'],
    great: '"Oh, that\'s *me*. That is SO me." Lars listens with his eyes shut. "I can already see myself pressing play on it."',
    ok: '"Yeah, that works. My people will make it louder." The rest of the money arrives from a company registered in a country you cannot find on a map.',
    bad: '"It\'s not *Lars* enough. More... more *me*. Bigger. Dumber. Sorry, not dumber. Bigger."',
    onDone: (s, g) => { g.add('soul', -12); g.count('ghost'); },
  },
  collab_lars: {
    title: 'Lars van der Drop & you', client: 'lars', genre: 'pop', pay: 1500, weeks: 4, pass: 72, cred: 4,
    lines: ['"Make it so I can stand next to it," said Lars.', 'Radio EDM, but good enough to put two names on.'],
    great: 'Lars listens three times. "I\'d forgotten it could feel like this." He plays it that weekend to two hundred thousand people and, before the drop, says your name into the microphone. Properly. Twice.',
    ok: '"It\'s good. It\'s honest." Lars plays it at the festival and your name is on the screen behind him, forty feet high, spelled right.',
    bad: '"Not yet. If my name\'s going next to yours it has to be *better* than my usual. That\'s the whole point, right?"',
    onDone: (s, g) => { g.add('hype', 20); g.add('soul', 3); win(s, g, 'win_lars'); },
  },
};

// The clock: a warning twelve weeks out, and nominations close after a year.
addWeekHook((s, g) => {
  if (s.flags.nominated) return;
  if (s.week === DEADLINE - 12) g.enqueue('ev_clock');
  if (s.week >= DEADLINE && !s.flags.deadline) { g.flag('deadline'); g.enqueue('ev_deadline'); }
});
