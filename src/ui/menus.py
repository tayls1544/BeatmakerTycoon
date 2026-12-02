"""
Menu systems for BeatMaker Tycoon
"""
from typing import List, Optional, Callable, Any
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.text import Text
from rich.columns import Columns

console = Console()

class Menu:
    """Base menu class"""
    def __init__(self, title: str, options: List[tuple[str, str]]):
        self.title = title
        self.options = options
    
    def display(self) -> int:
        """Display menu and get user choice"""
        console.clear()
        console.print(Panel(self.title, style="bold cyan"))
        
        for i, (option, description) in enumerate(self.options, 1):
            console.print(f"[bold yellow]{i}.[/bold yellow] {option} [dim]- {description}[/dim]")
        
        console.print()
        choice = IntPrompt.ask(
            "Choose an option",
            default=1,
            choices=[str(i) for i in range(1, len(self.options) + 1)]
        )
        
        return choice - 1  # Return 0-indexed

class GenreSelectionMenu:
    """Genre selection menu with detailed descriptions"""
    def __init__(self):
        self.genres = [
            ("House Music", "Groove-focused, vocal features, club-ready tracks", "🏠"),
            ("Tech House", "Driving basslines, minimal vocals, peak-time energy", "🔊"),
            ("Techno", "Dark, hypnotic, 4/4 kick patterns", "⚙️"),
            ("Trance", "Emotional builds, 138+ BPM, uplifting", "✨"),
            ("Progressive House", "Long builds, atmospheric, 8-10 minute tracks", "🌅"),
            ("Dubstep/Bass", "Heavy drops, sound design focus, 140 BPM", "🔥"),
            ("Future Bass", "Melodic, emotional, trap-influenced drums", "🌈"),
            ("Drum & Bass", "170+ BPM, complex drum patterns", "🥁")
        ]
    
    def display(self) -> int:
        """Display genre selection with rich formatting"""
        console.clear()
        
        title = Text("CHOOSE YOUR GENRE", style="bold cyan")
        subtitle = Text("This will define your musical journey and which labels you can target", style="italic")
        
        console.print(Panel(
            Text.from_markup(f"{title}\n{subtitle}"),
            border_style="cyan"
        ))
        
        # Create a table for genres
        table = Table(show_header=False, padding=1)
        table.add_column("", style="bold yellow", width=3)
        table.add_column("Genre", style="bold white")
        table.add_column("Description", style="dim")
        table.add_column("", width=3)
        
        for i, (genre, desc, emoji) in enumerate(self.genres, 1):
            table.add_row(f"{i}.", genre, desc, emoji)
        
        console.print(table)
        console.print()
        
        choice = IntPrompt.ask(
            "Select your genre specialization",
            default=1,
            choices=[str(i) for i in range(1, len(self.genres) + 1)]
        )
        
        return choice - 1

class CharacterCreationMenu:
    """Character creation flow"""
    def display(self) -> tuple[str, str]:
        """Get player name and producer alias"""
        console.clear()
        
        console.print(Panel(
            Text("CHARACTER CREATION", style="bold cyan"),
            subtitle="Create your producer identity",
            border_style="cyan"
        ))
        
        console.print("\n[bold]First, let's get your real name:[/bold]")
        real_name = Prompt.ask("Enter your name", default="Alex Johnson")
        
        console.print("\n[bold]Now, choose your producer alias:[/bold]")
        console.print("[dim]This is how you'll be known in the music world[/dim]")
        
        # Suggest some aliases
        suggestions = [
            f"DJ {real_name.split()[0]}",
            f"{real_name.split()[0]}tron",
            f"The {real_name.split()[0]}inator",
            f"{real_name.split()[0]} Bass",
            "Custom..."
        ]
        
        console.print("\n[bold]Suggested aliases:[/bold]")
        for i, suggestion in enumerate(suggestions, 1):
            console.print(f"[yellow]{i}.[/yellow] {suggestion}")
        
        choice = IntPrompt.ask(
            "\nChoose an option", 
            default=len(suggestions),
            choices=[str(i) for i in range(1, len(suggestions) + 1)]
        )
        
        if choice == len(suggestions):  # Custom option
            alias = Prompt.ask("Enter your custom producer alias")
        else:
            alias = suggestions[choice - 1]
        
        return real_name, alias

