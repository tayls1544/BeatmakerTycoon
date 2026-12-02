#!/usr/bin/env python3
"""
Test script for AI dialogue system
"""
import os
from src.models import Genre, NPC, NPCPersonality
from src.game.game_state import GameState
from src.systems.ai_dialogue import NPCConversationManager, ConversationContext
from src.ui.conversation import ConversationUI

def test_ai_dialogue():
    """Test AI dialogue system"""
    print("Testing AI Dialogue System...")
    
    # Create test NPC
    test_npc = NPC(
        name="Alex Producer",
        role="Fellow Producer",
        personality=NPCPersonality(
            friendliness=70,
            professionalism=60,
            ego=40,
            helpfulness=80,
            humor=75
        ),
        favorite_genres=[Genre.HOUSE, Genre.TECH_HOUSE],
        intro_dialogue="Hey! Fellow producer here. How's the music going?",
        positive_dialogues=["Your tracks are getting better!", "Keep it up!"],
        negative_dialogues=["Hmm, not feeling this one", "Maybe try a different approach"],
        advice_dialogues=["Focus on your mixdowns", "Study the pros"]
    )
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Test Player", Genre.HOUSE)
    game_state.player.producer_alias = "TestBeats"
    game_state.player.reputation = 250
    
    # Test conversation manager
    conversation_manager = NPCConversationManager(use_ai=True)
    
    # Check if AI is available
    if conversation_manager.ai_system and conversation_manager.ai_system.is_available():
        print("✓ AI system is available")
        
        # Test conversation
        response = conversation_manager.start_conversation(test_npc, game_state)
        print(f"AI Response: {response}")
        
        # Test player response
        player_response = conversation_manager.respond_to_player(
            test_npc, game_state, "What advice do you have for house music production?"
        )
        print(f"AI Response to Question: {player_response}")
        
    else:
        print("⚠ AI system not available (no API key or initialization failed)")
        print("Testing fallback system...")
        
        # Test fallback
        response = conversation_manager.start_conversation(test_npc, game_state)
        print(f"Fallback Response: {response}")
    
    print("\nAI Dialogue System Test Complete!")

if __name__ == "__main__":
    test_ai_dialogue()