# BeatMaker Tycoon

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