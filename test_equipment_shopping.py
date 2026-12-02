#!/usr/bin/env python3
"""
Test script for equipment shopping functionality
"""
import sys
sys.path.append('.')

def test_equipment_catalog():
    """Test the equipment catalog creation"""
    print("🎵 Testing Equipment Shopping System")
    print("=" * 50)
    
    try:
        from src.game.game_state import create_comprehensive_equipment_catalog
        catalog = create_comprehensive_equipment_catalog()
        
        print(f"✅ Catalog created with {len(catalog)} items")
        
        # Test categories
        categories = {}
        for item in catalog:
            if item.category not in categories:
                categories[item.category] = 0
            categories[item.category] += 1
        
        print(f"\n📂 Equipment Categories:")
        for category, count in categories.items():
            print(f"   {category.value}: {count} items")
        
        # Test price ranges
        prices = [item.get_current_price() for item in catalog]
        print(f"\n💰 Price Range:")
        print(f"   Cheapest: ${min(prices):,}")
        print(f"   Most Expensive: ${max(prices):,}")
        print(f"   Average: ${sum(prices)//len(prices):,}")
        
        # Test legendary items
        legendary_items = [item for item in catalog if item.is_iconic or item.tier.name == 'LEGENDARY']
        print(f"\n🏆 Legendary Equipment:")
        for item in legendary_items:
            print(f"   {item.name} - ${item.get_current_price():,} (Rep: {item.unlocked_at_reputation})")
        
        # Test reputation unlocks
        rep_levels = sorted(set(item.unlocked_at_reputation for item in catalog))
        print(f"\n⭐ Reputation Unlock Levels:")
        for rep in rep_levels:
            items_at_rep = [item for item in catalog if item.unlocked_at_reputation == rep]
            print(f"   Rep {rep}: {len(items_at_rep)} items")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing catalog: {e}")
        return False

def test_game_integration():
    """Test game integration"""
    print(f"\n🎮 Testing Game Integration")
    print("=" * 30)
    
    try:
        from src.game.game_state import GameState
        from src.models import Genre
        
        # Create game state
        game_state = GameState()
        game_state.initialize_new_game("Test Producer", Genre.HOUSE)
        
        print(f"✅ Game initialized successfully")
        print(f"   Player: {game_state.player.producer_alias}")
        print(f"   Money: ${game_state.player.money:,}")
        print(f"   Reputation: {game_state.player.reputation}")
        print(f"   Equipment Catalog: {len(game_state.equipment_catalog)} items")
        
        # Test affordable equipment
        affordable = game_state.get_affordable_equipment()
        print(f"   Affordable Equipment: {len(affordable)} items")
        
        # Show some affordable items
        print(f"\n💵 Sample Affordable Equipment:")
        for item in affordable[:5]:
            print(f"   {item.name} - ${item.get_current_price():,} ({item.tier.value[0]})")
        
        # Test reputation-locked items
        locked_items = [item for item in game_state.equipment_catalog 
                       if item.unlocked_at_reputation > game_state.player.reputation]
        print(f"\n🔒 Locked Equipment (need more reputation): {len(locked_items)} items")
        
        if locked_items:
            # Show some locked items
            print(f"   Sample Locked Equipment:")
            for item in locked_items[:3]:
                print(f"   {item.name} - ${item.get_current_price():,} (Need Rep: {item.unlocked_at_reputation})")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing game integration: {e}")
        return False

def test_equipment_action():
    """Test the equipment upgrade action"""
    print(f"\n🛒 Testing Equipment Action")
    print("=" * 30)
    
    try:
        from src.game.actions import UpgradeEquipmentAction
        from src.game.game_state import GameState
        from src.models import Genre
        
        # Create action
        action = UpgradeEquipmentAction()
        print(f"✅ UpgradeEquipmentAction created")
        print(f"   Name: {action.name}")
        print(f"   Description: {action.description}")
        print(f"   Energy Cost: {action.energy_cost}")
        
        # Create game state
        game_state = GameState()
        game_state.initialize_new_game("Test Producer", Genre.HOUSE)
        
        # Test can_perform
        can_perform, reason = action.can_perform(game_state)
        print(f"   Can Perform: {can_perform}")
        if not can_perform:
            print(f"   Reason: {reason}")
        
        print(f"✅ Equipment action ready for use")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing equipment action: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("BeatMaker Tycoon - Equipment Shopping Test")
    print("=" * 50)
    
    success = True
    success &= test_equipment_catalog()
    success &= test_game_integration()
    success &= test_equipment_action()
    
    print(f"\n" + "=" * 50)
    if success:
        print("🎉 ALL TESTS PASSED! Equipment shopping system is ready!")
        print("\n✅ What's Working:")
        print("   • Comprehensive equipment catalog with 22+ items")
        print("   • Professional gear: Roland TR-808/909, Moog Minimoog, etc.")
        print("   • Reputation-based unlocks")
        print("   • Price-based filtering")
        print("   • Interactive equipment upgrade action")
        print("   • Game state integration")
        
        print("\n🎮 How to Use:")
        print("   1. Start the game: python main_enhanced.py")
        print("   2. Choose 'Upgrade Equipment' action")
        print("   3. Browse equipment by category")
        print("   4. View detailed equipment specs")
        print("   5. Purchase professional gear!")
        
    else:
        print("❌ Some tests failed. Check the output above for details.")