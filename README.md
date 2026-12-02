# Beatmaker Tycoon

A comedy adventure about getting from your mum's spare room to the awards stage without losing your soul. You make the beats yourself on a 16-step sequencer (with sound), play gigs, read contracts, and try not to become a ghostwriter, a scandal or a LinkedIn post.

**The game is in [`web/`](web/).** It is plain HTML, CSS and JavaScript: no build step, no dependencies.

## Play it

```bash
cd web
python3 -m http.server 8000
```

Then open http://localhost:8000. (It has to be served over http; opening `index.html` straight from disk will not load the modules.) Any static host works, including GitHub Pages.

## How it works

- Each week has three blocks of time. Beats, jobs and gigs cost time and energy. Push on with no energy and you add burnout; three and it is over.
- Rent is due every four weeks. Miss it twice and you are working at Phone Shack.
- **Cred** (industry respect), **Hype** (fans) and **Soul** (integrity) decide how it ends. There are ten endings.
- You have one year (52 weeks) to get nominated for a Golden Kick Drum.
- The game saves after every choice. Fail screens let you rewind to the start of the week.

## For developers

```
web/js/engine.js       scene runner, weekly clock, save (no DOM)
web/js/content/        all story, jobs, events and endings as data
web/js/minigames/      beat maker, gig, contract
web/js/art.js          scene art and portraits drawn as SVG in code
web/js/audio.js        Web Audio synth voices and sound effects
web/tests/sim.mjs      bot playthroughs: broken links, softlocks, unreachable scenes
web/tests/walkthrough.mjs   a scripted player that finishes the game; shows pacing
```

```bash
cd web
npm test
```

Adding a scene, a commission or an event means adding an entry to a file in `web/js/content/`; the engine does not change.

---

## Legacy: the original Python terminal game

Everything below, and everything outside `web/`, is the first version: a text-only Python prototype. It is kept for reference and is no longer the game.


A text-based business simulation game where you manage the career of an aspiring electronic music producer, from bedroom studio to international superstar.

## Features
- 8 electronic music genres to specialize in
- 5-tier record label progression system
- Realistic industry mechanics and challenges
- AI-powered NPC conversations (with fallback to static dialogue)
- Producer alias system and contract negotiations
- Equipment and studio management
- Monthly decision-making gameplay

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up AI dialogue (optional):
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

## Running the Game

### Enhanced Version (Recommended)
```bash
python main_enhanced.py
```

### Basic Version
```bash
python -m src.main
```

### Smart Launcher (Auto-detects environment)
```bash
python launch_game.py
```

## Game Controls

### Enhanced Version
1. **Main Menu**: Choose option numbers (1-5)
2. **New Game**: Create character (name → genre → producer alias)
3. **In Game**: Select "1. 🎵 Monthly Actions (Play Game)" to play
4. **Monthly Actions**: Choose from available actions (1-12)
5. **Save/Load**: Use dedicated menu options

### Basic Version  
- Use number keys to select menu options
- Press Enter to confirm selections
- Type 'save' at any main menu to save your game
- Type 'quit' to exit

## Quick Start Guide
1. Run `python main_enhanced.py`
2. Choose "1. 🎵 New Game"
3. Enter your name, select music genre, choose producer alias
4. In the game, select "1. 🎵 Monthly Actions (Play Game)"
5. Choose actions like "Produce Music", "Learn Skills", "Network"
6. Build your reputation and money to advance your career!

## Development
Run tests:
```bash
pytest
```

Format code:
```bash
black src/
```

 - Enhanced Version (Recommended): python main_enhanced.py
  - Basic Version: python -m src.main
  - Smart Launcher: python launch_game.py