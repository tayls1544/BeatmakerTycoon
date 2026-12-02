#!/usr/bin/env python3
"""
Enhanced main game loop for BeatMaker Tycoon with polished UI
"""
import sys
import time
from src.models import Genre
from src.game.game_state import GameState
from src.game.actions import ActionManager, ActionType
from src.ui.enhanced_ui import EnhancedUI
from src.systems.save_system import SaveSystem, SaveFileError

class BeatMakerTycoonGame:
    """Main game class with enhanced UI"""
    
    def __init__(self):
        self.ui = EnhancedUI()
        self.action_manager = ActionManager()
        self.save_system = SaveSystem()
        self.game_state = None
        self.running = True
        
    def run(self):
        """Main game loop"""
        try:
            # Show splash screen
            self.ui.show_splash_screen()
            
            # Main menu loop
            while self.running:
                self.show_main_menu()
                
        except KeyboardInterrupt:
            self.ui.show_notification("Game interrupted by user", "info")
            self.ui.show_credits()
        except Exception as e:
            self.ui.show_notification(f"Unexpected error: {str(e)}", "error")
            sys.exit(1)
    
    def show_main_menu(self):
        """Display main menu and handle selection"""
        menu_options = [
            "🎵 New Game",
            "📂 Load Game", 
            "🎮 Continue",
            "🏆 Credits",
            "🚪 Exit"
        ]
        
        choice = self.ui.show_main_menu(menu_options)
        
        if choice == 0:  # New Game
            self.start_new_game()
        elif choice == 1:  # Load Game
            self.load_game()
        elif choice == 2:  # Continue
            self.continue_game()
        elif choice == 3:  # Credits
            self.ui.show_credits()
        elif choice == 4:  # Exit
            self.exit_game()
    
    def start_new_game(self):
        """Start a new game with character creation"""
        self.ui.show_loading("Creating new game", 2.0)
        
        # Character creation
        player_name = self.get_player_name()
        genre = self.select_genre()
        
        # Show character creation screen
        self.ui.show_character_creation(player_name, genre)
        
        # Initialize game state
        self.game_state = GameState()
        self.game_state.initialize_new_game(player_name, genre)
        
        # Set producer alias
        producer_alias = self.get_producer_alias()
        self.game_state.player.producer_alias = producer_alias
        
        self.ui.show_notification("Welcome to the music industry!", "success")
        
        # Start main game loop
        self.game_loop()
    
    def get_player_name(self) -> str:
        """Get player name from user"""
        self.ui.clear_screen()
        self.ui.console.print("🎭 Character Creation", style="bold cyan")
        self.ui.console.print("─" * 50)
        
        while True:
            name = input("Enter your real name: ").strip()
            if name:
                return name
            self.ui.show_notification("Please enter a valid name", "warning")
    
    def select_genre(self) -> Genre:
        """Genre selection with visual presentation"""
        self.ui.clear_screen()
        self.ui.console.print("🎵 Genre Selection", style="bold magenta")
        self.ui.console.print("─" * 50)
        
        genres = list(Genre)
        
        self.ui.console.print("Available genres:")
        for i, genre in enumerate(genres, 1):
            self.ui.console.print(f"{i}. {genre.value}")
        
        while True:
            try:
                choice = int(input("Select your genre (1-8): "))
                if 1 <= choice <= len(genres):
                    return genres[choice - 1]
                else:
                    self.ui.show_notification("Invalid selection", "warning")
            except ValueError:
                self.ui.show_notification("Please enter a number", "warning")
    
    def get_producer_alias(self) -> str:
        """Get producer alias from user"""
        self.ui.clear_screen()
        self.ui.console.print("🎤 Producer Alias", style="bold yellow")
        self.ui.console.print("─" * 50)
        
        while True:
            alias = input("Enter your producer alias: ").strip()
            if alias:
                return alias
            self.ui.show_notification("Please enter a valid alias", "warning")
    
    def load_game(self):
        """Load a saved game"""
        self.ui.show_loading("Loading save files", 1.5)
        
        try:
            # Get save slots
            save_slots = self.save_system.get_save_slots()
            existing_saves = [slot for slot in save_slots if slot['exists']]
            
            if not existing_saves:
                self.ui.show_notification("No saved games found", "warning")
                return
            
            # Show save slots
            self.ui.clear_screen()
            self.ui.console.print("📂 Load Game", style="bold blue")
            self.ui.console.print("─" * 50)
            
            for i, save in enumerate(existing_saves, 1):
                self.ui.console.print(f"{i}. {save['producer_alias']} ({save['genre']})")
                self.ui.console.print(f"   Rep: {save['reputation']}, Money: ${save['money']}")
                self.ui.console.print(f"   Last saved: {save['last_saved']}")
                self.ui.console.print()
            
            # Get selection
            while True:
                try:
                    choice = int(input("Select save slot (0 to cancel): "))
                    if choice == 0:
                        return
                    if 1 <= choice <= len(existing_saves):
                        selected_save = existing_saves[choice - 1]
                        break
                    else:
                        self.ui.show_notification("Invalid selection", "warning")
                except ValueError:
                    self.ui.show_notification("Please enter a number", "warning")
            
            # Load the game
            self.ui.show_loading("Loading game state", 1.5)
            self.game_state = self.save_system.load_game(selected_save['slot_id'])
            
            self.ui.show_notification(f"Loaded {selected_save['producer_alias']}", "success")
            
            # Start game loop
            self.game_loop()
            
        except SaveFileError as e:
            self.ui.show_notification(f"Load failed: {str(e)}", "error")
        except Exception as e:
            self.ui.show_notification(f"Unexpected error: {str(e)}", "error")
    
    def continue_game(self):
        """Continue current game if available"""
        if self.game_state:
            self.ui.show_notification("Continuing current game", "info")
            self.game_loop()
        else:
            self.ui.show_notification("No game in progress", "warning")
    
    def game_loop(self):
        """Main game loop with enhanced UI"""
        if not self.game_state:
            return
        
        game_running = True
        
        while game_running:
            try:
                # Show monthly dashboard
                self.ui.show_monthly_dashboard(self.game_state)
                
                # Check win/lose conditions
                if self.check_game_over():
                    game_running = False
                    continue
                
                # Get available actions
                available_actions = self.action_manager.get_available_actions(self.game_state)
                
                # Add game management actions
                game_actions = [
                    "🎵 Monthly Actions (Play Game)",
                    "💾 Save Game",
                    "📊 View Portfolio",
                    "📧 Check Submissions",
                    "🎲 Check Events",
                    "🏠 Return to Main Menu"
                ]
                
                # Show action menu
                self.ui.console.print("\n🎮 Game Actions:")
                for i, action in enumerate(game_actions, 1):
                    self.ui.console.print(f"{i}. {action}")
                
                # Get action choice
                while True:
                    try:
                        choice = int(input("\nSelect action (1-6): "))
                        
                        if choice == 1:
                            # Monthly actions - the main gameplay
                            action_choice = self.ui.show_action_menu(available_actions, self.game_state)
                            self.perform_action(available_actions[action_choice])
                            break
                        elif 2 <= choice <= len(game_actions):
                            self.handle_game_action(choice - 2)  # Offset by 1 since we added monthly actions
                            if choice == len(game_actions):  # Return to main menu
                                game_running = False
                            break
                        else:
                            self.ui.show_notification("Invalid selection", "warning")
                    except ValueError:
                        self.ui.show_notification("Please enter a number (1-6)", "warning")
                
                # Advance time if action was performed
                if game_running:
                    self.advance_time()
                
            except KeyboardInterrupt:
                self.ui.show_notification("Returning to main menu", "info")
                game_running = False
            except Exception as e:
                self.ui.show_notification(f"Game error: {str(e)}", "error")
                game_running = False
    
    def perform_action(self, action_info):
        """Perform a monthly action"""
        action_type, action, can_perform, reason = action_info
        
        if not can_perform:
            self.ui.show_notification(f"Cannot perform action: {reason}", "warning")
            return
        
        # Show loading
        self.ui.show_loading(f"Performing {action.name}", 1.0)
        
        # Perform action
        result = self.action_manager.perform_action(action_type, self.game_state)
        
        # Show result
        self.ui.show_action_result(action.name, result, self.game_state)
    
    def handle_game_action(self, action_index):
        """Handle game management actions"""
        if action_index == 0:  # Save Game
            self.save_game()
        elif action_index == 1:  # View Portfolio
            self.ui.show_portfolio(self.game_state)
        elif action_index == 2:  # Check Submissions
            self.ui.show_label_submissions(self.game_state)
        elif action_index == 3:  # Check Events
            result = self.action_manager.perform_action(ActionType.CHECK_EVENTS, self.game_state)
            self.ui.show_action_result("Check Events", result, self.game_state)
        # Return to main menu is handled in game_loop
    
    def save_game(self):
        """Save current game"""
        try:
            self.ui.show_loading("Saving game", 1.5)
            
            # Save to slot 1 (in full version, user would choose slot)
            success = self.save_system.save_game(
                self.game_state, 
                slot_id=1, 
                description="Manual save"
            )
            
            if success:
                self.ui.show_notification("Game saved successfully", "success")
            else:
                self.ui.show_notification("Save failed", "error")
                
        except SaveFileError as e:
            self.ui.show_notification(f"Save error: {str(e)}", "error")
        except Exception as e:
            self.ui.show_notification(f"Unexpected error: {str(e)}", "error")
    
    def advance_time(self):
        """Advance game time"""
        # Advance the game calendar
        self.game_state.advance_month()
        
        # Show time passage notification
        month_name = self.game_state.current_date.get_month_name()
        year = self.game_state.current_date.year
        self.ui.show_notification(f"🗓️ {month_name} {year} begins...", "info")
    
    def check_game_over(self) -> bool:
        """Check for game over conditions"""
        # Win condition: High reputation
        if self.game_state.player.reputation >= 10000:
            final_stats = {
                "Final Reputation": f"{self.game_state.player.reputation:,}",
                "Producer Alias": self.game_state.player.producer_alias,
                "Genre": self.game_state.player.genre.value,
                "Total Tracks": len(self.game_state.portfolio.tracks),
                "Final Money": f"${self.game_state.player.money:,}",
                "Months Played": self.game_state.stats.months_played
            }
            self.ui.show_game_over(True, final_stats)
            return True
        
        # Lose condition: Bankrupt and no reputation
        if self.game_state.player.money < 0 and self.game_state.player.reputation < 10:
            final_stats = {
                "Final Reputation": f"{self.game_state.player.reputation:,}",
                "Producer Alias": self.game_state.player.producer_alias,
                "Genre": self.game_state.player.genre.value,
                "Total Tracks": len(self.game_state.portfolio.tracks),
                "Final Money": f"${self.game_state.player.money:,}",
                "Months Played": self.game_state.stats.months_played
            }
            self.ui.show_game_over(False, final_stats)
            return True
        
        return False
    
    def exit_game(self):
        """Exit the game"""
        self.ui.clear_screen()
        self.ui.console.print("🎵 Thanks for playing BeatMaker Tycoon! 🎵", style="bold cyan")
        self.ui.console.print("Keep making beats! 🎧", style="italic")
        self.running = False
        sys.exit(0)

def main():
    """Main entry point"""
    try:
        game = BeatMakerTycoonGame()
        game.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()