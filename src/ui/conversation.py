"""
Conversation UI for BeatMaker Tycoon
"""
from typing import List, Optional
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
from rich.columns import Columns
from rich.table import Table

from ..models import NPC
from ..game.game_state import GameState
from ..systems.ai_dialogue import NPCConversationManager

console = Console()

class ConversationUI:
    """UI for NPC conversations"""
    
    def __init__(self, conversation_manager: NPCConversationManager):
        self.conversation_manager = conversation_manager
        self.current_conversation = []
    
    def start_conversation(self, npc: NPC, game_state: GameState):
        """Start a conversation with an NPC"""
        console.clear()
        
        # Show NPC info
        self._show_npc_header(npc)
        
        # Get initial response
        npc_response = self.conversation_manager.start_conversation(npc, game_state)
        self.current_conversation = [("NPC", npc_response)]
        
        # Show conversation and handle player input
        self._conversation_loop(npc, game_state)
    
    def _show_npc_header(self, npc: NPC):
        """Display NPC information"""
        # Create NPC info panel
        info_table = Table(show_header=False, box=None, padding=0)
        info_table.add_column("", style="bold cyan")
        info_table.add_column("", style="white")
        
        info_table.add_row("Name:", npc.name)
        info_table.add_row("Role:", npc.role)
        info_table.add_row("Relationship:", self._get_relationship_description(npc.relationship_level))
        info_table.add_row("Meetings:", str(npc.meetings_count))
        
        console.print(Panel(
            info_table,
            title=f"[bold magenta]Conversation with {npc.name}[/bold magenta]",
            border_style="magenta"
        ))
    
    def _conversation_loop(self, npc: NPC, game_state: GameState):
        """Main conversation loop"""
        while True:
            # Display current conversation
            self._display_conversation()
            
            # Get player input
            console.print("\n[dim]Options:[/dim]")
            console.print("[yellow]1.[/yellow] Respond to conversation")
            console.print("[yellow]2.[/yellow] Ask about music industry")
            console.print("[yellow]3.[/yellow] Ask for advice")
            console.print("[yellow]4.[/yellow] Try to improve relationship")
            console.print("[yellow]5.[/yellow] End conversation")
            
            choice = Prompt.ask(
                "Choose an option",
                choices=["1", "2", "3", "4", "5"],
                default="1"
            )
            
            if choice == "1":
                self._handle_free_response(npc, game_state)
            elif choice == "2":
                self._handle_industry_question(npc, game_state)
            elif choice == "3":
                self._handle_advice_request(npc, game_state)
            elif choice == "4":
                self._handle_relationship_building(npc, game_state)
            elif choice == "5":
                self._end_conversation(npc)
                break
    
    def _display_conversation(self):
        """Display the current conversation"""
        console.print("\n[bold]Conversation:[/bold]")
        
        for i, (speaker, message) in enumerate(self.current_conversation):
            if speaker == "NPC":
                console.print(f"[cyan]{message}[/cyan]")
            else:
                console.print(f"[green]You: {message}[/green]")
            
            if i < len(self.current_conversation) - 1:
                console.print()
    
    def _handle_free_response(self, npc: NPC, game_state: GameState):
        """Handle free-form player response"""
        player_message = Prompt.ask("\nWhat do you say?")
        
        if player_message.strip():
            self.current_conversation.append(("Player", player_message))
            
            # Get AI response
            npc_response = self.conversation_manager.respond_to_player(
                npc, game_state, player_message
            )
            self.current_conversation.append(("NPC", npc_response))
            
            # Update relationship based on response quality
            self._update_relationship(npc, player_message)
    
    def _handle_industry_question(self, npc: NPC, game_state: GameState):
        """Handle industry-specific questions"""
        questions = [
            "What's the current state of the music industry?",
            "How do I get my music heard by the right people?",
            "What are labels looking for right now?",
            "How important is social media presence?",
            "What's the biggest mistake new producers make?"
        ]
        
        console.print("\n[bold]Industry Questions:[/bold]")
        for i, question in enumerate(questions, 1):
            console.print(f"[yellow]{i}.[/yellow] {question}")
        
        choice = Prompt.ask(
            "Choose a question",
            choices=[str(i) for i in range(1, len(questions) + 1)],
            default="1"
        )
        
        selected_question = questions[int(choice) - 1]
        self.current_conversation.append(("Player", selected_question))
        
        # Get AI response
        npc_response = self.conversation_manager.respond_to_player(
            npc, game_state, selected_question
        )
        self.current_conversation.append(("NPC", npc_response))
        
        # Industry questions usually improve relationship slightly
        npc.improve_relationship(5)
    
    def _handle_advice_request(self, npc: NPC, game_state: GameState):
        """Handle advice requests"""
        advice_request = f"I'm a {game_state.player.genre.value} producer with {game_state.player.reputation} reputation. What advice do you have for me?"
        
        self.current_conversation.append(("Player", advice_request))
        
        # Get AI response
        npc_response = self.conversation_manager.respond_to_player(
            npc, game_state, advice_request
        )
        self.current_conversation.append(("NPC", npc_response))
        
        # Advice requests improve relationship if NPC is helpful
        if npc.personality.helpfulness > 50:
            npc.improve_relationship(10)
        else:
            npc.improve_relationship(2)
    
    def _handle_relationship_building(self, npc: NPC, game_state: GameState):
        """Handle relationship building attempts"""
        networking_attempts = [
            "I really admire your work in the industry",
            "Would you be interested in collaborating sometime?",
            "I'd love to learn more about your experiences",
            "Can I buy you a coffee and pick your brain?",
            "I think we could help each other out"
        ]
        
        console.print("\n[bold]Networking Approaches:[/bold]")
        for i, attempt in enumerate(networking_attempts, 1):
            console.print(f"[yellow]{i}.[/yellow] {attempt}")
        
        choice = Prompt.ask(
            "Choose your approach",
            choices=[str(i) for i in range(1, len(networking_attempts) + 1)],
            default="1"
        )
        
        selected_attempt = networking_attempts[int(choice) - 1]
        self.current_conversation.append(("Player", selected_attempt))
        
        # Get AI response
        npc_response = self.conversation_manager.respond_to_player(
            npc, game_state, selected_attempt
        )
        self.current_conversation.append(("NPC", npc_response))
        
        # Relationship building success depends on NPC personality and current relationship
        self._handle_networking_outcome(npc, selected_attempt)
    
    def _handle_networking_outcome(self, npc: NPC, attempt: str):
        """Handle the outcome of networking attempts"""
        base_change = 5
        
        # Modify based on personality
        if npc.personality.friendliness > 70:
            base_change += 5
        elif npc.personality.friendliness < 30:
            base_change -= 5
        
        if npc.personality.ego > 80:
            base_change -= 3  # Ego makes them harder to impress
        
        # Modify based on current relationship
        if npc.relationship_level < -50:
            base_change -= 10  # Hard to recover from bad relationship
        elif npc.relationship_level > 50:
            base_change += 5  # Easier to improve good relationship
        
        # Apply change
        if base_change > 0:
            npc.improve_relationship(base_change)
            console.print(f"[green]✓ {npc.name} seems to appreciate your approach[/green]")
        elif base_change < 0:
            npc.damage_relationship(abs(base_change))
            console.print(f"[red]✗ {npc.name} didn't respond well to that[/red]")
        else:
            console.print(f"[yellow]- {npc.name} seems neutral about your approach[/yellow]")
    
    def _update_relationship(self, npc: NPC, player_message: str):
        """Update relationship based on player message"""
        # Simple sentiment analysis based on message content
        positive_words = ["thank", "great", "awesome", "love", "amazing", "respect"]
        negative_words = ["suck", "terrible", "awful", "hate", "stupid", "bad"]
        
        message_lower = player_message.lower()
        
        positive_count = sum(1 for word in positive_words if word in message_lower)
        negative_count = sum(1 for word in negative_words if word in message_lower)
        
        if positive_count > negative_count:
            npc.improve_relationship(3)
        elif negative_count > positive_count:
            npc.damage_relationship(5)
    
    def _end_conversation(self, npc: NPC):
        """End the conversation"""
        console.print(f"\n[dim]Conversation with {npc.name} ended.[/dim]")
        
        # Show relationship change
        if npc.meetings_count > 0:
            console.print(f"[cyan]Relationship level: {npc.relationship_level}[/cyan]")
        
        console.print("[dim]Press Enter to continue...[/dim]")
        input()
    
    def _get_relationship_description(self, level: int) -> str:
        """Get descriptive relationship level"""
        if level > 75:
            return "[green]Excellent[/green]"
        elif level > 50:
            return "[green]Good[/green]"
        elif level > 25:
            return "[yellow]Neutral+[/yellow]"
        elif level > -25:
            return "[yellow]Neutral[/yellow]"
        elif level > -50:
            return "[red]Poor[/red]"
        else:
            return "[red]Terrible[/red]"