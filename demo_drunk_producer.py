#!/usr/bin/env python3
"""
Demo script showcasing the drunk producer humor system
"""
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.drunk_producer import DrunkProductionSystem

def demo_drunk_producer():
    """Demo the drunk producer system with humorous scenarios"""
    print("=" * 60)
    print("🍺 BEATMAKER TYCOON - DRUNK PRODUCER DEMO 🍺")
    print("=" * 60)
    print("Experience the authentic pain of 3am post-club production!")
    print()
    
    # Create a techno producer (most prone to drunk disasters)
    game_state = GameState()
    game_state.initialize_new_game("Hans Zimmer Jr.", Genre.TECHNO)
    game_state.player.producer_alias = "DarkTechno_3AM"
    
    action_manager = ActionManager()
    
    print(f"Meet {game_state.player.producer_alias}, aspiring {game_state.player.genre.value} producer!")
    print(f"Starting state: {game_state.player.get_sobriety_description()}")
    print()
    
    # Scenario 1: The Pub Session
    print("📅 SCENARIO 1: After a long day, you hit the local pub...")
    print("─" * 50)
    
    # Go to pub
    result = action_manager.perform_action(ActionType.GO_OUT_PARTY, game_state)
    print(f"🍺 {result.message}")
    for event in result.special_events[:3]:  # Show first 3 events
        print(f"   • {event}")
    
    print(f"\n🌙 You stumble home at 3am, {game_state.player.get_sobriety_description().lower()}...")
    print(f"💡 But you have a 'brilliant' idea for a track!")
    print()
    
    # Scenario 2: The Drunk Production Session
    print("📅 SCENARIO 2: 3am production session begins...")
    print("─" * 50)
    
    result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    print(f"🎵 {result.message}")
    
    # Get the track that was made
    drunk_track = game_state.portfolio.tracks[-1]
    print(f"🎼 Track created: '{drunk_track.title}'")
    print(f"😵 Your drunk masterpiece rated: {drunk_track.quality}/100")
    print()
    
    # Show the hilarious drunk production events
    print("🎪 What happened during production:")
    for event in result.special_events:
        print(f"   • {event}")
    
    if game_state.player.neighbor_complaints > 0:
        print(f"\n🏠 Mrs. Henderson complaints: {game_state.player.neighbor_complaints}")
    
    print(f"\n🤢 You pass out with hangover level: {game_state.player.hangover_level}/100")
    print(f"😴 ({game_state.player.get_hangover_description()})")
    print()
    
    # Scenario 3: The Morning After
    print("📅 SCENARIO 3: Next morning - time for the review...")
    print("─" * 50)
    
    # Simulate some time passing
    game_state.player.sober_up(40)  # Partially sober up
    
    print(f"☀️ You wake up {game_state.player.get_sobriety_description().lower()}")
    print(f"🎧 Time to listen to last night's 'masterpiece'...")
    
    result = action_manager.perform_action(ActionType.MORNING_REVIEW, game_state)
    print(f"🌅 {result.message}")
    print()
    
    print("💭 The cold, harsh reality:")
    for event in result.special_events:
        print(f"   • {event}")
    
    print()
    
    # Show some more drunk track examples
    print("🎵 OTHER DRUNK TECHNO MASTERPIECES:")
    print("─" * 50)
    
    drunk_system = DrunkProductionSystem()
    
    for i in range(5):
        title = drunk_system.get_drunk_track_title(Genre.TECHNO)
        event = drunk_system.get_drunk_production_event(Genre.TECHNO)
        quality = 100 - drunk_system.calculate_drunk_quality_penalty(20)  # Very drunk
        print(f"🎼 '{title}' (Quality: {quality}/100)")
        print(f"   💀 {event}")
        print()
    
    # Show genre-specific disasters
    print("🌍 GENRE-SPECIFIC DRUNK DISASTERS:")
    print("─" * 50)
    
    genres_and_disasters = [
        (Genre.HOUSE, "Your soulful house track now sounds like robots having an argument"),
        (Genre.TRANCE, "Your uplifting trance is more depressing than a funeral march"),
        (Genre.DUBSTEP, "Your drop is so heavy it broke the laws of physics"),
        (Genre.FUTURE_BASS, "Your melodic future bass sounds like the past having a breakdown")
    ]
    
    for genre, disaster in genres_and_disasters:
        print(f"🎚️ {genre.value}: {disaster}")
    
    print()
    
    # Final stats
    print("📊 FINAL DAMAGE REPORT:")
    print("─" * 50)
    print(f"🍺 Current sobriety: {game_state.player.sobriety_level}/100 ({game_state.player.get_sobriety_description()})")
    print(f"🤢 Hangover level: {game_state.player.hangover_level}/100 ({game_state.player.get_hangover_description()})")
    print(f"🎵 Drunk tracks made: {game_state.player.drunk_tracks_made}")
    print(f"😤 Neighbor complaints: {game_state.player.neighbor_complaints}")
    print(f"💰 Money spent on drinks: ${result.money_change if 'money_change' in result.__dict__ else 100}")
    
    print()
    print("🎭 CONCLUSION:")
    print("─" * 50)
    print("The drunk producer system captures the authentic (and hilarious)")
    print("reality of music production life. Every late-night session tells")
    print("a story, and sometimes that story is 'Industrial_Accident_140bpm'")
    print("being played at 3am to very unhappy neighbors.")
    print()
    print("Remember: Real producers know when to stop producing.")
    print("But the game is more fun when they don't! 🍺🎵")
    print("=" * 60)

if __name__ == "__main__":
    demo_drunk_producer()