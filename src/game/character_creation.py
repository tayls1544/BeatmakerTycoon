"""
Character creation flow for BeatMaker Tycoon
"""
from ..models import Genre, Player
from ..ui.menus import GenreSelectionMenu, CharacterCreationMenu, StoryIntroduction
from ..ui.display import GameDisplay
from ..game.game_state import GameState

class CharacterCreation:
    """Handle the character creation process"""
    
    @staticmethod
    def create_character() -> GameState:
        """Run through character creation and return configured game state"""
        # Genre selection
        genre_menu = GenreSelectionMenu()
        genre_index = genre_menu.display()
        
        # Map selection to Genre enum
        genre_map = {
            0: Genre.HOUSE,
            1: Genre.TECH_HOUSE,
            2: Genre.TECHNO,
            3: Genre.TRANCE,
            4: Genre.PROGRESSIVE_HOUSE,
            5: Genre.DUBSTEP,
            6: Genre.FUTURE_BASS,
            7: Genre.DRUM_AND_BASS
        }
        selected_genre = genre_map[genre_index]
        
        # Character details
        creation_menu = CharacterCreationMenu()
        real_name, producer_alias = creation_menu.display()
        
        # Create game state
        game_state = GameState()
        game_state.initialize_new_game(real_name, selected_genre)
        game_state.player.producer_alias = producer_alias
        
        # Show introduction
        StoryIntroduction.display(real_name, producer_alias, selected_genre.value)
        
        # Display initial stats
        GameDisplay.clear()
        GameDisplay.show_header(game_state)
        GameDisplay.show_player_stats(game_state.player)
        GameDisplay.show_equipment(game_state.equipment)
        
        print("\n[dim]Press Enter to begin your first month...[/dim]")
        input()
        
        return game_state