class ConfirmationMenu:
    """Simple yes/no confirmation menu"""
    @staticmethod
    def ask(question: str, default: bool = True) -> bool:
        """Ask a yes/no question"""
        response = Prompt.ask(
            question,
            choices=["y", "n"],
            default="y" if default else "n"
        )
        return response.lower() == "y"

class StoryIntroduction:
    """Display story introduction"""
    @staticmethod
    def display(player_name: str, producer_alias: str, genre: str):
        """Show the game introduction"""
        console.clear()
        
        story = f"""
[bold cyan]The Year is 2024[/bold cyan]

You are [bold yellow]{player_name}[/bold yellow], but the music world will know you as [bold magenta]{producer_alias}[/bold magenta].

Living in your parents' bedroom with nothing but a laptop and a dream, you've decided to pursue a career in [bold]{genre}[/bold] production. 

Your parents think you're wasting your time. Your friends think you're delusional. The local DJ scene doesn't even know you exist.

But you have [bold green]$2,000[/bold green] saved from your part-time job, a pirated copy of music software, and an unshakeable belief that you'll make it big.

[italic]The journey from bedroom to main stage begins now...[/italic]
        """
        
        console.print(Panel(
            story.strip(),
            title="[bold]YOUR STORY BEGINS[/bold]",
            border_style="magenta"
        ))
        
        console.print("\n[dim]Press Enter to start your journey...[/dim]")
        input()

class ContractReviewMenu:
    """Display and review contract terms"""
    @staticmethod
    def display(contract_terms):
        """Show contract details for review"""
        console.clear()
        
        console.print(Panel(
            f"[bold cyan]CONTRACT OFFER FROM {contract_terms.label_name.upper()}[/bold cyan]",
            border_style="yellow"
        ))
        
        # Financial terms
        financial_table = Table(title="Financial Terms", show_header=False)
        financial_table.add_column("Term", style="bold")
        financial_table.add_column("Value", style="green")
        
        financial_table.add_row("Advance", f"${contract_terms.advance:,}")
        financial_table.add_row("Royalty Split", f"{contract_terms.royalty_split}% (your share)")
        financial_table.add_row("Tour Support", f"${contract_terms.tour_support:,}")
        financial_table.add_row("Marketing Budget", f"${contract_terms.marketing_budget:,}")
        
        # Obligations
        obligations_table = Table(title="Your Obligations", show_header=False)
        obligations_table.add_column("Term", style="bold")
        obligations_table.add_column("Value", style="yellow")
        
        obligations_table.add_row("Tracks Required", str(contract_terms.tracks_required))
        obligations_table.add_row("Albums Required", str(contract_terms.albums_required))
        obligations_table.add_row("Exclusivity Period", f"{contract_terms.exclusivity_months} months")
        
        # Rights and gotchas
        rights_table = Table(title="Rights & Fine Print", show_header=False)
        rights_table.add_column("Term", style="bold")
        rights_table.add_column("Value", style="red" if not contract_terms.owns_masters else "green")
        
        rights_table.add_row("Master Ownership", "You own them" if contract_terms.owns_masters else "Label owns them")
        rights_table.add_row("Territory", contract_terms.territory)
        rights_table.add_row("Recoupable Costs", ", ".join(contract_terms.recoupable_costs) or "None")
        
        # Display all tables
        console.print(Columns([financial_table, obligations_table]))
        console.print()
        console.print(rights_table)
        
        # Contract rating
        rating = contract_terms.get_contract_rating()
        rating_color = "green" if "Good" in rating or "Excellent" in rating else "red" if "Terrible" in rating else "yellow"
        
        console.print(f"\n[bold]Contract Rating:[/bold] [{rating_color}]{rating}[/{rating_color}]")
        
        # Advice
        if "Terrible" in rating:
            console.print("\n[red]⚠️  WARNING: This contract is heavily unfavorable. Consider walking away![/red]")
        elif "Poor" in rating:
            console.print("\n[yellow]⚠️  CAUTION: This contract has significant downsides. Negotiate if possible.[/yellow]")
        
        return ConfirmationMenu.ask("\nDo you want to sign this contract?", default="Good" in rating)