#!/usr/bin/env python3
"""
Test script for the complete game loop
"""
from src.models import Genre
from src.game.game_state import GameState
from src.game.game_loop import GameLoop
from src.game.actions import ActionManager, ActionType

def test_game_loop():
    """Test the game loop system"""
    print("Testing Game Loop System...")
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Test Player", Genre.HOUSE)
    game_state.player.producer_alias = "TestBeats"
    
    # Test action manager
    action_manager = ActionManager()
    
    # Test available actions
    available_actions = action_manager.get_available_actions(game_state)
    print(f"✓ Found {len(available_actions)} available actions")
    
    # Test performing an action
    result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    print(f"✓ Produce music action: {result.success}")
    print(f"  Message: {result.message}")
    
    if result.success:
        print(f"  Track produced! Portfolio now has {game_state.portfolio.total_tracks_produced} tracks")
    
    # Test energy and money systems
    print(f"✓ Energy after action: {game_state.player.energy}/100")
    print(f"✓ Money: ${game_state.player.money}")
    
    # Test skill improvements
    print(f"✓ Composition skill: {game_state.player.skills.composition}")
    
    print("\nGame Loop System Test Complete!")

if __name__ == "__main__":
    test_game_loop()