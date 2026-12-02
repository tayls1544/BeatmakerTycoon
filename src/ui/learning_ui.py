"""
Learning UI for BeatMaker Tycoon
"""
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt, Confirm
from rich.columns import Columns
from rich.progress import BarColumn, Progress, TextColumn
from rich import box

from ..systems.enhanced_learning import EnhancedLearningSystem, LearningMethod, DAWChoice
from ..models import Player, SkillType

console = Console()

class LearningUI:
    """UI for enhanced learning system"""
    
    def __init__(self):
        self.learning_system = EnhancedLearningSystem()
    
    def show_learning_menu(self, player: Player) -> tuple[SkillType, LearningMethod, str]:
        """Show learning menu and get player choices"""
        console.clear()
        console.print(Panel.fit(
            "[bold cyan]📚 Learning & Skill Development 📚[/bold cyan]\n\n"
            f"[yellow]Producer:[/yellow] {player.producer_alias}\n"
            f"[yellow]Available Money:[/yellow] ${player.money:,}\n"
            f"[yellow]Energy:[/yellow] {player.energy}/100",
            border_style="cyan"
        ))
        
        # Show current skill levels
        self._show_skill_overview(player)
        
        # Show recommendations
        self._show_recommendations(player)
        
        # Choose skill to learn
        skill = self._choose_skill_to_learn(player)
        
        # Choose learning method
        method = self._choose_learning_method(player)
        
        # Choose specific tutorial if applicable
        tutorial = self._choose_tutorial(skill, player) if method == LearningMethod.YOUTUBE_TUTORIAL else None
        
        return skill, method, tutorial
    
    def _show_skill_overview(self, player: Player):
        """Show current skill levels with progress bars"""
        console.print("\n[bold yellow]Current Skill Levels:[/bold yellow]\n")
        
        skills = [
            (SkillType.COMPOSITION, player.skills.composition, "🎼"),
            (SkillType.MIXING, player.skills.mixing, "🎛️"),
            (SkillType.MASTERING, player.skills.mastering, "🎚️"),
            (SkillType.SOUND_DESIGN, player.skills.sound_design, "🔊"),
            (SkillType.BUSINESS, player.skills.business, "💼"),
            (SkillType.NETWORKING, player.skills.networking, "🤝")
        ]
        
        with Progress(
            TextColumn("[bold blue]{task.description}"),
            BarColumn(bar_width=20),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=console
        ) as progress:
            for skill, level, emoji in skills:
                skill_name = self.learning_system.skill_info.get(skill, {}).get("name", skill.value)
                task = progress.add_task(f"{emoji} {skill_name}", total=100)
                progress.update(task, completed=level)
    
    def _show_recommendations(self, player: Player):
        """Show personalized learning recommendations"""
        console.print("\n[bold yellow]Recommendations:[/bold yellow]\n")
        
        recommendations = self.learning_system.get_learning_recommendations(player)
        
        rec_table = Table(show_header=False, box=box.SIMPLE)
        rec_table.add_column("Skill", style="cyan")
        rec_table.add_column("Recommendation", style="white")
        
        for skill, recommendation in recommendations.items():
            skill_name = self.learning_system.skill_info.get(skill, {}).get("name", skill.value)
            rec_table.add_row(f"📈 {skill_name}", recommendation)
        
        console.print(rec_table)
    
    def _choose_skill_to_learn(self, player: Player) -> SkillType:
        """Let player choose which skill to focus on"""
        console.print("\n[bold yellow]Choose a skill to learn:[/bold yellow]\n")
        
        skill_table = Table(show_header=True, box=box.ROUNDED)
        skill_table.add_column("Option", style="bold yellow")
        skill_table.add_column("Skill", style="cyan")
        skill_table.add_column("Current Level", style="white")
        skill_table.add_column("Description", style="dim")
        
        skills = [
            (SkillType.COMPOSITION, player.skills.composition),
            (SkillType.MIXING, player.skills.mixing),
            (SkillType.MASTERING, player.skills.mastering),
            (SkillType.SOUND_DESIGN, player.skills.sound_design),
            (SkillType.BUSINESS, player.skills.business),
            (SkillType.NETWORKING, player.skills.networking)
        ]
        
        for i, (skill, level) in enumerate(skills, 1):
            skill_info = self.learning_system.skill_info.get(skill, {})
            skill_name = skill_info.get("name", skill.value)
            description = skill_info.get("description", "")
            
            skill_table.add_row(
                str(i),
                skill_name,
                f"{level}/100",
                description
            )
        
        console.print(skill_table)
        
        choice = IntPrompt.ask(
            "Select skill to learn",
            choices=[str(i) for i in range(1, len(skills) + 1)],
            default=1
        )
        
        return skills[choice - 1][0]
    
    def _choose_learning_method(self, player: Player) -> LearningMethod:
        """Let player choose learning method"""
        console.print("\n[bold yellow]Choose learning method:[/bold yellow]\n")
        
        method_table = Table(show_header=True, box=box.ROUNDED)
        method_table.add_column("Option", style="bold yellow")
        method_table.add_column("Method", style="cyan")
        method_table.add_column("Cost", style="green")
        method_table.add_column("Effectiveness", style="magenta")
        method_table.add_column("Description", style="white")
        method_table.add_column("Available", style="white")
        
        for i, method in enumerate(LearningMethod, 1):
            name, description, cost, effectiveness = method.value
            can_afford = "✓" if player.money >= cost else "✗ Too expensive"
            
            # Effectiveness visualization
            stars = "⭐" * int(effectiveness) + "☆" * (3 - int(effectiveness))
            
            method_table.add_row(
                str(i),
                name,
                f"${cost}" if cost > 0 else "Free",
                stars,
                description,
                can_afford
            )
        
        console.print(method_table)
        
        # Filter available options
        available_methods = []
        for method in LearningMethod:
            if player.money >= method.value[2]:
                available_methods.append(method)
        
        if not available_methods:
            console.print("[red]You can't afford any learning methods![/red]")
            return None
        
        choice = IntPrompt.ask(
            "Select learning method",
            choices=[str(i) for i in range(1, len(list(LearningMethod)) + 1)],
            default=1
        )
        
        chosen_method = list(LearningMethod)[choice - 1]
        
        # Check affordability
        if player.money < chosen_method.value[2]:
            console.print("[red]You can't afford that learning method![/red]")
            return self._choose_learning_method(player)
        
        return chosen_method
    
    def _choose_tutorial(self, skill: SkillType, player: Player) -> str:
        """Let player choose specific tutorial for YouTube learning"""
        current_level = getattr(player.skills, skill.value)
        available_tutorials = self.learning_system.get_skill_tutorials(skill, current_level)
        
        if not available_tutorials:
            return "Basic Introduction"
        
        console.print(f"\n[bold yellow]Choose a {skill.value} tutorial:[/bold yellow]\n")
        
        tutorial_table = Table(show_header=False, box=box.SIMPLE)
        tutorial_table.add_column("Option", style="bold yellow")
        tutorial_table.add_column("Tutorial", style="cyan")
        
        for i, tutorial in enumerate(available_tutorials, 1):
            tutorial_table.add_row(str(i), tutorial)
        
        console.print(tutorial_table)
        
        choice = IntPrompt.ask(
            "Select tutorial",
            choices=[str(i) for i in range(1, len(available_tutorials) + 1)],
            default=1
        )
        
        return available_tutorials[choice - 1]
    
    def show_daw_learning_menu(self, player: Player) -> Optional[DAWChoice]:
        """Show DAW learning menu"""
        console.clear()
        console.print(Panel.fit(
            "[bold cyan]🖥️ DAW Training 🖥️[/bold cyan]\n\n"
            "Learn specific Digital Audio Workstations to boost your skills",
            border_style="cyan"
        ))
        
        console.print("\n[bold yellow]Available DAWs to learn:[/bold yellow]\n")
        
        daw_table = Table(show_header=True, box=box.ROUNDED)
        daw_table.add_column("Option", style="bold yellow")
        daw_table.add_column("DAW", style="cyan")
        daw_table.add_column("Description", style="white")
        daw_table.add_column("Skill Bonuses", style="green")
        
        for i, daw in enumerate(DAWChoice, 1):
            name, description = daw.value
            bonuses = self.learning_system.daw_skill_bonus.get(daw, {})
            bonus_text = ", ".join([f"{skill.value.title()}: +{bonus}" for skill, bonus in bonuses.items()])
            
            daw_table.add_row(str(i), name, description, bonus_text)
        
        daw_table.add_row(str(len(DAWChoice) + 1), "Cancel", "Go back to main menu", "")
        
        console.print(daw_table)
        
        choice = IntPrompt.ask(
            "Select DAW to learn",
            choices=[str(i) for i in range(1, len(DAWChoice) + 2)],
            default=len(DAWChoice) + 1
        )
        
        if choice == len(DAWChoice) + 1:
            return None
        
        return list(DAWChoice)[choice - 1]
    
    def show_learning_result(self, session):
        """Display learning session results"""
        console.print(f"\n[bold cyan]Learning Session Complete![/bold cyan]\n")
        
        result_table = Table(show_header=False, box=box.ROUNDED)
        result_table.add_column("Aspect", style="bold cyan")
        result_table.add_column("Result", style="white")
        
        skill_name = self.learning_system.skill_info.get(session.skill, {}).get("name", session.skill.value)
        
        result_table.add_row("📚 Session", session.description)
        result_table.add_row("🎯 Skill", skill_name)
        result_table.add_row("📈 Skill Gain", f"+{session.skill_gain}")
        result_table.add_row("💰 Cost", f"${session.cost}")
        result_table.add_row("⚡ Energy Used", f"{session.energy_cost}")
        
        console.print(result_table)
        
        if session.additional_effects:
            console.print("\n[bold green]Bonus Effects:[/bold green]")
            for effect in session.additional_effects:
                console.print(f"  • {effect}")
        
        console.print("\n[dim]Press Enter to continue...[/dim]")
        input()