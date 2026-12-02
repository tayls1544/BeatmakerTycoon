#!/usr/bin/env python3
"""
Demo script showcasing the enhanced UI system with ASCII art
"""
import time
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.ui.enhanced_ui import EnhancedUI

def demo_enhanced_ui():
    """Demo the enhanced UI system"""
    # Create UI system
    ui = EnhancedUI()
    
    print("🎮 BEATMAKER TYCOON - ENHANCED UI DEMO 🎮")
    print("=" * 60)
    input("Press Enter to start the UI demo...")
    
    # Scenario 1: Splash Screen
    print("\n📅 SCENARIO 1: Splash Screen")
    print("─" * 50)
    ui.show_splash_screen()
    
    # Scenario 2: Main Menu
    print("\n📅 SCENARIO 2: Main Menu")
    print("─" * 50)
    menu_options = [
        "New Game",
        "Load Game",
        "Options",
        "Credits",
        "Exit"
    ]
    
    choice = ui.show_main_menu(menu_options)
    print(f"Selected: {menu_options[choice]}")
    input("Press Enter to continue...")
    
    # Scenario 3: Character Creation
    print("\n📅 SCENARIO 3: Character Creation")
    print("─" * 50)
    
    # Test different genres
    test_genres = [Genre.HOUSE, Genre.TECHNO, Genre.TRANCE, Genre.DUBSTEP]
    
    for genre in test_genres:
        ui.show_character_creation(f"DJ {genre.value.split()[0]}", genre)
        time.sleep(1)
    
    # Scenario 4: Game Setup
    print("\n📅 SCENARIO 4: Game Setup and Dashboard")
    print("─" * 50)
    
    # Create game state
    game_state = GameState()
    game_state.initialize_new_game("Bass Master", Genre.DRUM_AND_BASS)
    game_state.player.producer_alias = "LiquidFlow"
    game_state.player.reputation = 750
    game_state.player.money = 3500
    game_state.player.energy = 65
    
    # Add some tracks to portfolio
    action_manager = ActionManager()
    for i in range(3):
        result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
        print(f"Created track {i+1}: {result.message}")
    
    # Show dashboard
    ui.show_monthly_dashboard(game_state)
    input("Press Enter to continue...")
    
    # Scenario 5: Action Menu
    print("\n📅 SCENARIO 5: Action Menu")
    print("─" * 50)
    
    # Get available actions
    available_actions = action_manager.get_available_actions(game_state)
    
    # Show action menu
    action_choice = ui.show_action_menu(available_actions, game_state)
    selected_action = available_actions[action_choice]
    
    print(f"Selected action: {selected_action[1].name}")
    input("Press Enter to continue...")
    
    # Scenario 6: Action Results
    print("\n📅 SCENARIO 6: Action Results")
    print("─" * 50)
    
    # Test different action results
    test_actions = [
        (ActionType.PRODUCE_MUSIC, "Music Production"),
        (ActionType.NETWORK, "Networking"),
        (ActionType.GO_OUT_PARTY, "Party Time"),
        (ActionType.MORNING_REVIEW, "Morning Review")
    ]
    
    for action_type, action_name in test_actions:
        # Make player drunk for party action
        if action_type == ActionType.GO_OUT_PARTY:
            game_state.player.energy = 50  # Ensure enough energy
        
        result = action_manager.perform_action(action_type, game_state)
        if result.success:
            ui.show_action_result(action_name, result, game_state)
        else:
            print(f"Action failed: {result.message}")
            input("Press Enter to continue...")
    
    # Scenario 7: Portfolio View
    print("\n📅 SCENARIO 7: Portfolio View")
    print("─" * 50)
    
    # Add some more variety to portfolio
    game_state.portfolio.tracks[0].quality = 92  # Make one track excellent
    game_state.portfolio.tracks[1].made_while_drunk = True
    game_state.portfolio.tracks[1].quality = 25  # Make drunk track bad
    game_state.portfolio.tracks[2].is_released = True
    
    ui.show_portfolio(game_state)
    
    # Scenario 8: Label Submissions
    print("\n📅 SCENARIO 8: Label Submissions")
    print("─" * 50)
    
    # Submit some demos
    for i in range(2):
        result = action_manager.perform_action(ActionType.SUBMIT_DEMO, game_state)
        if result.success:
            print(f"Submitted demo {i+1}: {result.message}")
        else:
            print(f"Submission failed: {result.message}")
            break
    
    # Check submissions
    if game_state.active_submissions:
        ui.show_label_submissions(game_state)
    
    # Scenario 9: Different Game States
    print("\n📅 SCENARIO 9: Different Game States")
    print("─" * 50)
    
    # Test low energy state
    game_state.player.energy = 15
    ui.show_notification("Low energy detected!", "warning")
    
    # Test drunk state
    game_state.player.drink_alcohol(60)
    ui.show_notification(f"Player is now {game_state.player.get_sobriety_description()}", "info")
    
    # Test high reputation
    game_state.player.reputation = 4500
    ui.show_notification("High reputation achieved!", "success")
    
    # Show updated dashboard
    ui.show_monthly_dashboard(game_state)
    input("Press Enter to continue...")
    
    # Scenario 10: Loading and Animations
    print("\n📅 SCENARIO 10: Loading and Animations")
    print("─" * 50)
    
    ui.show_loading("Processing beats", 2.0)
    ui.show_loading("Mastering track", 1.5)
    ui.show_loading("Submitting to labels", 1.0)
    
    # Text animation
    ui.animate_text("🎵 The beats are flowing...", 0.1)
    ui.animate_text("🎧 Your sound is evolving...", 0.05)
    
    # Scenario 11: Different Notifications
    print("\n📅 SCENARIO 11: Notification System")
    print("─" * 50)
    
    notifications = [
        ("Track completed successfully!", "success"),
        ("Low energy warning", "warning"),
        ("Demo rejected by label", "error"),
        ("New equipment available", "info")
    ]
    
    for message, style in notifications:
        ui.show_notification(message, style)
        time.sleep(0.5)
    
    # Scenario 12: Game Over Screens
    print("\n📅 SCENARIO 12: Game Over Screens")
    print("─" * 50)
    
    # Success ending
    final_stats_success = {
        "Final Reputation": "5,000+ (International Star)",
        "Total Tracks": "25",
        "Labels Signed": "5",
        "Total Earnings": "$500,000",
        "Months Played": "24"
    }
    
    ui.show_game_over(True, final_stats_success)
    
    # Failure ending
    final_stats_failure = {
        "Final Reputation": "50 (Still Unknown)",
        "Total Tracks": "8",
        "Labels Signed": "0",
        "Total Earnings": "$200",
        "Months Played": "6"
    }
    
    ui.show_game_over(False, final_stats_failure)
    
    # Scenario 13: Credits
    print("\n📅 SCENARIO 13: Credits")
    print("─" * 50)
    
    ui.show_credits()
    
    # Scenario 14: Genre-Specific Themes
    print("\n📅 SCENARIO 14: Genre-Specific Themes")
    print("─" * 50)
    
    # Test different genres
    test_genres_full = [
        Genre.HOUSE,
        Genre.TECHNO,
        Genre.TRANCE,
        Genre.DUBSTEP,
        Genre.DRUM_AND_BASS,
        Genre.PROGRESSIVE_HOUSE,
        Genre.TECH_HOUSE,
        Genre.FUTURE_BASS
    ]
    
    for genre in test_genres_full:
        print(f"\nTesting {genre.value}:")
        game_state.player.genre = genre
        ui.show_character_creation(f"Producer {genre.value}", genre)
        time.sleep(1)
    
    # Final Summary
    print("\n" + "=" * 60)
    print("🎯 ENHANCED UI DEMO COMPLETE!")
    print("=" * 60)
    
    summary = """
    ✅ Features Demonstrated:
    • 🎨 ASCII art and visual elements
    • 🎮 Interactive menus and navigation
    • 📊 Rich data visualization
    • 🎵 Genre-specific themes
    • 🎭 Character creation system
    • 📱 Dashboard and status displays
    • 🎯 Action selection and feedback
    • 📈 Portfolio and submission tracking
    • 🎲 Loading animations and effects
    • 🔔 Notification system
    • 🏆 Game over screens
    • 🎬 Credits and information displays
    
    The enhanced UI system provides:
    • Rich visual feedback
    • Intuitive navigation
    • Immersive game experience
    • Genre-specific atmosphere
    • Professional presentation
    • Accessibility and clarity
    """
    
    print(summary)
    print("\nThe UI system transforms BeatMaker Tycoon from a simple")
    print("text game into a visually engaging experience!")
    print("=" * 60)

if __name__ == "__main__":
    demo_enhanced_ui()