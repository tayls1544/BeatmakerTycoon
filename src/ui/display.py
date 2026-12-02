"""
Display utilities for BeatMaker Tycoon
"""
from typing import List
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.layout import Layout
from rich.text import Text
from rich.progress import Progress, BarColumn, TextColumn
from rich import box

from ..models import Player, Equipment, Genre
from ..game.game_state import GameState

console = Console()

class GameDisplay:
    """Main game display utilities"""
    
    @staticmethod
    def show_header(game_state: GameState):
        """Display game header with player info"""
        player = game_state.player
        date = game_state.current_date
        
        # Create header layout
        header_table = Table(show_header=False, box=None, padding=0)
        header_table.add_column("", justify="left")
        header_table.add_column("", justify="center")
        header_table.add_column("", justify="right")
        
        # Player info
        player_info = f"[bold cyan]{player.producer_alias}[/bold cyan] ({player.name})"
        
        # Date and stats
        date_info = f"[bold]{date.get_display_date()}[/bold]"
        
        # Resources
        resources = f"💰 ${player.money:,} | ⚡ {player.energy}/100 | 🌟 {player.reputation}"
        
        header_table.add_row(player_info, date_info, resources)
        
        console.print(Panel(
            header_table,
            style="blue",
            box=box.DOUBLE
        ))
    
    @staticmethod
    def show_player_stats(player: Player):
        """Display detailed player statistics"""
        # Create stats table
        stats_table = Table(title="Producer Stats", show_header=True, header_style="bold cyan")
        stats_table.add_column("Attribute", style="bold")
        stats_table.add_column("Value", justify="right")
        stats_table.add_column("Level", justify="center")
        
        # Basic info
        stats_table.add_row("Genre", player.genre.value if player.genre else "None", "")
        stats_table.add_row("Reputation", str(player.reputation), player.get_reputation_level())
        stats_table.add_row("Studio", player.studio_type.value, "")
        
        console.print(stats_table)
        
        # Skills table
        skills_table = Table(title="Skills", show_header=True, header_style="bold cyan")
        skills_table.add_column("Skill", style="bold")
        skills_table.add_column("Level", justify="right")
        skills_table.add_column("Progress", justify="center", width=20)
        
        skills = [
            ("Composition", player.skills.composition),
            ("Mixing", player.skills.mixing),
            ("Mastering", player.skills.mastering),
            ("Sound Design", player.skills.sound_design),
            ("Networking", player.skills.networking),
            ("Marketing", player.skills.marketing),
            ("Business", player.skills.business)
        ]
        
        for skill_name, level in skills:
            # Create progress bar
            progress = "█" * (level // 10) + "░" * (10 - level // 10)
            color = "green" if level >= 70 else "yellow" if level >= 40 else "red"
            skills_table.add_row(
                skill_name, 
                f"{level}/100",
                f"[{color}]{progress}[/{color}]"
            )
        
        console.print(skills_table)
    
    @staticmethod
    def show_equipment(equipment: Equipment):
        """Display current equipment setup"""
        equip_table = Table(title="Studio Equipment", show_header=True, header_style="bold cyan")
        equip_table.add_column("Type", style="bold")
        equip_table.add_column("Item", style="white")
        equip_table.add_column("Quality Bonus", justify="right", style="green")
        
        # DAW
        if equipment.daw:
            equip_table.add_row("DAW", equipment.daw.name, f"+{equipment.daw.quality_bonus}")
        else:
            equip_table.add_row("DAW", "[red]None - You need a DAW![/red]", "0")
        
        # Monitors
        if equipment.monitors:
            equip_table.add_row("Monitors", equipment.monitors.name, f"+{equipment.monitors.quality_bonus}")
        else:
            equip_table.add_row("Monitors", "[dim]Laptop speakers[/dim]", "0")
        
        # Interface
        if equipment.interface:
            equip_table.add_row("Interface", equipment.interface.name, f"+{equipment.interface.quality_bonus}")
        else:
            equip_table.add_row("Interface", "[dim]Built-in soundcard[/dim]", "0")
        
        # Synths
        if equipment.synthesizers:
            for synth in equipment.synthesizers[:2]:  # Show first 2
                equip_table.add_row("Synth", synth.name, f"+{synth.quality_bonus}")
            if len(equipment.synthesizers) > 2:
                equip_table.add_row("", f"[dim]...and {len(equipment.synthesizers)-2} more[/dim]", "")
        
        # Total bonus
        total_bonus = equipment.get_total_quality_bonus()
        equip_table.add_row("", "[bold]Total Bonus[/bold]", f"[bold green]+{total_bonus}[/bold green]")
        
        console.print(equip_table)
    
    @staticmethod
    def show_monthly_summary(game_state: GameState, actions_taken: List[str]):
        """Display end of month summary"""
        console.clear()
        console.print(Panel(
            f"[bold cyan]END OF {game_state.current_date.get_display_date().upper()}[/bold cyan]",
            style="cyan"
        ))
        
        # Actions taken
        if actions_taken:
            console.print("\n[bold]This Month's Activities:[/bold]")
            for action in actions_taken:
                console.print(f"  • {action}")
        
        # Financial summary
        console.print(f"\n[bold]Monthly Expenses:[/bold]")
        console.print(f"  • Living expenses: [red]-${game_state.player.living_expenses}[/red]")
        if game_state.player.rent > 0:
            console.print(f"  • Rent: [red]-${game_state.player.rent}[/red]")
        
        # Stats changes
        console.print(f"\n[bold]Current Status:[/bold]")
        console.print(f"  • Money: [green]${game_state.player.money:,}[/green]")
        console.print(f"  • Reputation: [yellow]{game_state.player.reputation}[/yellow] ({game_state.player.get_reputation_level()})")
        console.print(f"  • Energy restored to: [cyan]{game_state.player.energy}/100[/cyan]")
        
        console.print("\n[dim]Press Enter to continue to next month...[/dim]")
        input()
    
    @staticmethod
    def show_game_over(game_state: GameState, reason: str):
        """Display game over screen"""
        console.clear()
        
        game_over_text = f"""
[bold red]GAME OVER[/bold red]

{reason}

[bold]Final Stats:[/bold]
• Survived: {game_state.stats.months_played} months
• Money earned: ${game_state.stats.total_money_earned:,}
• Tracks produced: {game_state.portfolio.total_tracks_produced}
• Best track quality: {game_state.portfolio.best_track_quality}/100
• Final reputation: {game_state.player.reputation} ({game_state.player.get_reputation_level()})

[italic]The music industry claimed another victim...[/italic]
        """
        
        console.print(Panel(
            game_over_text.strip(),
            border_style="red",
            box=box.DOUBLE
        ))
    
    @staticmethod
    def show_victory(game_state: GameState):
        """Display victory screen"""
        console.clear()
        
        victory_text = f"""
[bold green]CONGRATULATIONS![/bold green]
[bold yellow]YOU'VE MADE IT![/bold yellow]

{game_state.player.producer_alias} is now an [bold]INTERNATIONAL SUPERSTAR![/bold]

[bold]Career Achievements:[/bold]
• Time to stardom: {game_state.stats.months_played} months
• Total earnings: ${game_state.stats.total_money_earned:,}
• Tracks released: {len(game_state.portfolio.get_released_tracks())}
• Festival headlines: {game_state.stats.festival_slots_played}
• Final reputation: {game_state.player.reputation}

[italic]From bedroom to main stage - you proved them all wrong![/italic]

Mrs. Henderson from next door now tells everyone she discovered you.
Your parents have updated their Facebook status to "Proud parents of a DJ!"
That intern who quit because of your demo? They're your biggest fan now.

[bold cyan]THE BEAT GOES ON...[/bold cyan]
        """
        
        console.print(Panel(
            victory_text.strip(),
            border_style="green",
            box=box.DOUBLE
        ))
    
    @staticmethod
    def show_loading(message: str = "Loading..."):
        """Display a loading message"""
        console.print(f"\n[dim]{message}[/dim]")
    
    @staticmethod
    def clear():
        """Clear the console"""
        console.clear()