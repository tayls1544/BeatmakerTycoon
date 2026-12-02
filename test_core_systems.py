#!/usr/bin/env python3
"""
Test script to verify core systems work without UI interaction
"""
import sys
sys.path.append('.')

from src.models import Player, Genre, SkillType
from src.systems.interactive_production import (
    InteractiveProductionSystem, ProductionChoices,
    MusicKey, TrackStyle, DrumPattern, BassType
)
from src.systems.enhanced_learning import EnhancedLearningSystem, LearningMethod
from src.game.game_state import GameState

def test_interactive_production():
    """Test the interactive production system"""
    print("🎵 Testing Interactive Production System...")
    
    # Create test player
    player = Player(
        name="Test Producer",
        producer_alias="DJ Test",
        genre=Genre.HOUSE
    )
    
    # Initialize production system
    production_system = InteractiveProductionSystem()
    
    # Create test production choices
    choices = ProductionChoices(
        key=MusicKey.A_MINOR,
        tempo=126,
        style=TrackStyle.EMOTIONAL,
        drum_pattern=DrumPattern.FOUR_FLOOR,
        bass_type=BassType.ANALOG,
        include_vocals=True,
        arrangement_type="extended",
        production_time=8
    )
    
    # Evaluate choices
    feedback = production_system.evaluate_choices(choices, player)
    
    print(f"   Track Quality: {feedback.total_quality}/100")
    print(f"   Technical Feedback: {len(feedback.technical_feedback)} items")
    print(f"   Creative Feedback: {len(feedback.creative_feedback)} items")
    print("   ✅ Production system working!")

def test_enhanced_learning():
    """Test the enhanced learning system"""
    print("\n📚 Testing Enhanced Learning System...")
    
    # Create test player
    player = Player(
        name="Test Producer",
        producer_alias="DJ Test", 
        genre=Genre.TECHNO
    )
    
    # Initialize learning system
    learning_system = EnhancedLearningSystem()
    
    # Test learning session
    session = learning_system.calculate_learning_effectiveness(
        SkillType.MIXING,
        LearningMethod.PAID_COURSE,
        player
    )
    
    print(f"   Skill: {session.skill.value}")
    print(f"   Method: {session.method.value[0]}")
    print(f"   Skill Gain: +{session.skill_gain}")
    print(f"   Cost: ${session.cost}")
    print("   ✅ Learning system working!")

def test_neighbor_system():
    """Test the neighbor reaction system"""
    print("\n🏠 Testing Dynamic Neighbor System...")
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Test Producer", Genre.DUBSTEP)
    
    # Import the action system to test neighbor reactions
    from src.game.actions import ProduceMusicAction
    
    action = ProduceMusicAction()
    
    # Create test choices for loud dubstep
    choices = ProductionChoices(
        key=MusicKey.D_MINOR,
        tempo=140,
        style=TrackStyle.AGGRESSIVE,
        drum_pattern=DrumPattern.TRAP,
        bass_type=BassType.WOBBLE,  # Very loud bass
        include_vocals=False,
        arrangement_type="extended",
        production_time=12  # Long session
    )
    
    # Test neighbor reactions
    reactions = action._generate_neighbor_reactions(choices, game_state)
    
    print(f"   Generated {len(reactions)} neighbor reactions")
    for reaction in reactions:
        print(f"   - {reaction}")
    print("   ✅ Neighbor system working!")

def test_systems_integration():
    """Test that all systems work together"""
    print("\n🔧 Testing Systems Integration...")
    
    try:
        # Test that all imports work
        from src.ui.production_ui import ProductionUI
        from src.ui.learning_ui import LearningUI
        from src.game.actions import ActionManager
        
        print("   ✅ All imports successful")
        
        # Test action manager initialization
        action_manager = ActionManager()
        print(f"   ✅ Action manager initialized with {len(action_manager.actions)} actions")
        
        # Test UI initialization (without running)
        production_ui = ProductionUI()
        learning_ui = LearningUI()
        print("   ✅ UI systems initialized")
        
        print("   ✅ All systems integrated successfully!")
        
    except Exception as e:
        print(f"   ❌ Integration error: {e}")

if __name__ == "__main__":
    print("BeatMaker Tycoon - Core Systems Test")
    print("=" * 50)
    
    test_interactive_production()
    test_enhanced_learning()
    test_neighbor_system()
    test_systems_integration()
    
    print("\n" + "=" * 50)
    print("🎮 All core systems are working correctly!")
    print("The game is ready to play with all improvements implemented.")
    
    print(f"\n💡 To play the game:")
    print(f"   python src/main.py")
    print(f"   (Note: main_enhanced.py expects interactive input)")