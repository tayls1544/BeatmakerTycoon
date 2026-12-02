#!/usr/bin/env python3
"""
Demo script showcasing the random events system
"""
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.random_events import RandomEventSystem, EventTrigger

def demo_random_events():
    """Demo the random events system"""
    print("=" * 60)
    print("🎲 BEATMAKER TYCOON - RANDOM EVENTS DEMO 🎲")
    print("=" * 60)
    print("Experience the dopamine hits that keep you coming back!")
    print()
    
    # Create a techno producer
    game_state = GameState()
    game_state.initialize_new_game("Max Voltage", Genre.TECHNO)
    game_state.player.producer_alias = "VoltageMax"
    
    action_manager = ActionManager()
    event_system = RandomEventSystem()
    
    print(f"Meet {game_state.player.producer_alias}, aspiring {game_state.player.genre.value} producer!")
    print(f"Starting reputation: {game_state.player.reputation}")
    print(f"Starting money: ${game_state.player.money}")
    print()
    
    # Scenario 1: Early career - small wins and setbacks
    print("📅 SCENARIO 1: Early Career Struggles...")
    print("─" * 50)
    
    # Create some tracks and trigger events
    for i in range(3):
        print(f"\n🎵 Month {i+1}: Producing music...")
        result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
        print(f"   {result.message}")
        
        # Show special events (including random events)
        for event in result.special_events:
            print(f"   • {event}")
    
    print(f"\n📊 After 3 months: Reputation {game_state.player.reputation}, Money ${game_state.player.money}")
    print()
    
    # Scenario 2: Building momentum - checking events regularly
    print("📅 SCENARIO 2: Building Momentum...")
    print("─" * 50)
    
    # Boost reputation to trigger better events
    game_state.player.reputation = 800
    print(f"📈 Reputation boosted to {game_state.player.reputation} (mid-level)")
    
    # Check for events multiple times
    for i in range(5):
        print(f"\n🔍 Event Check #{i+1}:")
        result = action_manager.perform_action(ActionType.CHECK_EVENTS, game_state)
        print(f"   {result.message}")
        
        for event in result.special_events:
            print(f"   • {event}")
        
        if result.money_change != 0:
            print(f"   💰 Money change: ${result.money_change:+}")
        if result.reputation_change != 0:
            print(f"   🌟 Reputation change: {result.reputation_change:+}")
    
    print(f"\n📊 Current stats: Reputation {game_state.player.reputation}, Money ${game_state.player.money}")
    print()
    
    # Scenario 3: High-level events and jackpots
    print("📅 SCENARIO 3: High-Level Opportunities...")
    print("─" * 50)
    
    # Boost to high reputation for jackpot events
    game_state.player.reputation = 2500
    print(f"🚀 Reputation boosted to {game_state.player.reputation} (high-level)")
    
    # Create a high-quality track
    result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    if game_state.portfolio.tracks:
        track = game_state.portfolio.tracks[-1]
        track.quality = 95  # Force high quality
        print(f"🎵 Created masterpiece: '{track.title}' (Quality: {track.quality}/100)")
    
    # Check for events - higher chance of big wins
    for i in range(10):
        print(f"\n🎰 High-stakes event check #{i+1}:")
        result = action_manager.perform_action(ActionType.CHECK_EVENTS, game_state)
        
        # Look for big events
        big_events = [e for e in result.special_events if any(word in e for word in ['VIRAL', 'BBC', 'Radio', 'TikTok', 'JACKPOT', 'BREAKTHROUGH'])]
        
        if big_events:
            print(f"   🎉 BIG EVENT: {result.message}")
            for event in big_events:
                print(f"   🔥 {event}")
        else:
            print(f"   {result.message}")
            # Show first event if any
            if result.special_events:
                print(f"   • {result.special_events[0]}")
        
        if result.money_change > 100:
            print(f"   💰 Big money gain: ${result.money_change:+}")
        if result.reputation_change > 20:
            print(f"   🌟 Big reputation gain: {result.reputation_change:+}")
    
    print(f"\n📊 Final stats: Reputation {game_state.player.reputation}, Money ${game_state.player.money}")
    print()
    
    # Scenario 4: Demonstrate near-miss addiction mechanics
    print("📅 SCENARIO 4: Near-Miss Addiction Mechanics...")
    print("─" * 50)
    
    # Reset and demonstrate near-miss system
    game_state.player.reputation = 1000
    event_system_demo = RandomEventSystem()
    
    # Manually trigger some near-misses
    print("🎯 Simulating the psychology of 'almost making it'...")
    
    near_miss_events = []
    for i in range(3):
        events = event_system_demo.trigger_events(
            EventTrigger.LABEL_SUBMISSION,
            game_state.player,
            game_state.portfolio.tracks[-1] if game_state.portfolio.tracks else None
        )
        
        for event in events:
            if event.event_type.value == "near_miss":
                near_miss_events.append(event)
                print(f"   😫 Near Miss {i+1}: {event.description}")
    
    print(f"\n🧠 Near-miss streak: {event_system_demo.near_miss_streak}")
    print("   (This increases probability of future wins - addiction mechanics!)")
    
    # Now check for wins with boosted probability
    print("\n🎰 Checking for wins with boosted probability...")
    for i in range(5):
        events = event_system_demo.trigger_events(
            EventTrigger.MONTHLY_TICK,
            game_state.player
        )
        
        for event in events:
            if event.event_type.value in ["small_win", "medium_win", "big_win"]:
                print(f"   🎉 WIN: {event.title} - {event.description}")
                print(f"   💰 Reward: ${event.money_change}, Rep: +{event.reputation_change}")
                break
        else:
            print(f"   ⏰ Check {i+1}: No wins yet...")
    
    print()
    
    # Scenario 5: Event statistics and history
    print("📅 SCENARIO 5: Event Statistics...")
    print("─" * 50)
    
    stats = event_system_demo.get_event_statistics()
    print(f"📊 Event History Statistics:")
    print(f"   Total Events: {stats['total_events']}")
    print(f"   Total Money Gained: ${stats['total_money_gained']:+}")
    print(f"   Total Reputation Gained: {stats['total_reputation_gained']:+}")
    print(f"   Near-Miss Streak: {stats['near_miss_streak']}")
    print(f"   Last Jackpot: {stats['last_jackpot'] or 'Never'}")
    print()
    
    if stats['event_types']:
        print("📈 Event Type Breakdown:")
        for event_type, count in stats['event_types'].items():
            print(f"   {event_type}: {count} times")
    
    print()
    
    # Scenario 6: Reputation milestone events
    print("📅 SCENARIO 6: Reputation Milestone Events...")
    print("─" * 50)
    
    milestones = [1000, 2500, 5000]
    for milestone in milestones:
        print(f"\n🏆 Reaching {milestone} reputation milestone...")
        
        milestone_events = event_system_demo.trigger_events(
            EventTrigger.REPUTATION_MILESTONE,
            game_state.player,
            context={"milestone": milestone}
        )
        
        for event in milestone_events:
            print(f"   🎯 {event.title}: {event.description}")
            print(f"   💰 Reward: ${event.money_change}, Rep: +{event.reputation_change}")
    
    print()
    print("🎭 CONCLUSION:")
    print("─" * 50)
    print("The random events system creates addictive gameplay through:")
    print("• 🎲 Unpredictable rewards (variable ratio reinforcement)")
    print("• 🎯 Near-miss mechanics (increases dopamine for future wins)")
    print("• 📈 Progressive rewards (bigger wins as you advance)")
    print("• 🎰 Frequent small wins (maintain engagement)")
    print("• 💥 Rare jackpot events (create memorable moments)")
    print("• 🔄 Always something to check (compulsive behavior)")
    print()
    print("This system ensures players always have a reason to")
    print("'check one more time' - the core of addiction mechanics!")
    print("=" * 60)

if __name__ == "__main__":
    demo_random_events()