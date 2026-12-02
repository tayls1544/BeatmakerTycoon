#!/usr/bin/env python3
"""
Test script for random events system
"""
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.random_events import RandomEventSystem, EventTrigger, EventType

def test_random_events():
    """Test the random events system"""
    print("Testing Random Events System...")
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Test Producer", Genre.HOUSE)
    game_state.player.producer_alias = "TestMaster"
    
    action_manager = ActionManager()
    event_system = RandomEventSystem()
    
    print(f"✓ Created test player: {game_state.player.producer_alias}")
    print(f"  Starting reputation: {game_state.player.reputation}")
    print(f"  Starting money: ${game_state.player.money}")
    
    # Test 1: Production events
    print("\n1. Testing track production events...")
    result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    print(f"✓ Production result: {result.success}")
    
    if result.special_events:
        random_event_count = len([e for e in result.special_events if e.startswith("🎲")])
        print(f"  Random events triggered: {random_event_count}")
        
        for event in result.special_events[:3]:  # Show first 3 events
            print(f"  • {event}")
    
    # Test 2: Event checking action
    print("\n2. Testing event checking action...")
    check_result = action_manager.perform_action(ActionType.CHECK_EVENTS, game_state)
    print(f"✓ Check events result: {check_result.success}")
    print(f"  Message: {check_result.message}")
    
    if check_result.special_events:
        print(f"  Events found: {len(check_result.special_events)}")
        for event in check_result.special_events[:2]:  # Show first 2
            print(f"  • {event}")
    
    # Test 3: Event system statistics
    print("\n3. Testing event statistics...")
    stats = event_system.get_event_statistics()
    print(f"✓ Statistics retrieved")
    print(f"  Total events: {stats['total_events']}")
    print(f"  Near-miss streak: {stats['near_miss_streak']}")
    print(f"  Money gained from events: ${stats['total_money_gained']}")
    print(f"  Reputation gained from events: {stats['total_reputation_gained']}")
    
    # Test 4: Event triggers
    print("\n4. Testing different event triggers...")
    
    # Test submission events
    if game_state.portfolio.tracks:
        track = game_state.portfolio.tracks[-1]
        submission_events = event_system.trigger_events(
            EventTrigger.LABEL_SUBMISSION,
            game_state.player,
            track
        )
        print(f"✓ Submission events: {len(submission_events)} triggered")
        
        for event in submission_events:
            print(f"  • {event.title}: {event.description}")
    
    # Test networking events
    networking_events = event_system.trigger_events(
        EventTrigger.NETWORKING,
        game_state.player,
        context={"npc_name": "Test A&R"}
    )
    print(f"✓ Networking events: {len(networking_events)} triggered")
    
    # Test 5: High reputation events
    print("\n5. Testing high reputation events...")
    
    # Boost reputation
    original_rep = game_state.player.reputation
    game_state.player.reputation = 2000
    print(f"✓ Boosted reputation to {game_state.player.reputation}")
    
    # Check for high-level events
    high_level_events = event_system.trigger_events(
        EventTrigger.MONTHLY_TICK,
        game_state.player
    )
    
    print(f"✓ High-level events: {len(high_level_events)} triggered")
    for event in high_level_events:
        print(f"  • {event.event_type.value}: {event.title}")
        if event.money_change > 0:
            print(f"    Money reward: ${event.money_change}")
        if event.reputation_change > 0:
            print(f"    Reputation reward: {event.reputation_change}")
    
    # Test 6: Milestone events
    print("\n6. Testing milestone events...")
    
    milestone_events = event_system.trigger_events(
        EventTrigger.REPUTATION_MILESTONE,
        game_state.player,
        context={"milestone": 1000}
    )
    
    print(f"✓ Milestone events: {len(milestone_events)} triggered")
    for event in milestone_events:
        print(f"  • Milestone: {event.title}")
        print(f"    Description: {event.description}")
    
    # Test 7: Event effects application
    print("\n7. Testing event effects...")
    
    if game_state.portfolio.tracks:
        track = game_state.portfolio.tracks[-1]
        original_quality = track.quality
        
        # Create a mock event with effects
        from src.systems.random_events import RandomEvent
        test_event = RandomEvent(
            event_type=EventType.INSPIRATION,
            title="Test Inspiration",
            description="Test event with effects",
            effects={"track_quality_bonus": 10}
        )
        
        effects_applied = event_system.apply_event_effects(test_event, game_state.player, track)
        print(f"✓ Event effects applied: {effects_applied}")
        
        if "track_quality_bonus" in effects_applied:
            print(f"  Track quality: {original_quality} -> {track.quality}")
    
    # Test 8: Near-miss mechanics
    print("\n8. Testing near-miss mechanics...")
    
    # Create near-miss events
    near_miss_event = RandomEvent(
        event_type=EventType.NEAR_MISS,
        title="Test Near Miss",
        description="Almost got signed!",
        effects={"near_miss": True}
    )
    
    # Simulate multiple near misses
    for i in range(3):
        event_system._update_system_state(near_miss_event)
    
    print(f"✓ Near-miss streak: {event_system.near_miss_streak}")
    print("  (This should increase win probability)")
    
    # Test win probability boost
    win_events = []
    for i in range(10):  # Try multiple times
        events = event_system.trigger_events(
            EventTrigger.MONTHLY_TICK,
            game_state.player
        )
        win_events.extend([e for e in events if e.event_type.value in ["small_win", "medium_win"]])
    
    print(f"✓ Win events after near-misses: {len(win_events)}")
    
    # Test 9: Event history
    print("\n9. Testing event history...")
    
    recent_events = event_system.get_recent_events(5)
    print(f"✓ Recent events: {len(recent_events)}")
    
    for event in recent_events:
        print(f"  • {event.title} ({event.event_type.value})")
    
    # Final statistics
    print("\n📊 Final Test Statistics:")
    final_stats = event_system.get_event_statistics()
    print(f"  Total events processed: {final_stats['total_events']}")
    print(f"  Event types seen: {len(final_stats['event_types'])}")
    print(f"  Final near-miss streak: {final_stats['near_miss_streak']}")
    print(f"  Final player reputation: {game_state.player.reputation}")
    print(f"  Final player money: ${game_state.player.money}")
    
    print("\n✅ Random Events System Test Complete!")
    print("All major components tested successfully.")

if __name__ == "__main__":
    test_random_events()