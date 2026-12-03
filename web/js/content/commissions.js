// Paid work. `board: true` jobs turn up on Gigslave.com; the rest are handed
// out by the story. Steps in `rules` are 0-15; steps in text are 1-16.
//
// pass: score needed (default 60). Beat it by 12 for the bonus.

const FOUR = [0, 4, 8, 12];

export const jobs = {
  // ---- story jobs ----------------------------------------------------
  vape_jingle: {
    title: 'Vape Planet jingle', client: 'darren', genre: 'house', pay: 40, weeks: 3, pass: 45, cred: 1, explicit: true,
    rules: { kick: { req: [0, 8] }, snare: { req: [4, 12] }, hat: { none: true }, stab: { req: [0, 3, 6] } },
    lines: [
      'Darren has written the brief on a receipt:',
      '• Kick on 1 and 9. "Like a heartbeat. A vaper\'s heartbeat."',
      '• Clap on 5 and 13.',
      '• NO hi-hats. "They sound like a leak."',
      '• Synth on 1, 4 and 7. "The three notes of Vape Planet."',
      '• Bass: "whatever, mate".',
    ],
    great: 'Mate. MATE. That is the sound of flavour. I played it to a customer and he bought a second vape for his other hand. Here, extra tenner, and take a Blue Razz Ice for the road.',
    ok: 'Yeah. Yeah, that\'s a jingle. That\'s definitely a jingle. I\'ll put it on the telly screen above the mango pods. Here\'s your money.',
    bad: 'Nah. It\'s not saying "vape" to me. It\'s saying "dentist". Have another go. Did you read the receipt?',
    after: 'vape_done',
  },
  mc_exposure: {
    title: 'Beat for MC Exposure', client: 'mc', genre: 'hiphop', pay: 0, weeks: 3, pass: 52, cred: 2,
    lines: ['"I need something HARD. Half-time. One snare that slaps you. Hats going mental, like a sprinkler."', '"The 808 follows the kick, yeah? They\'re mates."', 'He has drawn a diagram. It is just the word FIRE.'],
    great: 'BRO. Bro. This is the one. I\'m shouting you out in the first bar AND the outro. You can\'t BUY that. Well. You can. It\'s forty quid. But for you: free.',
    ok: 'Yeah that bangs still. I\'ll tag you. Probably. If I remember your name. What\'s your name?',
    bad: 'This ain\'t it, fam. My nan could spit on this, and that\'s not a compliment, she\'s got bars but she\'s very slow.',
    onDone: (s, g, tier) => { g.add('hype', tier === 'great' ? 8 : 5); g.flag('mc_done'); },
  },
  wedding_dad: {
    title: 'Cousin Chantelle\'s first dance', client: 'jean', genre: 'disco', pay: 90, weeks: 2, pass: 48, cred: 1,
    lines: ['Auntie Jean wants "a disco version of the first dance, so people can actually dance to it".', 'She has helpfully hummed it into a voicemail. It is four minutes long and changes key twice.'],
    great: 'Oh, it\'s LOVELY. I cried. Your Uncle Terry cried, and he\'s had the operation. I\'m telling everyone at the church you\'re basically Calvin Harris.',
    ok: 'It\'s very nice, love. Very... modern. I\'ve paid you, and I\'ve put a tenner in a card as well. Don\'t tell your mother.',
    bad: 'It\'s a bit much, love. Chantelle says it sounds like a fruit machine. Could it be more... "wedding"?',
    onDone: (s, g) => g.add('cash', 10),
  },

  // ---- Drizzleton board ----------------------------------------------
  gym: {
    board: true, title: 'Workout anthem for Dale\'s Iron Temple', client: 'dale', genre: 'dnb', pay: 85, weeks: 3, pass: 52,
    pitch: 'ALRIGHT CHAMP. Dale here. Iron Temple. I need a TUNE for the spin class. FAST. Like being chased. But by something you RESPECT.',
    lines: ['"FAST. The kick does that skippy thing. Snare like a slap round the chops."', '"Hats non-stop. Like my REPS."'],
    great: 'THAT. IS. PROTEIN. Sandra from spin class did forty minutes and then punched a wall out of JOY. You\'re on the guest list for life, champ.',
    ok: 'Solid. SOLID. It\'s no "Eye of the Tiger" but what is, champ. What is. Money\'s in your account.',
    bad: 'Nah champ. That\'s a cooldown. I\'ve got people FALLING ASLEEP on the rowing machines. Again. With FEELING.',
  },
  podcast: {
    board: true, title: 'Intro music: "Two Blokes, One Shed"', client: 'podcaster', genre: 'garage', pay: 55, weeks: 2, pass: 50,
    pitch: 'Hi! We\'re a podcast. Two blokes. In a shed. We talk about whatever. We\'ve got eleven listeners and one is a solicitor. We want a garage intro because Phil went to Ayia Napa in 2001 and never came back, emotionally.',
    lines: ['"Two-step, yeah? Kick, then a gap, then the kick comes back late like Phil."', '"Skippy. Cheeky. Bassline that winks at you."'],
    great: 'Phil has gone very quiet. He\'s looking out the shed window. I think he\'s back in Napa. This is perfect. We\'ll plug you on the pod. All eleven of them will hear it.',
    ok: 'That\'ll do nicely! Phil says it\'s "nearly a bubbler". I don\'t know what that means but he\'s nodding.',
    bad: 'Hmm. Phil says that\'s not garage, that\'s "a car alarm". Sorry. He\'s very protective of the genre.',
  },
  babyshark: {
    board: true, title: 'Dubstep remix for a 6-year-old\'s party', client: 'dadclient', genre: 'dubstep', pay: 75, weeks: 2, pass: 50,
    pitch: 'My son Jaxon is six on Saturday and he has asked for, and I quote, "the shark song but it goes WUB". I do not know what this means. I am told you might. Please help. He has a list of demands.',
    lines: ['"Slow and heavy. One kick. One snare. Enormous gap in between."', '"Bass that goes WUB WUB... wub WUB... wub." He does the hand movements.'],
    great: 'Jaxon heard it and ran in a circle for nine minutes, then was sick. His mother says this is the highest honour he can bestow. Fourteen other parents have asked for your number. I am so sorry.',
    ok: 'Jaxon says it is "quite wub". From him, that is a rave review. Thank you. Payment sent.',
    bad: 'Jaxon listened and said, "that\'s not wub, that\'s just loud". He\'s six, and he\'s right, and I resent you both.',
  },
  yoga: {
    board: true, title: 'Techno for "Breathwork Rave"', client: 'crystal', genre: 'techno', pay: 80, weeks: 3, pass: 52,
    rules: { kick: { none: true }, snare: { none: true }, hat: { req: [2, 6, 10, 14], ok: 'any' }, bass: { req: [3, 7, 11, 15] }, stab: { none: true } },
    pitch: 'Namaste, creator. I\'m Crystal. I host a conscious dance journey in the scout hut on Tuesdays. I need techno. But kind techno. Techno that has done the work on itself.',
    lines: ['"Techno, but NO kick drum. Kick drums are a form of violence."', '"No clap either. And nothing melodic, melody is the ego talking."', '"Just the little ticky ones on the offbeat and a low rumble before where the kick... would have been. A ghost kick. A kick that has forgiven itself."'],
    great: 'I played it in the circle and Geoffrey remembered being born. This is medicine. I\'m paying you in pounds AND I\'ve cleansed your invoice.',
    ok: 'That\'s beautiful. It holds space. A couple of people cried but I think that was the incense. Payment sent, with gratitude.',
    bad: 'Mmm. I\'m getting a lot of anger from this one. Was there a kick drum in there? I can feel a kick drum. Please remove the violence and resend.',
  },
  estate: {
    board: true, title: 'Soundtrack: "Drizzleton Quays Luxury Living"', client: 'estate', genre: 'house', pay: 110, weeks: 2, pass: 56,
    pitch: 'Hiya! Tamsin from Fox & Gable. We\'re launching eighteen luxury apartments in the old abattoir. We need aspirational house music for the drone video. Think: rooftop bar. Think: a man laughing at a salad.',
    lines: ['"Classy four-to-the-floor. Nothing scary. It should sound like a candle that costs £60."'],
    great: 'Oh that is GORGEOUS. That\'s a concierge. That\'s a residents\' gym nobody uses. We sold four flats off-plan to a man in Dubai who only heard the audio. Bonus coming your way!',
    ok: 'Lovely! Very aspirational. The drone footage has a seagull in it that we can\'t afford to remove, but your music really distracts from that.',
    bad: 'Mm, it\'s giving "ground floor, faces the bins". Can we elevate? We need penthouse. We need "underfloor heating".',
  },
  crypto: {
    board: true, title: 'Launch anthem for DrizzleCoin', client: 'tarquin', genre: 'hiphop', pay: 0, weeks: 2, pass: 50,
    if: (s) => s.week >= 3,
    pitch: 'Yo. Tarquin. Founder, visionary, dropped out of a foundation course. DrizzleCoin is the first cryptocurrency backed by *community*. I can\'t pay you in "pounds", bro, that\'s legacy thinking. I\'m offering 40,000 DRZL. That\'s life-changing. In which direction, nobody can say.',
    lines: ['"Trap. Obviously. It has to sound like a Lamborghini I am about to own."'],
    great: 'BRO. We are SO early. I\'ve sent the 40,000 DRZL. Do NOT sell. If you sell you never believed. Diamond hands, king.',
    ok: 'Decent, decent. Coins sent. HODL, bro. My cousin\'s doing the website.',
    bad: 'Bro, that\'s bearish. I need BULLISH. Have you even read the whitepaper? It\'s a JPEG.',
    onDone: (s, g) => g.give('drizzlecoin'),
  },
  councillor: {
    board: true, title: 'Campaign anthem for Cllr. Pratt', client: 'pratt', genre: 'pop', pay: 320, weeks: 2, pass: 56, cred: 0,
    if: (s) => s.act >= 2,
    pitch: 'Councillor Nigel Pratt here. I\'m standing on a platform of closing the youth centre and reopening it as a car park. I need a modern "banger" so the young people know I\'m on their side. Money is no object. It\'s not my money.',
    lines: ['"Like the radio. Thump thump thump. And that whoopy bit they all do."', '*£320 is a lot of rent. It is also a man closing a youth centre.*'],
    great: 'Tremendous! I had it blasting from the campaign Vauxhall all morning. Three people threw things, which my team tells me is "engagement".',
    ok: 'Yes, that\'ll do. It sounds like the sort of thing they like. Invoice my office. Mark it "community outreach".',
    bad: 'No, no. Too... musical. I want it to sound like winning.',
    onDone: (s, g) => { g.add('soul', -8); g.later(5, 'ev_pratt'); },
  },

  // ---- London board --------------------------------------------------
  oatmilk: {
    board: true, title: 'Ad: "Oatrageous" oat drink', client: 'adexec', genre: 'pop', pay: 420, weeks: 2, pass: 64,
    if: (s) => s.flags.london,
    pitch: 'Hey hey! Jonty from Glue Factory, we\'re a creative collective slash agency slash vibe. We\'re doing a spot for Oatrageous. The concept is "what if milk... but brave". We need a track that\'s edgy but offends absolutely no one. Thirty seconds. The client is in the room and she is crying.',
    lines: ['"Radio-friendly. The Whoop is non-negotiable, legal already cleared it."'],
    great: 'The client has stopped crying! She says it\'s "disruptive yet creamy". That\'s going on the mood wall. We are DEFINITELY using you again.',
    ok: 'Love it. Love it. It tested "fine" with oat-curious males 25 to 34. Invoice us. We pay in ninety days. Ha! No, really, ninety days.',
    bad: 'It\'s not *oaty* enough. Can you make it more beige but, like, a daring beige?',
    onDone: (s, g) => g.add('soul', -2),
  },
  fashion: {
    board: true, title: 'Runway music: HAUS OF NOTHING', client: 'designer', genre: 'techno', pay: 380, weeks: 2, pass: 66,
    if: (s) => s.flags.london,
    pitch: 'I am Ø. Just Ø. My collection is called "Receipt". The models will be dressed as their own regrets. I require techno of total severity. If anybody enjoys it I will not pay.',
    lines: ['"Severe. No clap. No melody. No hope."'],
    great: 'Nobody enjoyed it. One editor fainted. It was perfect. You are a monster. Here is your money.',
    ok: 'Acceptable. I detected a moment of pleasure around the middle, but I have decided to forgive you.',
    bad: 'I heard *fun*. Was that fun? Remove it. Fun is for high-street brands.',
  },
  mobilegame: {
    board: true, title: 'Loop for mobile game "Candy Crusade"', client: 'gamedev', genre: 'garage', pay: 260, weeks: 3, pass: 62,
    if: (s) => s.flags.london,
    pitch: 'Hi, I\'m a product manager at Dopamine Ltd. We need an eight-second loop that a person can hear four thousand times without noticing they have been on the toilet for an hour. Our data says two-step garage has the highest "one more go" coefficient.',
    lines: ['"Bouncy two-step. It must never resolve. Resolution lets them leave."'],
    great: 'Session length is up 14%. A man in Leeds missed his own wedding. The board is thrilled. You have a gift, and I am sorry.',
    ok: 'Retention is within tolerance. Shipping it. Thank you for your content.',
    bad: 'Testers put the phone down after forty minutes. That is churn. Please make it stickier.',
    onDone: (s, g) => g.add('soul', -3),
  },
  remix_indie: {
    board: true, title: 'Remix for a band called Wet Leg Day', client: 'priya', genre: 'dnb', pay: 220, weeks: 3, pass: 64, cred: 3,
    if: (s) => s.flags.london && s.cred >= 30,
    pitch: 'Hiya, it\'s Priya at Tiny Dog. One of our bands wants a drum & bass remix. There\'s not much money but there\'s a proper credit, and they\'ll actually thank you, which I\'m told is rare.',
    lines: ['"Rolling drum & bass. Make the guitarist regret nothing."'],
    great: 'The band cried, in a good way. The drummer wants to know how you made the snare do that. This is going on the B-side with your name in big letters.',
    ok: 'Really solid. The band are happy and they\'ve put you on the guest list for the launch. There will be crisps.',
    bad: 'It\'s close. The band say it\'s lost the "sad" a bit. Another pass?',
    onDone: (s, g) => g.add('hype', 4),
  },
};

export { FOUR };
