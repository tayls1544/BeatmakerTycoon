#!/usr/bin/env python3
"""
BeatMaker Tycoon - Main Entry Point
A text-based music producer career simulation game
"""

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
import sys

from src.game.character_creation import CharacterCreation
from src.ui.display import GameDisplay

console = Console()

def main():
    """Main game entry point"""
    console.clear()
    
    # Display title screen
    title = Text("BEATMAKER TYCOON", style="bold cyan")
    subtitle = Text("From Bedroom Producer to Superstar DJ", style="italic yellow")
    
    console.print(Panel.fit(
        Text.from_markup(
            f"{title}\n\n{subtitle}\n\n[bold white]Press Enter to Start[/bold white]"
        ),
        border_style="cyan"
    ))
    
    input()
    
    # Character creation
    try:
        game_state = CharacterCreation.create_character()
        console.print(f"\n[green]Welcome to the music industry, {game_state.player.producer_alias}![/green]")
        
        # Start the main game loop
        from src.game.game_loop import GameLoop
        game_loop = GameLoop(game_state)
        game_loop.run()
        
    except Exception as e:
        console.print(f"[red]Game error: {e}[/red]")
        raise

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]Game interrupted. Goodbye![/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)