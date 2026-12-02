"""
Equipment shopping and management UI for BeatMaker Tycoon
"""
from typing import List, Optional, Tuple
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich import print as rich_print

from ..models.equipment import EquipmentItem, EquipmentCategory, EquipmentTier, EquipmentCondition
from ..models.player import Player
from ..game.game_state import GameState

class EquipmentUI:
    """Interactive equipment shopping and management interface"""
    
    def __init__(self):
        self.console = Console()
    
    def show_equipment_shop(self, game_state: GameState) -> Optional[EquipmentItem]:
        """Show equipment shopping interface and return selected item"""
        while True:
            self.console.clear()
            
            # Show header
            self.console.print(Panel.fit(
                "[bold cyan]🛒 EQUIPMENT SHOP[/bold cyan]\n"
                "[yellow]Professional Music Production Gear[/yellow]",
                style="cyan"
            ))
            
            # Show player info
            player = game_state.player
            self.console.print(f"\n💰 Money: ${player.money:,}")
            self.console.print(f"⭐ Reputation: {player.reputation}")
            self.console.print(f"🏠 Setup Rating: {game_state.equipment.setup_rating}/100")
            
            # Show category menu
            categories = self._get_available_categories(game_state)
            category_choice = self._show_category_menu(categories)
            
            if category_choice is None:
                return None  # User cancelled
            
            # Show equipment in selected category
            equipment_list = self._get_category_equipment(game_state, category_choice)
            if not equipment_list:
                self.console.print(f"\n[yellow]No equipment available in {category_choice.value}[/yellow]")
                input("\nPress Enter to continue...")
                continue
            
            # Show equipment selection
            selected_item = self._show_equipment_list(equipment_list, player)
            
            if selected_item is None:
                continue  # Go back to category menu
            
            # Show equipment details and confirm purchase
            if self._show_equipment_details(selected_item, player):
                return selected_item
    
    def _get_available_categories(self, game_state: GameState) -> List[EquipmentCategory]:
        """Get categories that have available equipment"""
        available_categories = set()
        for item in game_state.equipment_catalog:
            if item.unlocked_at_reputation <= game_state.player.reputation:
                available_categories.add(item.category)
        return sorted(list(available_categories), key=lambda x: x.value)
    
    def _show_category_menu(self, categories: List[EquipmentCategory]) -> Optional[EquipmentCategory]:
        """Show equipment category selection menu"""
        self.console.print("\n[bold]📂 EQUIPMENT CATEGORIES:[/bold]")
        
        # Create categories table
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("#", style="dim", width=3)
        table.add_column("Category", style="cyan", min_width=20)
        table.add_column("Description", style="white")
        
        category_descriptions = {
            EquipmentCategory.DAW: "Digital Audio Workstations - Your music production software",
            EquipmentCategory.AUDIO_INTERFACE: "Audio Interfaces - Connect your gear to your computer",
            EquipmentCategory.STUDIO_MONITORS: "Studio Monitors - Accurate speakers for mixing",
            EquipmentCategory.HEADPHONES: "Headphones - Critical listening and monitoring",
            EquipmentCategory.SYNTHESIZER: "Synthesizers - Hardware synths for unique sounds",
            EquipmentCategory.DRUM_MACHINE: "Drum Machines - Beat making and sampling",
            EquipmentCategory.MIDI_CONTROLLER: "MIDI Controllers - Hands-on control of your DAW",
            EquipmentCategory.MICROPHONE: "Microphones - Capture vocals and instruments",
            EquipmentCategory.MIXING_CONSOLE: "Mixing Consoles - Professional mixing desks",
            EquipmentCategory.ACOUSTIC_TREATMENT: "Acoustic Treatment - Improve your room sound",
            EquipmentCategory.STUDIO_FURNITURE: "Studio Furniture - Organize your workspace",
            EquipmentCategory.PLUGINS: "VST Plugins - Software instruments and effects"
        }
        
        for i, category in enumerate(categories, 1):
            description = category_descriptions.get(category, "Professional music equipment")
            table.add_row(str(i), category.value, description)
        
        table.add_row("0", "[dim]← Back[/dim]", "[dim]Return to main menu[/dim]")
        
        self.console.print(table)
        
        while True:
            try:
                choice = Prompt.ask("\n[bold]Select category", default="0")
                
                if choice == "0":
                    return None
                
                choice_num = int(choice)
                if 1 <= choice_num <= len(categories):
                    return categories[choice_num - 1]
                else:
                    self.console.print("[red]Invalid choice. Please try again.[/red]")
            except ValueError:
                self.console.print("[red]Please enter a valid number.[/red]")
            except (EOFError, KeyboardInterrupt):
                # Handle input interruption gracefully
                self.console.print("\n[yellow]Equipment shopping cancelled.[/yellow]")
                return None
    
    def _get_category_equipment(self, game_state: GameState, category: EquipmentCategory) -> List[EquipmentItem]:
        """Get equipment items in a specific category"""
        items = []
        for item in game_state.equipment_catalog:
            if (item.category == category and 
                item.unlocked_at_reputation <= game_state.player.reputation and
                not item.owned):
                items.append(item)
        
        # Sort by price (ascending)
        return sorted(items, key=lambda x: x.get_current_price())
    
    def _show_equipment_list(self, equipment_list: List[EquipmentItem], player: Player) -> Optional[EquipmentItem]:
        """Show list of equipment in category"""
        self.console.print(f"\n[bold]🎛️ AVAILABLE EQUIPMENT:[/bold]")
        
        # Create equipment table
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("#", style="dim", width=3)
        table.add_column("Equipment", style="cyan", min_width=25)
        table.add_column("Brand", style="yellow", width=12)
        table.add_column("Price", style="green", width=10)
        table.add_column("Tier", style="blue", width=12)
        table.add_column("Can Afford", style="white", width=10)
        
        for i, item in enumerate(equipment_list, 1):
            price = item.get_current_price()
            can_afford = "✅ Yes" if player.can_afford(price) else "❌ No"
            
            # Color code based on affordability
            price_style = "green" if player.can_afford(price) else "red"
            
            table.add_row(
                str(i),
                item.name,
                item.brand,
                f"[{price_style}]${price:,}[/{price_style}]",
                item.tier.value[0],
                can_afford
            )
        
        table.add_row("0", "[dim]← Back[/dim]", "", "", "", "")
        
        self.console.print(table)
        
        while True:
            try:
                choice = Prompt.ask("\n[bold]Select equipment for details", default="0")
                
                if choice == "0":
                    return None
                
                choice_num = int(choice)
                if 1 <= choice_num <= len(equipment_list):
                    return equipment_list[choice_num - 1]
                else:
                    self.console.print("[red]Invalid choice. Please try again.[/red]")
            except ValueError:
                self.console.print("[red]Please enter a valid number.[/red]")
            except (EOFError, KeyboardInterrupt):
                # Handle input interruption gracefully
                self.console.print("\n[yellow]Equipment selection cancelled.[/yellow]")
                return None
    
    def _show_equipment_details(self, item: EquipmentItem, player: Player) -> bool:
        """Show detailed equipment info and confirm purchase"""
        self.console.clear()
        
        # Create detailed info panel
        price = item.get_current_price()
        can_afford = player.can_afford(price)
        
        # Build equipment info
        info_text = f"[bold cyan]{item.name}[/bold cyan]\n"
        info_text += f"[yellow]Brand:[/yellow] {item.brand}\n"
        info_text += f"[yellow]Category:[/yellow] {item.category.value}\n"
        info_text += f"[yellow]Tier:[/yellow] {item.tier.value[0]}\n"
        info_text += f"[yellow]Condition:[/yellow] {item.current_condition.value[0]}\n"
        
        if can_afford:
            info_text += f"[yellow]Price:[/yellow] [green]${price:,}[/green]\n"
        else:
            info_text += f"[yellow]Price:[/yellow] [red]${price:,}[/red] (Can't afford)\n"
        
        info_text += f"\n[bold]Description:[/bold]\n{item.description}\n"
        
        if item.real_world_info:
            info_text += f"\n[bold]Real-World Info:[/bold]\n{item.real_world_info}\n"
        
        # Show bonuses
        if item.stats:
            bonuses = []
            if item.stats.composition_bonus > 0:
                bonuses.append(f"Composition: +{item.stats.composition_bonus}")
            if item.stats.mixing_bonus > 0:
                bonuses.append(f"Mixing: +{item.stats.mixing_bonus}")
            if item.stats.mastering_bonus > 0:
                bonuses.append(f"Mastering: +{item.stats.mastering_bonus}")
            if item.stats.sound_design_bonus > 0:
                bonuses.append(f"Sound Design: +{item.stats.sound_design_bonus}")
            if item.stats.creativity_bonus > 0:
                bonuses.append(f"Creativity: +{item.stats.creativity_bonus}")
            if item.stats.efficiency_bonus > 0:
                bonuses.append(f"Efficiency: +{item.stats.efficiency_bonus}")
            
            if bonuses:
                info_text += f"\n[bold green]Bonuses:[/bold green]\n" + " | ".join(bonuses) + "\n"
        
        # Show genre bonuses
        if item.stats and item.stats.genre_bonuses:
            genre_text = ", ".join([f"{genre.value}: +{int((mult-1)*100)}%" 
                                  for genre, mult in item.stats.genre_bonuses.items()])
            info_text += f"\n[bold blue]Genre Bonuses:[/bold blue]\n{genre_text}\n"
        
        # Show requirements
        if item.requires_equipment:
            info_text += f"\n[bold red]Requires:[/bold red] {', '.join(item.requires_equipment)}\n"
        
        if item.stats and item.stats.requires_experience > 0:
            info_text += f"\n[bold red]Experience Required:[/bold red] {item.stats.requires_experience} skill points\n"
        
        self.console.print(Panel(info_text, title="🎛️ Equipment Details", border_style="cyan"))
        
        # Show current money
        self.console.print(f"\n💰 Your Money: ${player.money:,}")
        
        if not can_afford:
            self.console.print(f"\n[red]❌ You need ${price - player.money:,} more to afford this equipment.[/red]")
            try:
                input("\nPress Enter to continue...")
            except (EOFError, KeyboardInterrupt):
                pass  # Just continue if input fails
            return False
        
        # Confirm purchase
        self.console.print(f"\n[green]✅ You can afford this equipment![/green]")
        try:
            return Confirm.ask(f"\n[bold]Purchase {item.name} for ${price:,}?[/bold]", default=False)
        except (EOFError, KeyboardInterrupt):
            self.console.print("\n[yellow]Purchase cancelled.[/yellow]")
            return False
    
    def show_owned_equipment(self, game_state: GameState):
        """Show player's current equipment"""
        self.console.clear()
        
        self.console.print(Panel.fit(
            "[bold cyan]🏠 YOUR STUDIO SETUP[/bold cyan]\n"
            f"[yellow]Setup Rating: {game_state.equipment.setup_rating}/100[/yellow]",
            style="cyan"
        ))
        
        equipment = game_state.equipment.get_all_equipment()
        
        if not equipment:
            self.console.print("\n[yellow]No equipment owned yet. Visit the equipment shop to get started![/yellow]")
            try:
                input("\nPress Enter to continue...")
            except (EOFError, KeyboardInterrupt):
                pass
            return
        
        # Show equipment by category
        categories = {}
        for item in equipment:
            if item.category not in categories:
                categories[item.category] = []
            categories[item.category].append(item)
        
        for category, items in categories.items():
            table = Table(title=f"{category.value}", show_header=True, header_style="bold magenta")
            table.add_column("Equipment", style="cyan", min_width=25)
            table.add_column("Brand", style="yellow", width=12)
            table.add_column("Value", style="green", width=10)
            table.add_column("Bonuses", style="blue", min_width=20)
            
            for item in items:
                bonuses = []
                if item.quality_bonus > 0:
                    bonuses.append(f"Quality: +{item.quality_bonus}")
                if item.stats:
                    if item.stats.composition_bonus > 0:
                        bonuses.append(f"Comp: +{item.stats.composition_bonus}")
                    if item.stats.mixing_bonus > 0:
                        bonuses.append(f"Mix: +{item.stats.mixing_bonus}")
                
                bonus_text = " | ".join(bonuses) if bonuses else "None"
                
                table.add_row(
                    item.name,
                    item.brand,
                    f"${item.purchase_price or item.price:,}",
                    bonus_text
                )
            
            self.console.print(table)
            self.console.print()
        
        # Show missing essentials
        missing = game_state.equipment.get_missing_essentials()
        if missing:
            self.console.print(f"[yellow]⚠️ Missing Essential Equipment:[/yellow] {', '.join(missing)}")
        
        try:
            input("\nPress Enter to continue...")
        except (EOFError, KeyboardInterrupt):
            pass