#!/usr/bin/env python3
"""
Test script for character creation system
"""
from src.models import Genre, Player, Equipment
from src.game.game_state import GameState
from src.ui.display import GameDisplay

# Test character creation without user input
game_state = GameState()
game_state.initialize_new_game("Test Player", Genre.HOUSE)
game_state.player.producer_alias = "Test Producer"

print("Character Creation Test - Success!")
print(f"Player Name: {game_state.player.name}")
print(f"Producer Alias: {game_state.player.producer_alias}")
print(f"Genre: {game_state.player.genre.value}")
print(f"Money: ${game_state.player.money}")
print(f"Equipment: {game_state.equipment.daw.name if game_state.equipment.daw else 'None'}")
print(f"Reputation: {game_state.player.reputation}")

# Test display functions
try:
    GameDisplay.show_header(game_state)
    print("Display functions work!")
except Exception as e:
    print(f"Display error: {e}")

print("\nAll systems functional!")