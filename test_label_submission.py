#!/usr/bin/env python3
"""
Test script for label submission system
"""
from src.models import Genre, Track
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.label_submission import LabelSubmissionSystem
from src.ui.label_ui import LabelUI

def test_label_submission():
    """Test the label submission system"""
    print("Testing Label Submission System...")
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Test Producer", Genre.HOUSE)
    game_state.player.producer_alias = "HouseHead"
    game_state.player.reputation = 600  # Mid-level reputation
    
    # Create action manager
    action_manager = ActionManager()
    submission_system = LabelSubmissionSystem()
    
    # Test 1: Create a decent track
    print("\n1. Creating a test track...")
    production_result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    print(f"✓ Production result: {production_result.success}")
    
    if game_state.portfolio.tracks:
        track = game_state.portfolio.tracks[-1]
        print(f"  Track: '{track.title}' (Quality: {track.quality})")
    
    # Test 2: Check available labels
    print("\n2. Checking available labels...")
    suitable_labels = submission_system.get_label_recommendations(
        game_state.player, game_state.available_labels
    )
    print(f"✓ Found {len(suitable_labels)} suitable labels")
    
    for label in suitable_labels[:3]:
        print(f"  • {label.name} (Tier {label.tier.value}, need {label.min_reputation} rep)")
    
    # Test 3: Submit demo
    print("\n3. Testing demo submission...")
    if game_state.portfolio.tracks:
        submission_result = action_manager.perform_action(ActionType.SUBMIT_DEMO, game_state)
        print(f"✓ Submission result: {submission_result.success}")
        print(f"  Message: {submission_result.message}")
        print(f"  Cost: ${abs(submission_result.money_change)}")
        
        for event in submission_result.special_events:
            print(f"  Event: {event}")
    
    # Test 4: Check submission statistics
    print("\n4. Checking submission statistics...")
    stats = submission_system.get_submission_statistics(game_state.active_submissions)
    print(f"✓ Total submissions: {stats['total']}")
    print(f"  Pending: {stats['pending']}")
    print(f"  Success rate: {stats['success_rate']:.1f}%")
    
    # Test 5: Simulate label responses
    print("\n5. Simulating label responses...")
    for submission in game_state.active_submissions:
        if submission.status == "pending":
            # Find the label and track
            label = next((l for l in game_state.available_labels if l.name == submission.label_name), None)
            track = next((t for t in game_state.portfolio.tracks if t.title == submission.track_title), None)
            
            if label and track:
                updated_submission = submission_system.process_submission_response(
                    submission, label, track, game_state.player
                )
                print(f"  {label.name}: {updated_submission.response.value}")
                print(f"    Feedback: {updated_submission.feedback}")
                
                if updated_submission.advance_offered:
                    print(f"    Advance: ${updated_submission.advance_offered:,}")
    
    # Test 6: Test drunk track submission
    print("\n6. Testing drunk track submission...")
    
    # Make player drunk and create a terrible track
    game_state.player.drink_alcohol(80)  # Get very drunk
    drunk_production = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    
    if game_state.portfolio.tracks:
        drunk_track = game_state.portfolio.tracks[-1]
        print(f"  Drunk track: '{drunk_track.title}' (Quality: {drunk_track.quality})")
        
        # Try to submit drunk track
        drunk_submission = action_manager.perform_action(ActionType.SUBMIT_DEMO, game_state)
        print(f"  Drunk submission result: {drunk_submission.success}")
        
        # Simulate response to drunk track
        if game_state.active_submissions:
            latest_submission = game_state.active_submissions[-1]
            label = next((l for l in game_state.available_labels if l.name == latest_submission.label_name), None)
            
            if label:
                updated_submission = submission_system.process_submission_response(
                    latest_submission, label, drunk_track, game_state.player
                )
                print(f"  Response to drunk track: {updated_submission.response.value}")
                print(f"  Brutal feedback: {updated_submission.feedback}")
    
    # Test 7: Industry buzz simulation
    print("\n7. Testing industry buzz...")
    if game_state.portfolio.tracks:
        good_track = max(game_state.portfolio.tracks, key=lambda t: t.quality)
        buzz_events = submission_system.simulate_industry_buzz(good_track, game_state.player)
        
        for event in buzz_events:
            print(f"  • {event}")
    
    print(f"\nFinal player state:")
    print(f"  Reputation: {game_state.player.reputation}")
    print(f"  Money: ${game_state.player.money}")
    print(f"  Tracks: {len(game_state.portfolio.tracks)}")
    print(f"  Submissions: {len(game_state.active_submissions)}")
    
    print("\nLabel Submission System Test Complete!")

if __name__ == "__main__":
    test_label_submission()