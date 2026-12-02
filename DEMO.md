# BeatMaker Tycoon - Demo Guide

## Game Overview
BeatMaker Tycoon is a text-based music producer career simulation. Guide your aspiring producer from bedroom beats to international stardom!

## Current Features ✅

### Core Gameplay
- **Genre Selection**: Choose from 8 electronic music genres (House, Tech House, Techno, Trance, etc.)
- **Character Creation**: Create your producer alias and backstory
- **Monthly Action System**: Take 3 actions per month to build your career
- **Energy & Money Management**: Balance your resources carefully

### Actions Available
1. **Produce Music**: Create tracks and improve your skills
2. **Upgrade Equipment**: Buy better DAWs, monitors, and studio gear
3. **Learn Skills**: Study tutorials to improve production abilities
4. **Network**: Meet industry contacts and build relationships
5. **Rest**: Recover energy when you're burnt out

### AI-Powered NPCs
- **Dynamic Conversations**: NPCs respond based on personality and your career status
- **Relationship Building**: Build connections with A&Rs, DJs, and fellow producers
- **Fallback System**: Works without AI API (uses static responses)

### Equipment System
- **Progressive Upgrades**: Start with free software, upgrade to professional gear
- **Quality Bonuses**: Better equipment improves your track quality
- **Budget Management**: Balance equipment costs with living expenses

### Track Production
- **Skill-Based Quality**: Track quality depends on your production skills
- **Genre-Specific Tracks**: Different genres have different characteristics
- **Portfolio Building**: Build a collection of tracks for demo submissions

## How to Play

### 1. Installation
```bash
git clone <repository>
cd beatmaker_tycoon
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Optional: Set up AI dialogue
cp .env.example .env
# Edit .env with your OpenAI API key
```

### 2. Running the Game
```bash
python -m src.main
```

### 3. Game Flow
1. **Character Creation**: Choose genre and create producer alias
2. **Monthly Loop**: Take 3 actions per month
3. **Resource Management**: Watch your money and energy
4. **Skill Development**: Improve production abilities over time
5. **Networking**: Build relationships with industry contacts

## Demo Scripts

### Quick Test
```bash
python quick_test.py
```

### AI Conversation Demo
```bash
python demo_conversation.py
```

### Character Creation Test
```bash
python test_character_creation.py
```

## NPC Characters

### Chad Wellington-Smythe
- **Role**: Posh A&R at Major Label
- **Personality**: High ego, low friendliness, very professional
- **Quote**: "I say, another bedroom producer? How... quaint."

### DJ Ego-Maniac
- **Role**: Local Club DJ
- **Personality**: Maximum ego, medium humor, low professionalism
- **Quote**: "You know who I am, right? I'm basically the king of this scene."

### Sarah 'Vinyl' Chen
- **Role**: Veteran Producer & Mentor
- **Personality**: High helpfulness, friendly, professional
- **Quote**: "Hey! Always excited to meet new producers. Need any help?"

### Karen from Accounts
- **Role**: Record Label Accountant
- **Personality**: Low helpfulness, high ego, low friendliness
- **Quote**: "Payments? Oh, you must be new here. How adorable."

## Game Mechanics

### Monthly Actions (3 per month)
- **Produce Music**: Create tracks, improve skills, build portfolio
- **Upgrade Equipment**: Purchase better gear for quality bonuses
- **Learn Skills**: Study tutorials to improve production abilities
- **Network**: Meet NPCs, build relationships, gain opportunities
- **Rest**: Recover energy when exhausted

### Resource Management
- **Money**: $2,000 starting budget, monthly expenses
- **Energy**: 100 max, depletes with actions, recovers with rest
- **Reputation**: Gained through good tracks and networking
- **Skills**: Composition, mixing, mastering, sound design, etc.

### Equipment Progression
1. **Free DAW** (Reaper Trial) - Basic production
2. **FL Studio** - Entry-level professional
3. **Ableton Live** - Industry standard
4. **Monitors & Interfaces** - Better sound quality
5. **Synthesizers & Plugins** - Enhanced creativity

## AI Dialogue System

### Features
- **Context-Aware**: NPCs respond based on your career progress
- **Personality-Driven**: Each NPC has unique personality traits
- **Relationship Tracking**: Build or damage relationships over time
- **Cost-Effective**: ~$0.01-0.05 per gameplay session

### Conversation Options
- **Free Response**: Type anything to NPCs
- **Industry Questions**: Ask about the music business
- **Advice Requests**: Get career guidance
- **Relationship Building**: Network and build connections

## Technical Implementation

### Architecture
- **Pydantic Models**: Type-safe data structures
- **Rich UI**: Beautiful terminal interface
- **Modular Design**: Easy to extend and maintain
- **AI Integration**: OpenAI API with fallback system

### File Structure
```
src/
├── models/          # Data models (Player, Equipment, etc.)
├── game/           # Game logic (GameState, Actions, etc.)
├── ui/             # User interface (Menus, Display, etc.)
├── systems/        # AI dialogue and other systems
└── main.py         # Game entry point
```

## Future Enhancements

### Planned Features
- **Label Submission System**: Submit demos to real record labels
- **Contract Negotiation**: Sign deals with different terms
- **Random Events**: Industry drama and lucky breaks
- **Save/Load System**: Persistent game progress
- **Festival Circuit**: Performance opportunities

### Potential Additions
- **Collaboration System**: Work with other producers
- **Social Media Management**: Build online presence
- **Tour Booking**: Live performance career path
- **Sample Clearing**: Legal complications and costs

## Success Tips

1. **Balance is Key**: Don't focus only on production - network too!
2. **Equipment Matters**: Invest in better gear for quality bonuses
3. **Energy Management**: Don't burn out - rest when needed
4. **Relationship Building**: NPCs can provide opportunities
5. **Genre Focus**: Master your chosen genre before experimenting

## Victory Conditions

Achieve **International Star** status by:
- Reaching 5000+ reputation
- Playing 5+ major festival slots
- Signing to a major label (Defected, Drumcode, Anjunabeats, etc.)

## Game Over Conditions

- Run out of money and can't pay expenses
- Reputation drops too low to continue

---

**Ready to start your journey from bedroom producer to international superstar?**

Run `python -m src.main` and begin your BeatMaker Tycoon adventure!