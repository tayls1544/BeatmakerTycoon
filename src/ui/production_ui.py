"""
Interactive production UI for BeatMaker Tycoon
"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt, Confirm
from rich.columns import Columns
from rich import box

from ..systems.interactive_production import (
    InteractiveProductionSystem, ProductionChoices,
    MusicKey, TrackStyle, DrumPattern, BassType
)
from ..models import Player, Genre

console = Console()

class ProductionUI:
    """UI for interactive music production"""
    
    def __init__(self):
        self.production_system = InteractiveProductionSystem()
    
    def start_production_session(self, player: Player) -> ProductionChoices:
        """Guide player through production choices"""
        console.clear()
        console.print(Panel.fit(
            "[bold cyan]🎹 Music Production Studio 🎹[/bold cyan]\n\n"
            f"[yellow]Producer:[/yellow] {player.producer_alias}\n"
            f"[yellow]Genre:[/yellow] {player.genre.value}",
            border_style="cyan"
        ))
        
        # Choose key
        key = self._choose_key()
        
        # Choose tempo
        tempo = self._choose_tempo(player.genre)
        
        # Choose style
        style = self._choose_style(player.genre)
        
        # Choose drum pattern
        drum_pattern = self._choose_drum_pattern()
        
        # Choose bass type
        bass_type = self._choose_bass_type()
        
        # Vocals decision
        include_vocals = self._choose_vocals()
        
        # Arrangement type
        arrangement_type = self._choose_arrangement()
        
        # Production time
        production_time = self._choose_production_time(player)
        
        return ProductionChoices(
            key=key,
            tempo=tempo,
            style=style,
            drum_pattern=drum_pattern,
            bass_type=bass_type,
            include_vocals=include_vocals,
            arrangement_type=arrangement_type,
            production_time=production_time
        )
    
    def _choose_key(self) -> MusicKey:
        """Let player choose musical key"""
        console.print("\n[bold yellow]Choose the key for your track:[/bold yellow]\n")
        
        # Group keys by major/minor
        major_keys = [k for k in MusicKey if "Major" in k.value[0]]
        minor_keys = [k for k in MusicKey if "Minor" in k.value[0]]
        
        # Create two columns
        major_table = Table(title="Major Keys (Happy/Bright)", box=box.ROUNDED)
        major_table.add_column("Option", style="bold yellow")
        major_table.add_column("Key", style="cyan")
        major_table.add_column("Feel", style="dim")
        
        minor_table = Table(title="Minor Keys (Dark/Emotional)", box=box.ROUNDED)
        minor_table.add_column("Option", style="bold yellow")
        minor_table.add_column("Key", style="cyan")
        minor_table.add_column("Feel", style="dim")
        
        all_keys = []
        option_num = 1
        
        for key in major_keys:
            major_table.add_row(str(option_num), key.value[0], key.value[1])
            all_keys.append(key)
            option_num += 1
        
        for key in minor_keys:
            minor_table.add_row(str(option_num), key.value[0], key.value[1])
            all_keys.append(key)
            option_num += 1
        
        console.print(Columns([major_table, minor_table], padding=2))
        
        choice = IntPrompt.ask(
            "Select key",
            choices=[str(i) for i in range(1, len(all_keys) + 1)],
            default=1
        )
        
        return all_keys[choice - 1]
    
    def _choose_tempo(self, genre: Genre) -> int:
        """Let player choose tempo"""
        console.print("\n[bold yellow]Set the tempo (BPM):[/bold yellow]\n")
        
        tempo_range = self.production_system.get_tempo_range(genre)
        console.print(f"[cyan]Recommended range for {genre.value}:[/cyan] {tempo_range[0]}-{tempo_range[1]} BPM")
        
        # Show some presets
        presets = Table(show_header=False, box=box.SIMPLE)
        presets.add_column("Option", style="bold yellow")
        presets.add_column("Description", style="white")
        
        preset_tempos = {
            "1": (tempo_range[0], f"Slow {genre.value} ({tempo_range[0]} BPM)"),
            "2": ((tempo_range[0] + tempo_range[1]) // 2, f"Standard {genre.value} ({(tempo_range[0] + tempo_range[1]) // 2} BPM)"),
            "3": (tempo_range[1], f"Fast {genre.value} ({tempo_range[1]} BPM)"),
            "4": (0, "Custom tempo")
        }
        
        for key, (tempo, desc) in preset_tempos.items():
            presets.add_row(key, desc)
        
        console.print(presets)
        
        choice = IntPrompt.ask("Choose option", choices=["1", "2", "3", "4"], default=2)
        
        if choice == 4:
            return IntPrompt.ask(
                f"Enter tempo (60-200 BPM)",
                default=(tempo_range[0] + tempo_range[1]) // 2
            )
        else:
            return preset_tempos[str(choice)][0]
    
    def _choose_style(self, genre: Genre) -> TrackStyle:
        """Let player choose track style"""
        console.print("\n[bold yellow]Choose the track style/mood:[/bold yellow]\n")
        
        recommended = self.production_system.get_recommended_styles(genre)
        
        style_table = Table(show_header=True, box=box.ROUNDED)
        style_table.add_column("Option", style="bold yellow")
        style_table.add_column("Style", style="cyan")
        style_table.add_column("Description", style="white")
        style_table.add_column("Recommended", style="green")
        
        for i, style in enumerate(TrackStyle, 1):
            is_recommended = "✓" if style in recommended else ""
            style_table.add_row(
                str(i),
                style.value[0],
                style.value[1],
                is_recommended
            )
        
        console.print(style_table)
        
        choice = IntPrompt.ask(
            "Select style",
            choices=[str(i) for i in range(1, len(TrackStyle) + 1)],
            default=1
        )
        
        return list(TrackStyle)[choice - 1]
    
    def _choose_drum_pattern(self) -> DrumPattern:
        """Let player choose drum pattern"""
        console.print("\n[bold yellow]Choose the drum pattern:[/bold yellow]\n")
        
        drum_table = Table(show_header=True, box=box.ROUNDED)
        drum_table.add_column("Option", style="bold yellow")
        drum_table.add_column("Pattern", style="cyan")
        drum_table.add_column("Description", style="white")
        
        for i, pattern in enumerate(DrumPattern, 1):
            drum_table.add_row(str(i), pattern.value[0], pattern.value[1])
        
        console.print(drum_table)
        
        choice = IntPrompt.ask(
            "Select drum pattern",
            choices=[str(i) for i in range(1, len(DrumPattern) + 1)],
            default=1
        )
        
        return list(DrumPattern)[choice - 1]
    
    def _choose_bass_type(self) -> BassType:
        """Let player choose bass sound"""
        console.print("\n[bold yellow]Choose the bass sound:[/bold yellow]\n")
        
        bass_table = Table(show_header=True, box=box.ROUNDED)
        bass_table.add_column("Option", style="bold yellow")
        bass_table.add_column("Bass Type", style="cyan")
        bass_table.add_column("Description", style="white")
        
        for i, bass in enumerate(BassType, 1):
            bass_table.add_row(str(i), bass.value[0], bass.value[1])
        
        console.print(bass_table)
        
        choice = IntPrompt.ask(
            "Select bass type",
            choices=[str(i) for i in range(1, len(BassType) + 1)],
            default=1
        )
        
        return list(BassType)[choice - 1]
    
    def _choose_vocals(self) -> bool:
        """Let player decide on vocals"""
        console.print("\n[bold yellow]Include vocals?[/bold yellow]\n")
        console.print("[cyan]Vocals can add commercial appeal but may not fit all genres[/cyan]")
        
        return Confirm.ask("Add vocals to the track?", default=False)
    
    def _choose_arrangement(self) -> str:
        """Let player choose arrangement type"""
        console.print("\n[bold yellow]Choose arrangement type:[/bold yellow]\n")
        
        arr_table = Table(show_header=False, box=box.SIMPLE)
        arr_table.add_column("Option", style="bold yellow")
        arr_table.add_column("Type", style="cyan")
        arr_table.add_column("Description", style="white")
        
        arrangements = [
            ("1", "Radio Edit", "3-4 minutes, gets to the point quickly"),
            ("2", "Extended Mix", "6-8 minutes, full DJ-friendly version"),
            ("3", "Tool/Dub", "Minimal version for DJs to mix/layer")
        ]
        
        for option, name, desc in arrangements:
            arr_table.add_row(option, name, desc)
        
        console.print(arr_table)
        
        choice = IntPrompt.ask("Select arrangement", choices=["1", "2", "3"], default=2)
        
        return ["radio", "extended", "tool"][choice - 1]
    
    def _choose_production_time(self, player: Player) -> int:
        """Let player choose how many hours to spend"""
        console.print("\n[bold yellow]How many hours to spend producing?[/bold yellow]\n")
        console.print(f"[cyan]Current energy:[/cyan] {player.energy}/100")
        
        time_table = Table(show_header=False, box=box.SIMPLE)
        time_table.add_column("Option", style="bold yellow")
        time_table.add_column("Time", style="cyan")
        time_table.add_column("Energy Cost", style="red")
        time_table.add_column("Description", style="white")
        
        time_options = [
            ("1", "2 hours", "-10", "Quick sketch, might be rough"),
            ("2", "4 hours", "-15", "Decent production time"),
            ("3", "8 hours", "-25", "Solid session, well-developed track"),
            ("4", "12 hours", "-35", "Marathon session, highly polished")
        ]
        
        max_option = 4
        for i, (option, time, energy, desc) in enumerate(time_options):
            energy_cost = abs(int(energy))
            if player.energy >= energy_cost:
                time_table.add_row(option, time, energy, desc)
            else:
                time_table.add_row(option, time, energy, f"[red]{desc} (NOT ENOUGH ENERGY)[/red]")
                max_option = i
                break
        
        console.print(time_table)
        
        if max_option == 0:
            console.print("[red]You don't have enough energy to produce![/red]")
            return 0
        
        choice = IntPrompt.ask(
            "Select production time",
            choices=[str(i) for i in range(1, max_option + 1)],
            default=min(2, max_option)
        )
        
        return [2, 4, 8, 12][choice - 1]
    
    def show_production_feedback(self, feedback):
        """Display production feedback"""
        console.print("\n[bold cyan]Production Feedback:[/bold cyan]\n")
        
        # Technical feedback
        if feedback.technical_feedback:
            tech_panel = Panel.fit(
                "\n".join(feedback.technical_feedback),
                title="Technical Review",
                border_style="blue"
            )
            console.print(tech_panel)
        
        # Creative feedback
        if feedback.creative_feedback:
            creative_panel = Panel.fit(
                "\n".join(feedback.creative_feedback),
                title="Creative Review",
                border_style="magenta"
            )
            console.print(creative_panel)
        
        # Market feedback
        if feedback.market_feedback:
            market_panel = Panel.fit(
                "\n".join(feedback.market_feedback),
                title="Market Analysis",
                border_style="green"
            )
            console.print(market_panel)
        
        # Quality breakdown
        quality_table = Table(title="Quality Breakdown", show_header=True, box=box.ROUNDED)
        quality_table.add_column("Factor", style="cyan")
        quality_table.add_column("Modifier", style="yellow")
        
        for factor, modifier in feedback.quality_modifiers.items():
            sign = "+" if modifier >= 0 else ""
            quality_table.add_row(factor.capitalize(), f"{sign}{modifier}")
        
        quality_table.add_row("", "")
        quality_table.add_row("[bold]Total Quality[/bold]", f"[bold green]{feedback.total_quality}/100[/bold green]")
        
        console.print(quality_table)
        
        console.print("\n[dim]Press Enter to continue...[/dim]")
        input()