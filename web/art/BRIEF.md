# Scene art brief

Every scene in the game has an **art key**. Put an image at `web/art/scenes/<key>.webp`, add it to `web/art/manifest.json`, and the game uses it. Any scene without an image falls back to the simple drawing in `web/js/art.js`.

## Format

- **Size:** 1920×1080 (16:9). Anything near 16:9 works; the hotspots are positioned in percentages.
- **File:** `.webp` (or `.png`/`.jpg`, with the `file` name in the manifest changed to match). Keep each under about 400 KB, e.g. `cwebp -q 82`.
- **No labels painted in.** The game draws its own yellow 🔍 chips. The six crops from the concept sheet still have the labels painted in, which is why those are marked `"labelled": true`. Drop that flag when you replace them.
- **Signs and props:** painted text is great (DREAM BIG, MUM'S RULES, RENT OVERDUE), but keep the names to the game's: Drizzleton Vape Planet, The King's Arms, Drizzleton Studios / The Wire Room, Phone Shack, Wax Lyrical Records, Cash Regrettors.
- **People:** leave the player out of scenes. The player is "you", looking at the scene. A character can appear if they are always there (Mum in the kitchen, Big Kev behind the bar, Mike at the desk). Otherwise they appear as the portrait on the dialogue panel.

## Style prompt (prepend to every scene)

> Hand-drawn comic illustration, bold black ink outlines, flat cel shading with soft painted lighting, saturated purple and magenta palette with neon pink and warm yellow lamp light, rainy northern English town at night, cluttered lived-in detail, funny small props and handwritten signs, wide 16:9 interior/exterior view from eye level, no people in the foreground, no text labels or UI.

Then describe the scene with the notes below.

## Done (crops from the concept sheet; replace with full-size versions)

| Key | Scene | Hotspots needed |
|---|---|---|
| `bedroom` | Your bedroom. **Full version received in chat, needs uploading as a file.** | Computer/desk, Bed, Door, The Plan whiteboard, Window |
| `kitchen` | Mum's kitchen. **Full version received in chat, needs uploading as a file.** | Kettle (tea), Mum's spot at the table, Door back upstairs |
| `map_drizzleton` | Drizzleton high street in the rain | Phone Shack, Vape Planet, The King's Arms, Bus stop |
| `vape` | Drizzleton Vape Planet | Darren behind the counter |
| `pub` | The King's Arms | Bar (Big Kev), DJ booth (converted carvery station), a man in a headset |
| `studio` | Drizzleton Studios, The Wire Room | Mike at the desk, live room window (bucket on the floor), tea station |

### Hotspots for your two full images (ready for when the files arrive)

**`bedroom`** (your 1672×941 image):

```json
{ "label": "Computer", "x": 24, "y": 36, "w": 21, "h": 28, "choice": "Make a beat" },
{ "label": "Bed", "x": 0, "y": 64, "w": 30, "h": 36, "choice": "lie down" },
{ "label": "Door", "x": 92, "y": 6, "w": 8, "h": 84, "choice": "Go out" },
{ "label": "The Plan", "x": 73, "y": 10, "w": 12, "h": 38, "action": "goal" },
{ "label": "Window", "x": 41, "y": 2, "w": 30, "h": 46, "choice": "Call it a week" }
```

**`kitchen`** (your 1672×941 image):

```json
{ "label": "Kettle", "x": 61, "y": 40, "w": 9, "h": 14, "choice": "tea" },
{ "label": "Mum's rules", "x": 83, "y": 4, "w": 15, "h": 32, "choice": "borrow|moving to London|Hug your mum" },
{ "label": "Back upstairs", "x": 13, "y": 70, "w": 22, "h": 30, "choice": "Back upstairs" }
```

## Still needed, most-used first

The count is how many scenes use that image.

| Key | Uses | Scene | Hotspots |
|---|---|---|---|
| `laptop` | 30 | Close-up of your laptop screen: a music-site stats page, 47 tabs, sticky notes on the bezel | none |
| `office` | 11 | Chad's office at Megalith, floor 23: glass wall over London, gold discs, a desk with a motorised contract tray | Chad's desk |
| `la_studio` | 10 | Sunset Sounds-Like Studios, LA: gold records, a huge desk, sunset through the glass, a small dog in a hoodie | the desk |
| `records` | 9 | Wax Lyrical Records: crates, a wall of sleeves, a black-polo-neck man (Klaus) at the counter, a woman in a blue jacket digging | Klaus's counter, the woman digging |
| `arch` | 8 | Tiny Dog Recordings: a railway arch in Peckham, records stacked high, a kettle, a scruffy little dog asleep on vinyl | Priya's desk |
| `berg_in` | 8 | Inside Bergwerk, Berlin: a vast dark ex-power-station dancefloor, one white strip light, a tiny booth | the booth |
| `lobby` | 7 | Megalith Records lobby: cathedral-sized, white, one desk, one plastic orchid, a receptionist with a headset, lifts | reception desk, lift |
| `berg_door` | 6 | Bergwerk door at night: a concrete power station, a long queue, one enormous bouncer (Sven) | Sven, the queue |
| `yacht` | 5 | A ridiculous superyacht off Ibiza, white suit DJ on the top deck | none |
| `kitchenette` | 4 | The studio's tiny kitchen: one teaspoon chained to the wall, a limescale kettle, a "PLEASE WASH YOUR MUG / no" sign | kettle |
| `lift` | 4 | Inside Lift B: brass buttons with little plaques (40 Aquarium, 23 A&R, 12 Legal, B2 Recoupment, G) | each button (one hotspot per floor) |
| `awards` | 4 | Golden Kick Drum Awards stage: red curtains, a giant golden kick-drum trophy, a crowd in black tie | none |
| `end_good` | 4 | Good-ending celebration: confetti, the golden trophy, night sky | none |
| `pawn` | 3 | Cash Regrettors pawn shop: 41 ukuleles, drones, a bread maker, a man behind a grille | the grille counter |
| `villa` | 3 | Crystal Moonbeam's sound sanctuary, Ibiza hills: white villa, infinity pool, a gong the size of a satellite dish | the gong |
| `ldn_street` | 2 | Outside the Megalith Building: mirrored glass tower, a red bus, rain, a courier in hi-vis smoking by the door | the door, the courier |
| `toad` | 2 | Abbey Toad Studios: a legendary studio room, a zebra crossing visible outside | the desk |
| `fabricate` | 2 | Fabricate club, London: three rooms, lasers, packed floor | the booth |
| `megaclub` | 2 | Dalston afterparty flat at 4am: forty people, one bathroom queue, an untouched bowl of crisps | none |
| `spati` | 2 | A Berlin Späti corner shop: fridges of beer and Club-Mate, techno on a small radio | the counter |
| `amnesiac` | 2 | Amnesiac terrace, Ibiza at sunrise: a thousand people, palm trees, the sun coming up | the booth |
| `map_london` | 1+ | London overview for travel | Megalith, Tiny Dog, Abbey Toad, Fabricate, Scamden Market |
| `map_berlin` · `map_ibiza` · `map_la` | 1+ | City overviews for travel | each location on the map |
| `flat` · `hostel` · `boxroom` · `motel` | 1 each | Your digs in London (airing-cupboard "micro-loft"), Berlin (hostel bunk), Ibiza (box room above a moped rental), LA (motel by a lurid pool) | Bed, Door, Laptop |
| `train` | 1 | The 07:14 to London, rain on the window | none |
| `market` | 1 | Scamden Market: incense, fake vintage, a coffee cart | coffee cart, T-shirt stall, earplug stall |
| `carpet` | 1 | Red carpet outside the awards, flashbulbs | none |
| `kebab` | 1 | Abra-Kebab-Ra at 1am | none |
| `library` | 1 | Drizzleton library, a fax machine behind the large-print westerns | none |
| `end_burnout` · `end_phoneshop` · `end_cancelled` · `end_soulless` | 1 each | Fail endings: burnout, a Phone Shack polo shirt, cancelled, a LinkedIn sunrise | none |

## Portraits

Head-and-shoulders, square, 320×320, same style, plain purple background. Put each at `web/art/portraits/<id>.webp` and add the id to `"portraits"` in the manifest. The ids are the keys in `chars` in `web/js/content/core.js`. Done (cropped): `you`, `mum`, `dean`, `darren`, `mike`. Most wanted next: `kev`, `ego`, `sarah`, `klaus`, `chad`, `priya`, `brad`, `karen`, `helga`, `kayleigh`.
