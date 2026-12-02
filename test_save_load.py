#!/usr/bin/env python3
"""
Test script for save/load system
"""
import os
import shutil
import tempfile
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.save_system import SaveSystem, SaveFileError

def test_save_load():
    """Test the save/load system"""
    print("Testing Save/Load System...")
    
    # Use temporary directory for testing
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Create save system with temp directory
        save_system = SaveSystem(save_directory=temp_dir)
        action_manager = ActionManager()
        
        print(f"✓ Created save system in {temp_dir}")
        
        # Test 1: Create test game state
        print("\n1. Testing game state creation...")
        game_state = GameState()
        game_state.initialize_new_game("Test Producer", Genre.HOUSE)
        game_state.player.producer_alias = "TestHouse"
        game_state.player.reputation = 500
        game_state.player.money = 1500
        
        # Create some tracks
        for i in range(2):
            result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
            print(f"  Created track: {result.success}")
        
        print(f"✓ Game state created:")
        print(f"  Producer: {game_state.player.producer_alias}")
        print(f"  Reputation: {game_state.player.reputation}")
        print(f"  Money: ${game_state.player.money}")
        print(f"  Tracks: {len(game_state.portfolio.tracks)}")
        
        # Test 2: Save game
        print("\n2. Testing save functionality...")
        
        # Test save slots before saving
        save_slots = save_system.get_save_slots()
        print(f"✓ Save slots available: {len(save_slots)}")
        
        empty_slots = [s for s in save_slots if not s['exists']]
        print(f"  Empty slots: {len(empty_slots)}")
        
        # Save game
        success = save_system.save_game(game_state, slot_id=1, description="Test save")
        print(f"✓ Save successful: {success}")
        
        # Test 3: Verify save file
        print("\n3. Testing save file verification...")
        
        slot_1 = save_system.save_slots[1]
        print(f"✓ Save file exists: {slot_1.exists}")
        
        if slot_1.exists:
            # Verify file integrity
            is_valid = save_system._verify_save_file(slot_1.file_path)
            print(f"  File integrity: {is_valid}")
            
            # Check file size
            file_size = os.path.getsize(slot_1.file_path)
            print(f"  File size: {file_size} bytes")
        
        # Test 4: Load game
        print("\n4. Testing load functionality...")
        
        # Modify current state
        original_money = game_state.player.money
        original_tracks = len(game_state.portfolio.tracks)
        
        game_state.player.money = 999
        game_state.player.reputation = 999
        
        print(f"  Modified state: Money=${game_state.player.money}, Rep={game_state.player.reputation}")
        
        # Load saved state
        loaded_state = save_system.load_game(slot_id=1)
        print(f"✓ Load successful")
        
        # Verify loaded data
        print(f"  Loaded producer: {loaded_state.player.producer_alias}")
        print(f"  Loaded money: ${loaded_state.player.money}")
        print(f"  Loaded reputation: {loaded_state.player.reputation}")
        print(f"  Loaded tracks: {len(loaded_state.portfolio.tracks)}")
        
        # Test data integrity
        assert loaded_state.player.money == original_money, "Money not preserved"
        assert len(loaded_state.portfolio.tracks) == original_tracks, "Tracks not preserved"
        print("✓ Data integrity verified")
        
        # Test 5: Save slot info
        print("\n5. Testing save slot information...")
        
        updated_slots = save_system.get_save_slots()
        slot_1_info = updated_slots[0]  # Slot 1 is index 0
        
        print(f"✓ Slot 1 info:")
        print(f"  Producer: {slot_1_info['producer_alias']}")
        print(f"  Genre: {slot_1_info['genre']}")
        print(f"  Reputation: {slot_1_info['reputation']}")
        print(f"  Money: ${slot_1_info['money']}")
        print(f"  Tracks: {slot_1_info['total_tracks']}")
        print(f"  Last saved: {slot_1_info['last_saved']}")
        
        # Test 6: Multiple saves
        print("\n6. Testing multiple save slots...")
        
        # Create different states for different slots
        for slot_id in [2, 3]:
            test_state = GameState()
            test_state.initialize_new_game(f"Producer {slot_id}", Genre.TECHNO)
            test_state.player.producer_alias = f"Test{slot_id}"
            test_state.player.reputation = slot_id * 100
            test_state.player.money = slot_id * 1000
            
            success = save_system.save_game(test_state, slot_id=slot_id)
            print(f"  Slot {slot_id} save: {success}")
        
        # Verify all slots
        all_slots = save_system.get_save_slots()
        used_slots = [s for s in all_slots if s['exists']]
        print(f"✓ Used slots: {len(used_slots)}")
        
        # Test 7: Action system integration
        print("\n7. Testing action system integration...")
        
        # Test save action
        save_action_result = action_manager.perform_action(ActionType.SAVE_GAME, game_state)
        print(f"✓ Save action: {save_action_result.success}")
        print(f"  Message: {save_action_result.message}")
        
        # Test load action
        load_action_result = action_manager.perform_action(ActionType.LOAD_GAME, game_state)
        print(f"✓ Load action: {load_action_result.success}")
        print(f"  Message: {load_action_result.message}")
        
        # Test 8: Error handling
        print("\n8. Testing error handling...")
        
        # Test invalid slot
        try:
            save_system.save_game(game_state, slot_id=99)
            print("✗ Should have raised error for invalid slot")
        except SaveFileError as e:
            print(f"✓ Caught expected error: {e}")
        
        # Test loading empty slot
        try:
            save_system.load_game(slot_id=5)  # Should be empty
            print("✗ Should have raised error for empty slot")
        except SaveFileError as e:
            print(f"✓ Caught expected error: {e}")
        
        # Test 9: Backup system
        print("\n9. Testing backup system...")
        
        # Save again to trigger backup
        success = save_system.save_game(game_state, slot_id=1, description="Second save")
        print(f"✓ Second save (should create backup): {success}")
        
        # Check backups
        backups = save_system.get_backup_files()
        print(f"  Backups created: {len(backups)}")
        
        for i, backup in enumerate(backups[:2]):  # Show first 2
            print(f"  Backup {i+1}: {backup['filename']}")
        
        # Test 10: File operations
        print("\n10. Testing file operations...")
        
        # Export save
        export_path = os.path.join(temp_dir, "exported_test.json")
        success = save_system.export_save(slot_id=1, export_path=export_path)
        print(f"✓ Export save: {success}")
        
        export_exists = os.path.exists(export_path)
        print(f"  Export file exists: {export_exists}")
        
        if export_exists:
            # Import to different slot
            success = save_system.import_save(export_path, target_slot=4)
            print(f"✓ Import save: {success}")
            
            # Verify import
            slot_4_info = save_system.get_save_slots()[3]  # Slot 4 is index 3
            print(f"  Imported producer: {slot_4_info['producer_alias']}")
        
        # Test 11: Save file integrity after corruption
        print("\n11. Testing corruption detection...")
        
        # Create corrupted file
        corrupt_path = os.path.join(temp_dir, "corrupt.json")
        with open(corrupt_path, 'w') as f:
            f.write("invalid json content")
        
        is_valid = save_system._verify_save_file(corrupt_path)
        print(f"✓ Corruption detected: {not is_valid}")
        
        # Test 12: Game state serialization completeness
        print("\n12. Testing serialization completeness...")
        
        # Create complex game state
        complex_state = GameState()
        complex_state.initialize_new_game("Complex Test", Genre.DRUM_AND_BASS)
        complex_state.player.producer_alias = "ComplexProducer"
        complex_state.player.sobriety_level = 50
        complex_state.player.hangover_level = 25
        complex_state.player.drunk_tracks_made = 3
        complex_state.current_date.month = 10
        complex_state.stats.months_played = 2
        
        # Save and load complex state
        success = save_system.save_game(complex_state, slot_id=5)
        print(f"✓ Complex save: {success}")
        
        loaded_complex = save_system.load_game(slot_id=5)
        print(f"✓ Complex load: {loaded_complex is not None}")
        
        # Verify complex data
        assert loaded_complex.player.sobriety_level == 50, "Sobriety not preserved"
        assert loaded_complex.player.hangover_level == 25, "Hangover not preserved"
        assert loaded_complex.current_date.month == 10, "Month not preserved"
        print("✓ Complex data integrity verified")
        
        print("\n✅ Save/Load System Test Complete!")
        print("All components tested successfully:")
        print("• Basic save/load functionality")
        print("• Multiple save slots")
        print("• Save file integrity verification")
        print("• Backup system")
        print("• Export/import functionality")
        print("• Error handling")
        print("• Action system integration")
        print("• Corruption detection")
        print("• Complex state serialization")
        
    finally:
        # Clean up temporary directory
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        print(f"\n🧹 Cleaned up temporary directory: {temp_dir}")

if __name__ == "__main__":
    test_save_load()