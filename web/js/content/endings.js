// Endings. `ending: true` scenes have no choices: the UI offers rewind / new game.
// `fail` endings can happen at any time; the rest are reached from the awards.

export const endingScenes = {
  end_burnout: {
    ending: true, fail: true, art: 'end_burnout', title: 'BURNOUT',
    text: 'You pushed through one time too many.\n\nYou wake up on the studio floor with a patch cable stuck to your face. You try to remember what a hi-hat is for. You cannot. A kick drum plays somewhere and you feel nothing, like a man watching a kettle.\n\nThe doctor prescribes six months of "not doing that". You move back in with Mum and take up bread. The bread is okay.\n\n*You never did find out how good you could have been. Rest is part of the job.*',
  },
  end_phoneshop: {
    ending: true, fail: true, art: 'end_phoneshop', title: 'TEAM MEMBER OF THE MONTH',
    text: 'Two rent days missed. That is the rule.\n\nMonday, 8:45am. You are wearing a polo shirt with a lanyard. Your cousin Dean, *Team Leader*, is showing you how to upsell a screen protector.\n\n"The trick," says Dean, "is to make them *fear* the pavement."\n\nA customer asks if you can get their photos back. In the stockroom, on a tiny radio, a song comes on that sounds a bit like something you might have made.\n\n*You still make beats on Sundays. They are getting quite good. Nobody will ever know.*',
  },
  end_cancelled: {
    ending: true, fail: true, art: 'end_cancelled', title: 'CANCELLED',
    text: 'Two scandals is one too many.\n\nSomeone makes a forty-minute video essay about you called **"The Rot at the Heart of Bedroom Production"**. It has chapters. It has a sponsor. It gets more plays than everything you have ever released.\n\nPromoters stop replying. Sarah still does, which is somehow worse.\n\nYou change your artist name to something unsearchable and start again from nothing, which is, at least, a place you know your way around.',
  },
  end_soulless: {
    ending: true, fail: true, art: 'end_soulless', title: 'EMPTY',
    text: 'There was a version of you that made music because a sound in your headphones made the hair on your arms stand up.\n\nYou traded that version away a piece at a time: a ghost track here, a fake number there, a yes when you meant no. Each trade made sense. All of them together made *this*.\n\nYou post a photo of a sunrise with the caption **"Grateful for the grind. What\'s YOUR morning routine? 👇"**\n\nIt does numbers.\n\n*You have become a LinkedIn post.*',
  },
};
