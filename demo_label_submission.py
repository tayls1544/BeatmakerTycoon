#!/usr/bin/env python3
"""
Demo script showcasing the label submission system
"""
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.systems.label_submission import LabelSubmissionSystem
from src.ui.label_ui import LabelUI

def demo_label_submission():
    """Demo the label submission system"""
    print("=" * 60)
    print("🎵 BEATMAKER TYCOON - LABEL SUBMISSION DEMO 🎵")
    print("=" * 60)
    print("Experience the brutal reality of demo submissions!")
    print()
    
    # Create a house producer
    game_state = GameState()
    game_state.initialize_new_game("Sarah Martinez", Genre.HOUSE)
    game_state.player.producer_alias = "DeepSoul"
    game_state.player.reputation = 150  # Low but not zero
    
    action_manager = ActionManager()
    submission_system = LabelSubmissionSystem()
    label_ui = LabelUI()
    
    print(f"Meet {game_state.player.producer_alias}, aspiring {game_state.player.genre.value} producer!")
    print(f"Starting reputation: {game_state.player.reputation}")
    print()
    
    # Scenario 1: Create some tracks
    print("📅 SCENARIO 1: Building up a portfolio...")
    print("─" * 50)
    
    # Create multiple tracks
    for i in range(3):
        result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
        if result.success:
            track = game_state.portfolio.tracks[-1]
            print(f"🎵 Created: '{track.title}' (Quality: {track.quality}/100)")
    
    print(f"\n📊 Portfolio: {len(game_state.portfolio.tracks)} tracks")
    print()
    
    # Scenario 2: Check available labels
    print("📅 SCENARIO 2: Researching available labels...")
    print("─" * 50)
    
    suitable_labels = submission_system.get_label_recommendations(
        game_state.player, game_state.available_labels
    )
    
    print(f"🏷️ Found {len(suitable_labels)} suitable labels for your level:")
    for label in suitable_labels[:3]:
        print(f"  • {label.name} (Tier {label.tier.value})")
        print(f"    Need {label.min_reputation} reputation (you have {game_state.player.reputation})")
        print(f"    Rejection rate: {label.rejection_rate}%")
        print(f"    Advance: ${label.advance_range[0]:,} - ${label.advance_range[1]:,}")
        print()
    
    # Scenario 3: Submit demos
    print("📅 SCENARIO 3: Submitting demos...")
    print("─" * 50)
    
    # Submit best track
    if game_state.portfolio.tracks:
        best_track = max(game_state.portfolio.tracks, key=lambda t: t.quality)
        print(f"🎯 Submitting best track: '{best_track.title}' (Quality: {best_track.quality})")
        
        result = action_manager.perform_action(ActionType.SUBMIT_DEMO, game_state)
        print(f"📧 Submission result: {result.message}")
        print(f"💰 Cost: ${abs(result.money_change)}")
        
        for event in result.special_events:
            print(f"  • {event}")
    
    print()
    
    # Scenario 4: The waiting game
    print("📅 SCENARIO 4: The dreaded waiting period...")
    print("─" * 50)
    
    stats = submission_system.get_submission_statistics(game_state.active_submissions)
    print(f"📊 Current submissions: {stats['total']}")
    print(f"⏳ Pending responses: {stats['pending']}")
    print(f"🎯 Success rate so far: {stats['success_rate']:.1f}%")
    print()
    
    print("⏰ You check your email obsessively...")
    print("📱 You refresh your phone every 5 minutes...")
    print("😰 You question every creative decision you've ever made...")
    print()
    
    # Scenario 5: Process responses
    print("📅 SCENARIO 5: The moment of truth - responses arrive...")
    print("─" * 50)
    
    responses_processed = 0
    for submission in game_state.active_submissions:
        if submission.status == "pending":
            # Find the label and track
            label = next((l for l in game_state.available_labels if l.name == submission.label_name), None)
            track = next((t for t in game_state.portfolio.tracks if t.title == submission.track_title), None)
            
            if label and track:
                updated_submission = submission_system.process_submission_response(
                    submission, label, track, game_state.player
                )
                
                # Update the submission in game state
                for i, s in enumerate(game_state.active_submissions):
                    if s.label_name == submission.label_name and s.track_title == submission.track_title:
                        game_state.active_submissions[i] = updated_submission
                        break
                
                responses_processed += 1
                
                # Display response with drama
                print(f"📧 {label.name} responds to '{track.title}':")
                print(f"🎯 Response: {updated_submission.response.value}")
                print(f"💬 Feedback: \"{updated_submission.feedback}\"")
                
                if updated_submission.advance_offered:
                    print(f"💰 Advance offered: ${updated_submission.advance_offered:,}")
                
                print()
    
    # Show different types of responses
    print("🎭 SAMPLE RESPONSES FROM DIFFERENT LABELS:")
    print("─" * 50)
    
    # Show brutal rejection examples
    brutal_messages = [
        "Your track made our A&R team physically ill, though not in the way you intended.",
        "Adam Beyer listened to your track and asked if we were being pranked.",
        "Your track made it exactly 23 seconds into our review process.",
        "This lacks the Anjuna magic... and basic musical structure."
    ]
    
    labels = ["Defected Records", "Drumcode", "Spinnin' Records", "Anjunabeats"]
    
    for i, (label, message) in enumerate(zip(labels, brutal_messages)):
        response_type = ["💀 Brutal Rejection", "📋 Standard Rejection", "📝 Feedback", "🎉 Acceptance"][i % 4]
        print(f"{response_type} - {label}:")
        print(f"  \"{message}\"")
        print()
    
    # Scenario 6: Create a drunk track and submit it
    print("📅 SCENARIO 6: The drunk submission disaster...")
    print("─" * 50)
    
    # Make player drunk
    game_state.player.drink_alcohol(70)
    print(f"🍺 After a heavy night out, you're {game_state.player.get_sobriety_description().lower()}")
    print("💡 But you have a 'brilliant' idea for a track...")
    
    # Create drunk track
    drunk_result = action_manager.perform_action(ActionType.PRODUCE_MUSIC, game_state)
    drunk_track = game_state.portfolio.tracks[-1]
    
    print(f"🎵 Created: '{drunk_track.title}' (Quality: {drunk_track.quality}/100)")
    print(f"🍷 Made while drunk: {drunk_track.made_while_drunk}")
    
    # Submit drunk track
    print(f"📧 In your drunken confidence, you submit it to a major label...")
    drunk_submission_result = action_manager.perform_action(ActionType.SUBMIT_DEMO, game_state)
    
    if drunk_submission_result.success:
        print(f"📤 {drunk_submission_result.message}")
        
        # Simulate brutal response
        if game_state.active_submissions:
            latest_submission = game_state.active_submissions[-1]
            label = next((l for l in game_state.available_labels if l.name == latest_submission.label_name), None)
            
            if label:
                updated_submission = submission_system.process_submission_response(
                    latest_submission, label, drunk_track, game_state.player
                )
                
                print(f"💀 Response: {updated_submission.response.value}")
                print(f"😱 Brutal feedback: \"{updated_submission.feedback}\"")
    
    print()
    
    # Final statistics
    print("📊 FINAL SUBMISSION STATISTICS:")
    print("─" * 50)
    
    final_stats = submission_system.get_submission_statistics(game_state.active_submissions)
    print(f"📈 Total submissions: {final_stats['total']}")
    print(f"✅ Accepted: {final_stats['accepted']}")
    print(f"❌ Rejected: {final_stats['rejected']}")
    print(f"⏳ Pending: {final_stats['pending']}")
    print(f"🎯 Success rate: {final_stats['success_rate']:.1f}%")
    
    print(f"\n💰 Money spent on submissions: ${2000 - game_state.player.money}")
    print(f"🌟 Final reputation: {game_state.player.reputation}")
    
    print()
    print("🎭 CONCLUSION:")
    print("─" * 50)
    print("The label submission system captures the brutal reality of")
    print("the music industry. Most submissions are rejected, but that")
    print("one acceptance can change everything. The key is persistence,")
    print("quality, and knowing which labels to target.")
    print()
    print("Remember: Never submit drunk tracks to major labels.")
    print("Your reputation will thank you later! 🍺❌")
    print("=" * 60)

if __name__ == "__main__":
    demo_label_submission()