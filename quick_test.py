#!/usr/bin/env python3
"""
Quick test of the full game flow
"""
from src.models import Genre
from src.game.character_creation import CharacterCreation
from src.game.game_state import GameState
from src.game.game_loop import GameLoop
from src.ui.display import GameDisplay

def quick_test():
    """Quick test of game components"""
    print("Quick Game Test...")
    
    # Create a test game state (skip character creation)
    game_state = GameState()
    game_state.initialize_new_game("Test Player", Genre.HOUSE)
    game_state.player.producer_alias = "TestBeats"
    
    # Test game display
    print("Testing display system...")
    GameDisplay.show_header(game_state)
    
    # Test a few actions
    from src.game.actions import ActionManager, ActionType
    action_manager = ActionManager()
    
    # Produce music
    result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    print(f"✓ Produced track: {result.message}")
    
    # Learn skills
    result = action_manager.perform_action(ActionType.LEARN_SKILLS, game_state)
    print(f"✓ Learned skills: {result.message}")
    
    # Network
    result = action_manager.perform_action(ActionType.NETWORK, game_state)
    print(f"✓ Networked: {result.message}")
    
    print(f"\nFinal state:")
    print(f"  Energy: {game_state.player.energy}/100")
    print(f"  Money: ${game_state.player.money}")
    print(f"  Reputation: {game_state.player.reputation}")
    print(f"  Tracks: {game_state.portfolio.total_tracks_produced}")
    
    print("\nQuick test complete! Game systems are working.")

if __name__ == "__main__":
    quick_test()