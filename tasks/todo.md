# Beatmaker Tycoon: browser comedy adventure (`web/`)

Plan approved 2026-12-02. The Python terminal game is left untouched as legacy; the game now lives in `web/` (plain HTML/CSS/ES modules, no build step).

## Milestone 1: engine + Act 1
- [x] `web/js/state.js`, `engine.js`: state, scene runner, weekly clock, rent, autosave
- [x] `web/js/ui.js`, `art.js`, `index.html`, `style.css`: HUD, scene art, portraits, choices, map
- [x] `web/js/audio.js` + `minigames/sequencer.js`: 16-step beat maker with real sound
- [x] Act 1 content: bedroom, vape shop jingle, record shop, pub

## Milestone 2: economy
- [x] Commission board with deadlines and revisions
- [x] Gig minigame
- [x] Rent, debt, burnout, weekly random events

## Milestone 3: Acts 2 and 3
- [x] Studio runner job, manager, contract minigame
- [x] London, label HQ puzzle, indie vs major, first release
- [x] Dark-side arcs: ghost production, fake streams, unpaid gigs, sample lawsuit

## Milestone 4: Acts 4 and 5
- [x] Berlin, Ibiza, LA: famous studios and collabs
- [x] Awards night and all endings

## Milestone 5: polish
- [x] Sound effects, animation, phone layout
- [x] `web/tests/sim.mjs` content checker + random-walk balance pass
- [x] Playwright playthrough, screenshots
- [x] README note, shareable ending card, Collabspot credit line

## Review
**What was built.** A new browser game in `web/`: a scene-based comedy adventure in five acts (Drizzleton, London, Berlin/Ibiza/LA, awards night) with ten endings. About 190 scenes, 18 commissions, 18 random events, three minigames (16-step beat maker with Web Audio, DJ gig, contract reading), 37 code-drawn backdrops and 31 portraits. No build step, no dependencies, no asset files.

**How it is structured.** `engine.js` runs scenes and the weekly clock and has no DOM, so node can drive it. All story is data in `web/js/content/`. Adding content does not touch the engine.

**How it was checked.**
- `node web/tests/sim.mjs`: 1,200 bot playthroughs, no crashes, broken links, softlocks or NaN meters. The ten scenes bots never reach are failure branches; those were smoke-tested directly.
- `node web/tests/walkthrough.mjs`: a scripted player finishes the game. Perfect play gets the best ending in about 15 weeks; decent play takes 20 to 26; sloppy play goes bankrupt in Act 4.
- Playwright in Chromium: opening, beat maker (audio voices fire), gig, contract, save and reload, fail screen and rewind, phone layout. No console errors.

**Not verified.** Nobody has listened to it: the synth voices fire without errors, but whether the beats sound good is untested by ear. Difficulty is tuned against bots, not people, so it needs a human playtest.

**Left alone.** The Python game is untouched. The README now leads with the web game and labels the rest as legacy.

**Open items.**
- The Collabspot credit on the ending screen is plain text; it needs the real URL to become a link.
- Not deployed anywhere. GitHub Pages pointed at `web/` would do it.
- Balance after real playtests: the bots say a year is generous; a human may disagree.

---

# Visual overhaul (Dec 2026)

- [x] Painted scene images with a fallback to the drawn art (`web/art/manifest.json`)
- [x] Placeholder scenes and portraits cut from the Act 1 concept sheet (`web/tools/crop-concepts.py`)
- [x] New layout: scene on top, dialogue below, comic palette
- [x] Clickable hotspots matched to the current choices
- [x] Renames to match the art: The King's Arms, Drizzleton Vape Planet, Drizzleton Studios / The Wire Room, Mike, plus a Phone Shack scene with cousin Dean
- [x] Art brief for the remaining scenes (`web/art/BRIEF.md`)
- [ ] Full-size bedroom and kitchen: received in chat only, need uploading as files

## Review
The game now shows painted art where it has it and the old drawings elsewhere. Adding a scene means dropping an image into `web/art/scenes/` and listing it, with its hotspots, in the manifest; no code changes. Six Act 1 scenes and five portraits are crops from the concept sheet, so they are soft and have labels painted in until they are replaced. Tests pass. Checked in Chromium at desktop and phone sizes: hotspots open the right places, there are no console errors, and scenes without images still draw.
