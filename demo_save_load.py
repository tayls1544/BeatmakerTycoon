#!/usr/bin/env python3
"""
Demo script showcasing the save/load system
"""
import os
import shutil
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.save_system import SaveSystem, SaveFileError

def demo_save_load():
    """Demo the save/load system"""
    print("=" * 60)
    print("💾 BEATMAKER TYCOON - SAVE/LOAD SYSTEM DEMO 💾")
    print("=" * 60)
    print("Experience seamless game progress persistence!")
    print()
    
    # Clean up any existing saves for demo
    if os.path.exists("saves"):
        shutil.rmtree("saves")
    
    # Create a drum & bass producer
    game_state = GameState()
    game_state.initialize_new_game("Alex Reese", Genre.DRUM_AND_BASS)
    game_state.player.producer_alias = "LiquidMotion"
    
    action_manager = ActionManager()
    save_system = SaveSystem()
    
    print(f"Meet {game_state.player.producer_alias}, aspiring {game_state.player.genre.value} producer!")
    print(f"Starting stats: Rep {game_state.player.reputation}, Money ${game_state.player.money}")
    print()
    
    # Scenario 1: Show initial save slots
    print("📅 SCENARIO 1: Initial Save Slots...")
    print("─" * 50)
    
    save_slots = save_system.get_save_slots()
    print(f"📂 Available save slots: {len(save_slots)}")
    
    for slot in save_slots:
        if slot['exists']:
            print(f"  Slot {slot['slot_id']}: {slot['producer_alias']} ({slot['genre']})")
            print(f"    Rep: {slot['reputation']}, Money: ${slot['money']}")
        else:
            print(f"  Slot {slot['slot_id']}: [EMPTY]")
    
    print()
    
    # Scenario 2: Build up some progress
    print("📅 SCENARIO 2: Building Progress...")
    print("─" * 50)
    
    # Create some tracks and gain progress
    for i in range(3):
        print(f"\n🎵 Creating track {i+1}...")
        result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
        print(f"   {result.message}")
        
        if result.special_events:
            print(f"   • {result.special_events[0]}")
    
    # Do some networking
    print(f"\n🤝 Networking...")
    result = action_manager.perform_action(ActionType.NETWORK, game_state)
    print(f"   {result.message}")
    
    # Check progress
    print(f"\n📊 Progress after activities:")
    print(f"   Reputation: {game_state.player.reputation}")
    print(f"   Money: ${game_state.player.money}")
    print(f"   Tracks created: {len(game_state.portfolio.tracks)}")
    print(f"   Current date: {game_state.current_date.get_display_date()}")
    print(f"   Months played: {game_state.stats.months_played}")
    
    print()
    
    # Scenario 3: Save the game
    print("📅 SCENARIO 3: Saving Progress...")
    print("─" * 50)
    
    # Save using the action system
    print("💾 Saving game using action system...")
    save_result = action_manager.perform_action(ActionType.SAVE_GAME, game_state)
    print(f"   {save_result.message}")
    
    for event in save_result.special_events:
        print(f"   • {event}")
    
    # Show save file details
    print(f"\n📋 Save file details:")
    save_slots = save_system.get_save_slots()
    slot_1 = save_slots[0]  # Slot 1
    
    if slot_1['exists']:
        print(f"   Producer: {slot_1['producer_alias']}")
        print(f"   Genre: {slot_1['genre']}")
        print(f"   Reputation: {slot_1['reputation']}")
        print(f"   Money: ${slot_1['money']}")
        print(f"   Tracks: {slot_1['total_tracks']}")
        print(f"   Last saved: {slot_1['last_saved']}")
        print(f"   Game version: {slot_1['game_version']}")
    
    print()
    
    # Scenario 4: Continue playing and modify state
    print("📅 SCENARIO 4: Continuing After Save...")
    print("─" * 50)
    
    # Make some changes
    print("🎵 Creating more tracks...")
    for i in range(2):
        result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
        print(f"   {result.message}")
    
    # Party hard
    print(f"\n🍺 Going out to party...")
    result = action_manager.perform_action(ActionType.GO_OUT_PARTY, game_state)
    print(f"   {result.message}")
    
    # Check current state
    print(f"\n📊 Current state (after more activities):")
    print(f"   Reputation: {game_state.player.reputation}")
    print(f"   Money: ${game_state.player.money}")
    print(f"   Tracks: {len(game_state.portfolio.tracks)}")
    print(f"   Sobriety: {game_state.player.sobriety_level}/100")
    print(f"   Current date: {game_state.current_date.get_display_date()}")
    
    print()
    
    # Scenario 5: Load the saved game
    print("📅 SCENARIO 5: Loading Saved Game...")
    print("─" * 50)
    
    print("📂 Loading previous save...")
    load_result = action_manager.perform_action(ActionType.LOAD_GAME, game_state)
    print(f"   {load_result.message}")
    
    for event in load_result.special_events:
        print(f"   • {event}")
    
    # Verify state was restored
    print(f"\n✅ State after loading:")
    print(f"   Reputation: {game_state.player.reputation}")
    print(f"   Money: ${game_state.player.money}")
    print(f"   Tracks: {len(game_state.portfolio.tracks)}")
    print(f"   Sobriety: {game_state.player.sobriety_level}/100")
    print(f"   Current date: {game_state.current_date.get_display_date()}")
    
    print()
    
    # Scenario 6: Test multiple save slots
    print("📅 SCENARIO 6: Multiple Save Slots...")
    print("─" * 50)
    
    # Create different character states for different slots
    test_states = [
        ("TechnoKing", Genre.TECHNO, 1500, 5000),
        ("HouseMaster", Genre.HOUSE, 800, 3000),
        ("BassDropper", Genre.DUBSTEP, 2000, 8000)
    ]
    
    for i, (alias, genre, rep, money) in enumerate(test_states, 2):
        print(f"\n💾 Creating save slot {i}...")
        
        # Create test state
        test_state = GameState()
        test_state.initialize_new_game(f"Test Producer {i}", genre)
        test_state.player.producer_alias = alias
        test_state.player.reputation = rep
        test_state.player.money = money
        test_state.current_date.month = min(12, i * 3)
        
        # Save to slot
        success = save_system.save_game(test_state, slot_id=i, description=f"Test save {i}")
        print(f"   Saved {alias} to slot {i}: {success}")
    
    # Show all save slots
    print(f"\n📂 All save slots:")
    save_slots = save_system.get_save_slots()
    
    for slot in save_slots:
        if slot['exists']:
            print(f"  Slot {slot['slot_id']}: {slot['producer_alias']} ({slot['genre']})")
            print(f"    Rep: {slot['reputation']}, Money: ${slot['money']}, Months: {slot.get('playtime_hours', 0)}")
        else:
            print(f"  Slot {slot['slot_id']}: [EMPTY]")
    
    print()
    
    # Scenario 7: Backup system
    print("📅 SCENARIO 7: Backup System...")
    print("─" * 50)
    
    # Show backup files
    backups = save_system.get_backup_files()
    print(f"📦 Backup files created: {len(backups)}")
    
    for i, backup in enumerate(backups[:3]):  # Show first 3
        print(f"  Backup {i+1}: {backup['filename']}")
        print(f"    Size: {backup['size']} bytes")
        print(f"    Created: {backup['created']}")
    
    print()
    
    # Scenario 8: Error handling
    print("📅 SCENARIO 8: Error Handling...")
    print("─" * 50)
    
    # Test invalid slot
    print("🚫 Testing invalid save slot...")
    try:
        save_system.save_game(game_state, slot_id=99)
    except SaveFileError as e:
        print(f"   ✓ Caught expected error: {e}")
    
    # Test loading empty slot
    print(f"\n🚫 Testing load from empty slot...")
    try:
        save_system.load_game(slot_id=5)  # Should be empty
    except SaveFileError as e:
        print(f"   ✓ Caught expected error: {e}")
    
    print()
    
    # Scenario 9: File operations
    print("📅 SCENARIO 9: File Operations...")
    print("─" * 50)
    
    # Export save
    print("📤 Exporting save file...")
    export_path = "exported_save.json"
    try:
        success = save_system.export_save(slot_id=1, export_path=export_path)
        if success:
            print(f"   ✓ Exported to {export_path}")
            print(f"   File size: {os.path.getsize(export_path)} bytes")
    except SaveFileError as e:
        print(f"   ✗ Export failed: {e}")
    
    # Import save
    print(f"\n📥 Importing save file...")
    try:
        success = save_system.import_save(export_path, target_slot=4)
        if success:
            print(f"   ✓ Imported to slot 4")
            
            # Verify import
            slot_4 = save_system.get_save_slots()[3]  # Slot 4 is index 3
            print(f"   Imported: {slot_4['producer_alias']} ({slot_4['genre']})")
    except SaveFileError as e:
        print(f"   ✗ Import failed: {e}")
    
    # Clean up
    if os.path.exists(export_path):
        os.remove(export_path)
    
    print()
    
    # Scenario 10: Save file integrity
    print("📅 SCENARIO 10: Save File Integrity...")
    print("─" * 50)
    
    # Test save file verification
    save_slots = save_system.get_save_slots()
    existing_slot = next((s for s in save_slots if s['exists']), None)
    
    if existing_slot:
        slot_id = existing_slot['slot_id']
        file_path = save_system.save_slots[slot_id].file_path
        
        print(f"🔍 Verifying save file integrity...")
        is_valid = save_system._verify_save_file(file_path)
        print(f"   Save file valid: {is_valid}")
        
        # Show file size
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            print(f"   File size: {file_size} bytes")
    
    print()
    print("🎭 CONCLUSION:")
    print("─" * 50)
    print("The save/load system provides:")
    print("• 💾 Persistent game progress across sessions")
    print("• 📂 Multiple save slots for different playthroughs")
    print("• 🔄 Automatic backup system for safety")
    print("• 🛡️ Save file integrity verification")
    print("• 📤 Export/import functionality")
    print("• 🎯 Seamless integration with game actions")
    print("• 🔒 Error handling and corruption detection")
    print()
    print("Players can now save their progress at any time and")
    print("continue their music producer journey later!")
    print("=" * 60)

if __name__ == "__main__":
    demo_save_load()