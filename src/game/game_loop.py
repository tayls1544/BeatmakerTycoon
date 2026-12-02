"""
Main game loop for BeatMaker Tycoon
"""
from typing import List, Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt, Prompt
from rich.text import Text
from rich import box

from .game_state import GameState
from .actions import ActionManager, ActionType, ActionResult
from ..ui.display import GameDisplay
from ..ui.conversation import ConversationUI
from ..systems.ai_dialogue import NPCConversationManager
from ..models import DEFAULT_NPCS

console = Console()

class GameLoop:
    """Main game loop manager"""
    
    def __init__(self, game_state: GameState):
        self.game_state = game_state
        self.action_manager = ActionManager()
        self.conversation_manager = NPCConversationManager(use_ai=True)
        self.conversation_ui = ConversationUI(self.conversation_manager)
        self.actions_this_month = []
        self.max_actions_per_month = 3
    
    def run(self):
        """Run the main game loop"""
        console.print("[bold green]🎵 Welcome to BeatMaker Tycoon! 🎵[/bold green]")
        console.print(f"[cyan]Starting your journey as {self.game_state.player.producer_alias}[/cyan]")
        
        while True:
            try:
                # Check game over conditions
                if self.game_state.is_game_over():
                    self._handle_game_over()
                    break
                
                # Check victory conditions
                if self.game_state.has_won():
                    self._handle_victory()
                    break
                
                # Start new month
                self._start_new_month()
                
                # Monthly action phase
                self._monthly_action_phase()
                
                # End of month
                self._end_month()
                
            except KeyboardInterrupt:
                console.print("\n[yellow]Game interrupted. Saving progress...[/yellow]")
                break
            except Exception as e:
                console.print(f"\n[red]Game error: {e}[/red]")
                break
    
    def _start_new_month(self):
        """Start a new month"""
        console.clear()
        GameDisplay.show_header(self.game_state)
        
        # Show monthly briefing
        self._show_monthly_briefing()
        
        # Reset monthly actions
        self.actions_this_month = []
        
        # Natural sobriety recovery over time
        if self.game_state.player.sobriety_level < 100:
            recovery = min(20, 100 - self.game_state.player.sobriety_level)
            self.game_state.player.sober_up(recovery)
            if recovery > 0:
                console.print(f"[cyan]🌅 You've sobered up a bit (+{recovery} sobriety)[/cyan]")
        
        # Hangover recovery
        if self.game_state.player.hangover_level > 0:
            recovery = min(15, self.game_state.player.hangover_level)
            self.game_state.player.recover_from_hangover(recovery)
            if recovery > 0:
                console.print(f"[green]💊 Feeling better (-{recovery} hangover)[/green]")
        
        console.print("\n[dim]Press Enter to begin your monthly activities...[/dim]")
        input()
    
    def _show_monthly_briefing(self):
        """Show monthly briefing with current status"""
        briefing_table = Table(title="Monthly Briefing", show_header=False, box=box.ROUNDED)
        briefing_table.add_column("Item", style="bold cyan")
        briefing_table.add_column("Status", style="white")
        
        # Current stats
        briefing_table.add_row("💰 Budget", f"${self.game_state.player.money:,}")
        briefing_table.add_row("⚡ Energy", f"{self.game_state.player.energy}/100")
        briefing_table.add_row("🌟 Reputation", f"{self.game_state.player.reputation} ({self.game_state.player.get_reputation_level()})")
        briefing_table.add_row("🎵 Tracks", f"{self.game_state.portfolio.total_tracks_produced} produced")
        
        # Sobriety and hangover status
        if self.game_state.player.sobriety_level < 90:
            briefing_table.add_row("🍺 Sobriety", f"{self.game_state.player.sobriety_level}/100 ({self.game_state.player.get_sobriety_description()})")
        
        if self.game_state.player.hangover_level > 0:
            briefing_table.add_row("🤢 Hangover", f"{self.game_state.player.hangover_level}/100 ({self.game_state.player.get_hangover_description()})")
        
        # Drunk tracks counter
        if self.game_state.player.drunk_tracks_made > 0:
            briefing_table.add_row("🍷 Drunk Tracks", f"{self.game_state.player.drunk_tracks_made} regrettable decisions")
        
        # Neighbor complaints
        if self.game_state.player.neighbor_complaints > 0:
            briefing_table.add_row("😤 Complaints", f"{self.game_state.player.neighbor_complaints} from Mrs. Henderson")
        
        # Equipment status
        equipment_status = "Basic setup" if self.game_state.equipment.has_basic_setup() else "No DAW!"
        briefing_table.add_row("🎛️ Studio", equipment_status)
        
        # Monthly costs preview
        monthly_costs = self.game_state.player.get_monthly_costs()
        briefing_table.add_row("📊 Monthly Costs", f"${monthly_costs}")
        
        console.print(briefing_table)
        
        # Show special events or seasonal info
        if self.game_state.current_date.is_festival_season():
            console.print("\n[yellow]🎪 Festival season is here! Great time for gig opportunities.[/yellow]")
        
        if self.game_state.current_date.is_conference_month():
            console.print("\n[cyan]🎤 Major music conference this month - perfect for networking![/cyan]")
    
    def _monthly_action_phase(self):
        """Handle monthly actions"""
        while len(self.actions_this_month) < self.max_actions_per_month:
            console.clear()
            GameDisplay.show_header(self.game_state)
            
            # Show available actions
            self._show_action_menu()
            
            # Get player choice
            choice = self._get_player_action_choice()
            
            if choice == "end_month":
                break
            elif choice == "talk_to_npc":
                self._handle_npc_conversation()
            elif choice == "view_stats":
                self._show_detailed_stats()
            elif choice in ActionType.__members__.values():
                self._perform_action(choice)
    
    def _show_action_menu(self):
        """Display the action menu"""
        console.print(f"\n[bold]Month {self.game_state.stats.months_played + 1} - Actions Remaining: {self.max_actions_per_month - len(self.actions_this_month)}[/bold]")
        
        # Show available actions
        action_table = Table(title="Available Actions", show_header=True, box=box.ROUNDED)
        action_table.add_column("Option", style="bold yellow", width=8)
        action_table.add_column("Action", style="bold white")
        action_table.add_column("Energy", style="cyan", justify="center")
        action_table.add_column("Cost", style="green", justify="center")
        action_table.add_column("Status", style="white")
        
        available_actions = self.action_manager.get_available_actions(self.game_state)
        
        for i, (action_type, action, can_perform, reason) in enumerate(available_actions, 1):
            status = "✓ Available" if can_perform else f"✗ {reason}"
            status_color = "green" if can_perform else "red"
            
            action_table.add_row(
                str(i),
                f"{action.name}\n[dim]{action.description}[/dim]",
                f"{action.energy_cost}",
                f"${action.money_cost}" if action.money_cost > 0 else "Free",
                f"[{status_color}]{status}[/{status_color}]"
            )
        
        console.print(action_table)
        
        # Additional options
        console.print("\n[bold]Other Options:[/bold]")
        console.print(f"[yellow]{len(available_actions) + 1}.[/yellow] Talk to NPC")
        console.print(f"[yellow]{len(available_actions) + 2}.[/yellow] View detailed stats")
        console.print(f"[yellow]{len(available_actions) + 3}.[/yellow] End month early")
    
    def _get_player_action_choice(self) -> str:
        """Get player's action choice"""
        available_actions = self.action_manager.get_available_actions(self.game_state)
        max_option = len(available_actions) + 3
        
        try:
            choice = IntPrompt.ask(
                "Choose an action",
                choices=[str(i) for i in range(1, max_option + 1)],
                default=1
            )
            
            if choice <= len(available_actions):
                # Action choice
                action_type, _, can_perform, _ = available_actions[choice - 1]
                if can_perform:
                    return action_type
                else:
                    console.print("[red]That action is not available![/red]")
                    input("Press Enter to continue...")
                    return self._get_player_action_choice()
            elif choice == len(available_actions) + 1:
                return "talk_to_npc"
            elif choice == len(available_actions) + 2:
                return "view_stats"
            elif choice == len(available_actions) + 3:
                return "end_month"
        except KeyboardInterrupt:
            return "end_month"
        
        return self._get_player_action_choice()
    
    def _perform_action(self, action_type: ActionType):
        """Perform the selected action"""
        result = self.action_manager.perform_action(action_type, self.game_state)
        self.actions_this_month.append(result)
        
        # Display result
        self._display_action_result(result)
    
    def _display_action_result(self, result: ActionResult):
        """Display the result of an action"""
        console.clear()
        GameDisplay.show_header(self.game_state)
        
        # Create result panel
        result_color = "green" if result.success else "red"
        result_panel = Panel(
            Text(result.message, style=f"bold {result_color}"),
            title="Action Result",
            border_style=result_color
        )
        console.print(result_panel)
        
        # Show changes
        if result.success:
            changes_table = Table(title="Changes", show_header=False, box=box.SIMPLE)
            changes_table.add_column("Change", style="bold")
            changes_table.add_column("Value", style="white")
            
            if result.money_change != 0:
                color = "green" if result.money_change > 0 else "red"
                sign = "+" if result.money_change > 0 else ""
                changes_table.add_row("💰 Money", f"[{color}]{sign}${result.money_change}[/{color}]")
            
            if result.reputation_change != 0:
                color = "green" if result.reputation_change > 0 else "red"
                sign = "+" if result.reputation_change > 0 else ""
                changes_table.add_row("🌟 Reputation", f"[{color}]{sign}{result.reputation_change}[/{color}]")
            
            if result.energy_cost > 0:
                changes_table.add_row("⚡ Energy", f"[red]-{result.energy_cost}[/red]")
            
            # Show skill gains
            if result.skill_gains:
                for skill, gain in result.skill_gains.items():
                    changes_table.add_row(f"📈 {skill.value}", f"[green]+{gain}[/green]")
            
            console.print(changes_table)
        
        # Show special events
        if result.special_events:
            console.print("\n[bold]Special Events:[/bold]")
            for event in result.special_events:
                console.print(f"  • {event}")
        
        console.print("\n[dim]Press Enter to continue...[/dim]")
        input()
    
    def _handle_npc_conversation(self):
        """Handle NPC conversation"""
        console.clear()
        console.print("[bold]Choose someone to talk to:[/bold]")
        
        # Show available NPCs
        npc_table = Table(show_header=True, box=box.ROUNDED)
        npc_table.add_column("Option", style="bold yellow", width=8)
        npc_table.add_column("Name", style="bold white")
        npc_table.add_column("Role", style="cyan")
        npc_table.add_column("Relationship", style="white")
        
        for i, npc in enumerate(self.game_state.npcs, 1):
            relationship = self._get_relationship_color(npc.relationship_level)
            npc_table.add_row(
                str(i),
                npc.name,
                npc.role,
                relationship
            )
        
        console.print(npc_table)
        
        try:
            choice = IntPrompt.ask(
                "Choose an NPC to talk to",
                choices=[str(i) for i in range(1, len(self.game_state.npcs) + 1)],
                default=1
            )
            
            selected_npc = self.game_state.npcs[choice - 1]
            self.conversation_ui.start_conversation(selected_npc, self.game_state)
        except KeyboardInterrupt:
            pass
    
    def _get_relationship_color(self, level: int) -> str:
        """Get colored relationship description"""
        if level > 50:
            return "[green]Good[/green]"
        elif level > 0:
            return "[yellow]Neutral+[/yellow]"
        elif level > -25:
            return "[yellow]Neutral[/yellow]"
        else:
            return "[red]Poor[/red]"
    
    def _show_detailed_stats(self):
        """Show detailed player statistics"""
        console.clear()
        GameDisplay.show_header(self.game_state)
        GameDisplay.show_player_stats(self.game_state.player)
        GameDisplay.show_equipment(self.game_state.equipment)
        
        # Show portfolio summary
        if self.game_state.portfolio.tracks:
            console.print("\n[bold]Recent Tracks:[/bold]")
            for track in self.game_state.portfolio.tracks[-3:]:
                console.print(f"  • {track.title} (Quality: {track.quality}/100)")
        
        console.print("\n[dim]Press Enter to continue...[/dim]")
        input()
    
    def _end_month(self):
        """End the current month"""
        # Show monthly summary
        GameDisplay.show_monthly_summary(
            self.game_state,
            [result.message for result in self.actions_this_month if result.success]
        )
        
        # Advance to next month
        self.game_state.advance_month()
    
    def _handle_game_over(self):
        """Handle game over scenario"""
        reason = "You ran out of money and couldn't continue your music career."
        GameDisplay.show_game_over(self.game_state, reason)
        
        console.print("\n[dim]Press Enter to exit...[/dim]")
        input()
    
    def _handle_victory(self):
        """Handle victory scenario"""
        GameDisplay.show_victory(self.game_state)
        
        console.print("\n[dim]Press Enter to exit...[/dim]")
        input()