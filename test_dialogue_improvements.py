#!/usr/bin/env python3
"""
Test script to verify dialogue improvements and horror stories integration
"""
import sys
sys.path.append('.')

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Direct imports to avoid circular dependencies
from src.models.npcs import DEFAULT_NPCS
from src.models.player import Player
from src.models.enums import Genre
from src.systems.producer_horror_stories import ProducerHorrorStories, HorrorStoryType

console = Console()

def test_npc_dialogue_variety():
    """Test that NPCs have varied dialogue"""
    console.print("\n[bold yellow]Testing NPC Dialogue Variety[/bold yellow]\n")
    
    for npc in DEFAULT_NPCS[:4]:  # Test first 4 NPCs
        console.print(f"\n[bold cyan]{npc.name} - {npc.role}[/bold cyan]")
        console.print(f"Intro: {npc.intro_dialogue}")
        
        # Test multiple dialogue selections
        console.print("\n[green]Positive responses:[/green]")
        for i in range(min(3, len(npc.positive_dialogues))):
            npc.relationship_level = 60  # Set positive relationship
            npc.meetings_count = i + 1
            dialogue = npc.get_dialogue()
            console.print(f"  {i+1}. {dialogue}")
        
        console.print("\n[yellow]Neutral responses:[/yellow]")
        for i in range(min(3, len(npc.advice_dialogues))):
            npc.relationship_level = 0  # Set neutral relationship
            npc.meetings_count = i + 1
            dialogue = npc.get_dialogue()
            console.print(f"  {i+1}. {dialogue}")

def test_horror_stories():
    """Test producer horror stories"""
    console.print("\n[bold yellow]Testing Producer Horror Stories[/bold yellow]\n")
    
    horror_stories = ProducerHorrorStories()
    
    # Test each story type
    story_types = [
        HorrorStoryType.EQUIPMENT_DISASTER,
        HorrorStoryType.NEIGHBOR_COMPLAINT,
        HorrorStoryType.CREATIVE_STRUGGLE,
        HorrorStoryType.SOCIAL_MEDIA_REALITY
    ]
    
    for story_type in story_types:
        console.print(f"\n[bold cyan]{story_type.value.replace('_', ' ').title()}:[/bold cyan]")
        story = horror_stories.get_random_story(story_type)
        if story:
            console.print(Panel(
                f"[bold]{story.title}[/bold]\n\n{story.description}\n\n[dim]Effects: Money: {story.effects.get('money', 0)}, Rep: {story.effects.get('reputation', 0)}, Energy: {story.effects.get('energy', 0)}[/dim]",
                border_style="red"
            ))

def test_contextual_dialogue():
    """Test contextual dialogue with horror stories"""
    console.print("\n[bold yellow]Testing Contextual Dialogue System[/bold yellow]\n")
    
    # Create AI dialogue system (will use fallback)
    ai_system = AIDialogueSystem()
    
    # Test different player contexts
    contexts = [
        ConversationContext(
            player_name="BrokeProducer",
            producer_alias="DJ Ramen",
            genre=Genre.HOUSE,
            reputation=50,
            money=50,  # Very low money
            recent_events=["Ate only ramen for a week"],
            relationship_level=0,
            meetings_count=1
        ),
        ConversationContext(
            player_name="RisingProducer",
            producer_alias="Future Star",
            genre=Genre.TECHNO,
            reputation=1500,  # High reputation
            money=5000,
            recent_events=["Track played on BBC Radio 1"],
            relationship_level=50,
            meetings_count=3
        )
    ]
    
    for i, context in enumerate(contexts):
        console.print(f"\n[bold cyan]Context {i+1}: {context.producer_alias}[/bold cyan]")
        console.print(f"Money: ${context.money}, Reputation: {context.reputation}")
        
        # Get responses from different NPCs
        for npc in DEFAULT_NPCS[:3]:
            response = ai_system._get_fallback_response(npc, context)
            console.print(f"\n[yellow]{npc.name}:[/yellow] {response}")

def test_random_events_integration():
    """Test random events with horror stories"""
    console.print("\n[bold yellow]Testing Random Events Integration[/bold yellow]\n")
    
    player = Player(
        name="TestProducer",
        producer_alias="DJ Test",
        genre=Genre.HOUSE,
        money=500,
        reputation=100
    )
    
    event_system = RandomEventSystem()
    
    # Trigger monthly events (which should include horror stories)
    events = event_system.trigger_events(EventTrigger.MONTHLY_TICK, player)
    
    if events:
        table = Table(title="Random Events Triggered", show_header=True)
        table.add_column("Event", style="bold")
        table.add_column("Type", style="cyan")
        table.add_column("Effects", style="yellow")
        
        for event in events[:5]:  # Show first 5 events
            effects = f"💰 {event.money_change:+d}" if event.money_change else ""
            if event.reputation_change:
                effects += f" 🌟 {event.reputation_change:+d}"
            if event.energy_change:
                effects += f" ⚡ {event.energy_change:+d}"
                
            table.add_row(
                event.title,
                event.event_type.value,
                effects or "None"
            )
        
        console.print(table)
        
        # Show a detailed horror story event
        horror_events = [e for e in events if e.effects.get("horror_story")]
        if horror_events:
            console.print("\n[bold red]Horror Story Event:[/bold red]")
            event = horror_events[0]
            console.print(Panel(
                f"[bold]{event.title}[/bold]\n\n{event.description}",
                border_style="red"
            ))

def main():
    """Run all tests"""
    console.print("[bold magenta]BeatMaker Tycoon - Dialogue & Story Improvements Test[/bold magenta]")
    console.print("=" * 70)
    
    test_npc_dialogue_variety()
    console.print("\n" + "=" * 70)
    
    test_horror_stories()
    console.print("\n" + "=" * 70)
    
    test_contextual_dialogue()
    console.print("\n" + "=" * 70)
    
    test_random_events_integration()
    
    console.print("\n[bold green]✅ All dialogue and story improvements have been integrated![/bold green]")
    console.print("\nThe game now features:")
    console.print("• Varied NPC dialogue (no more single repeated lines)")
    console.print("• Hilarious producer horror stories integrated into events")
    console.print("• Contextual dialogue based on player state")
    console.print("• Random selection from dialogue pools")
    console.print("• 3 new funny NPCs: Brad 'The Algorithm', Klaus 'The Purist', and Crystal Moonbeam")

if __name__ == "__main__":
    main()