#!/usr/bin/env python3
"""
Demo script for AI-powered NPC conversations
"""
from src.models import Genre, NPC, NPCPersonality, DEFAULT_NPCS
from src.game.game_state import GameState
from src.systems.ai_dialogue import NPCConversationManager
from src.ui.conversation import ConversationUI

def demo_conversation():
    """Demo the conversation system"""
    print("BeatMaker Tycoon - AI Conversation Demo")
    print("=" * 40)
    
    # Create test game state
    game_state = GameState()
    game_state.initialize_new_game("Alex Johnson", Genre.HOUSE)
    game_state.player.producer_alias = "DJ AlexTech"
    game_state.player.reputation = 150
    game_state.player.money = 1800
    
    # Create conversation manager
    conversation_manager = NPCConversationManager(use_ai=True)
    
    # Create conversation UI
    conversation_ui = ConversationUI(conversation_manager)
    
    # Select an NPC to talk to
    npc = DEFAULT_NPCS[1]  # DJ Ego-Maniac
    
    # Start conversation
    print(f"Starting conversation with {npc.name}...")
    print("Note: AI responses will be generated if OpenAI API key is configured")
    print("Otherwise, fallback to static responses will be used")
    print()
    
    try:
        conversation_ui.start_conversation(npc, game_state)
    except KeyboardInterrupt:
        print("\nConversation interrupted by user")
    except Exception as e:
        print(f"Error during conversation: {e}")
    
    print("\nConversation demo complete!")

if __name__ == "__main__":
    demo_conversation()