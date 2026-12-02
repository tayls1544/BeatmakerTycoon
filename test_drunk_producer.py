#!/usr/bin/env python3
"""
Test script for drunk producer system
"""
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.drunk_producer import DrunkProductionSystem

def test_drunk_producer():
    """Test the drunk producer system"""
    print("Testing Drunk Producer System...")
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Test Producer", Genre.TECHNO)
    game_state.player.producer_alias = "DrunkBeatMaker"
    
    # Create action manager
    action_manager = ActionManager()
    
    # Test 1: Go out partying
    print("\n1. Testing party action...")
    party_result = action_manager.perform_action(ActionType.GO_OUT_PARTY, game_state)
    print(f"✓ Party result: {party_result.success}")
    print(f"  Message: {party_result.message}")
    print(f"  Sobriety after party: {game_state.player.sobriety_level}/100 ({game_state.player.get_sobriety_description()})")
    for event in party_result.special_events:
        print(f"  Event: {event}")
    
    # Test 2: Produce music while drunk
    print("\n2. Testing drunk music production...")
    production_result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    print(f"✓ Production result: {production_result.success}")
    print(f"  Message: {production_result.message}")
    print(f"  Hangover level: {game_state.player.hangover_level}/100 ({game_state.player.get_hangover_description()})")
    
    # Check the track that was made
    if game_state.portfolio.tracks:
        track = game_state.portfolio.tracks[-1]
        print(f"  Track made: '{track.title}' (Quality: {track.quality})")
        print(f"  Made while drunk: {track.made_while_drunk}")
        if track.made_while_drunk:
            print(f"  Drunk level when made: {track.drunk_level_when_made}")
    
    for event in production_result.special_events:
        print(f"  Event: {event}")
    
    # Test 3: Morning after review
    print("\n3. Testing morning after review...")
    if game_state.portfolio.tracks and game_state.portfolio.tracks[-1].made_while_drunk:
        review_result = action_manager.perform_action(ActionType.MORNING_REVIEW, game_state)
        print(f"✓ Review result: {review_result.success}")
        print(f"  Message: {review_result.message}")
        for event in review_result.special_events:
            print(f"  Event: {event}")
    
    # Test 4: Drunk system components
    print("\n4. Testing drunk system components...")
    drunk_system = DrunkProductionSystem()
    
    # Test track titles
    drunk_title = drunk_system.get_drunk_track_title(Genre.TECHNO)
    print(f"✓ Drunk techno title: {drunk_title}")
    
    # Test events
    drunk_event = drunk_system.get_drunk_production_event(Genre.TECHNO)
    print(f"✓ Drunk production event: {drunk_event}")
    
    # Test quality penalties
    penalty = drunk_system.calculate_drunk_quality_penalty(20)  # Very drunk
    print(f"✓ Quality penalty at 20 sobriety: -{penalty}")
    
    print(f"\nFinal player state:")
    print(f"  Sobriety: {game_state.player.sobriety_level}/100")
    print(f"  Hangover: {game_state.player.hangover_level}/100")
    print(f"  Drunk tracks made: {game_state.player.drunk_tracks_made}")
    print(f"  Neighbor complaints: {game_state.player.neighbor_complaints}")
    
    print("\nDrunk Producer System Test Complete!")

if __name__ == "__main__":
    test_drunk_producer()