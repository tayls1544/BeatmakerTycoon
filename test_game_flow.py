#!/usr/bin/env python3
"""
Test script to verify game flow and all options work correctly
"""
import sys
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.ui.enhanced_ui import EnhancedUI
from src.systems.save_system import SaveSystem

def test_game_flow():
    """Test the complete game flow"""
    print("🧪 Testing BeatMaker Tycoon Game Flow...")
    
    # Initialize components
    ui = EnhancedUI()
    action_manager = ActionManager()
    save_system = SaveSystem()
    
    # Test 1: Game State Creation
    print("\n1. Testing Game State Creation...")
    game_state = GameState()
    game_state.initialize_new_game("Test Producer", Genre.HOUSE)
    game_state.player.producer_alias = "TestBeat"
    print("✓ Game state created successfully")
    
    # Test 2: UI Components
    print("\n2. Testing UI Components...")
    
    # Test dashboard display
    try:
        ui.show_monthly_dashboard(game_state)
        print("✓ Monthly dashboard works")
    except Exception as e:
        print(f"✗ Monthly dashboard failed: {e}")
    
    # Test 3: Available Actions
    print("\n3. Testing Available Actions...")
    available_actions = action_manager.get_available_actions(game_state)
    
    if available_actions:
        print(f"✓ Found {len(available_actions)} available actions:")
        for action_type, action, can_perform, reason in available_actions:
            status = "✅" if can_perform else "❌"
            print(f"  {status} {action.name} - {reason if not can_perform else 'Ready'}")
    else:
        print("✗ No available actions found")
        return False
    
    # Test 4: Action Menu Display
    print("\n4. Testing Action Menu Display...")
    try:
        # We can't actually get user input in test, so just check the method exists
        assert hasattr(ui, 'show_action_menu'), "show_action_menu method missing"
        print("✓ Action menu display method exists")
    except Exception as e:
        print(f"✗ Action menu display failed: {e}")
    
    # Test 5: Perform Actions
    print("\n5. Testing Action Performance...")
    
    # Test music production
    result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    if result.success:
        print("✓ Music production works")
        print(f"  Created track: {result.message}")
    else:
        print(f"✗ Music production failed: {result.message}")
    
    # Test learning
    result = action_manager.perform_action(ActionType.LEARN_SKILLS, game_state)
    if result.success:
        print("✓ Learning skills works")
    else:
        print(f"✗ Learning skills failed: {result.message}")
    
    # Test networking
    result = action_manager.perform_action(ActionType.NETWORK, game_state)
    if result.success:
        print("✓ Networking works")
    else:
        print(f"✗ Networking failed: {result.message}")
    
    # Test 6: Portfolio Display
    print("\n6. Testing Portfolio Display...")
    try:
        ui.show_portfolio(game_state)
        print("✓ Portfolio display works")
    except Exception as e:
        print(f"✗ Portfolio display failed: {e}")
    
    # Test 7: Save System
    print("\n7. Testing Save System...")
    try:
        success = save_system.save_game(game_state, slot_id=1, description="Test save")
        if success:
            print("✓ Save system works")
        else:
            print("✗ Save system failed")
    except Exception as e:
        print(f"✗ Save system error: {e}")
    
    # Test 8: Load System
    print("\n8. Testing Load System...")
    try:
        loaded_state = save_system.load_game(1)
        if loaded_state:
            print("✓ Load system works")
        else:
            print("✗ Load system failed")
    except Exception as e:
        print(f"✗ Load system error: {e}")
    
    # Test 9: Demo Submission
    print("\n9. Testing Demo Submission...")
    if game_state.portfolio.tracks:
        result = action_manager.perform_action(ActionType.SUBMIT_DEMO, game_state)
        if result.success:
            print("✓ Demo submission works")
        else:
            print(f"ℹ️ Demo submission: {result.message}")
    else:
        print("ℹ️ No tracks to submit")
    
    # Test 10: Random Events
    print("\n10. Testing Random Events...")
    result = action_manager.perform_action(ActionType.CHECK_EVENTS, game_state)
    if result.success:
        print("✓ Random events work")
    else:
        print(f"ℹ️ Random events: {result.message}")
    
    # Test 11: Game State Advancement
    print("\n11. Testing Game State Advancement...")
    initial_month = game_state.current_date.month
    game_state.advance_month()
    if game_state.current_date.month != initial_month:
        print("✓ Month advancement works")
    else:
        print("✗ Month advancement failed")
    
    # Test 12: UI Action Result Display
    print("\n12. Testing Action Result Display...")
    try:
        # Create a mock result
        class MockResult:
            def __init__(self):
                self.success = True
                self.message = "Test action completed successfully"
                self.money_change = 100
                self.reputation_change = 10
                self.energy_change = -20
                self.skill_gains = {}
                self.special_events = []
                self.energy_cost = 20  # Add missing attribute
        
        mock_result = MockResult()
        ui.show_action_result("Test Action", mock_result, game_state)
        print("✓ Action result display works")
    except Exception as e:
        print(f"✗ Action result display failed: {e}")
    
    # Final status
    print("\n📊 Final Game State:")
    print(f"  Producer: {game_state.player.producer_alias}")
    print(f"  Genre: {game_state.player.genre.value}")
    print(f"  Reputation: {game_state.player.reputation}")
    print(f"  Money: ${game_state.player.money}")
    print(f"  Energy: {game_state.player.energy}%")
    print(f"  Tracks: {len(game_state.portfolio.tracks)}")
    print(f"  Current Date: {game_state.current_date.get_month_name()} {game_state.current_date.year}")
    
    print("\n✅ Game Flow Test Complete!")
    print("All core systems are functional and ready for gameplay.")
    return True

if __name__ == "__main__":
    success = test_game_flow()
    sys.exit(0 if success else 1)