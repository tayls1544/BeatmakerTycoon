"""
Enhanced UI system with ASCII art and visual polish for BeatMaker Tycoon
"""
import time
import os
import sys
from typing import List, Dict, Any, Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.columns import Columns
from rich.layout import Layout
from rich.progress import Progress, BarColumn, TextColumn
from rich import box
from rich.align import Align

from .ascii_art import (
    GAME_LOGO, TITLE_SMALL, GENRE_ART, STUDIO_ART, ACTION_ICONS,
    STATUS_BARS, BORDERS, MONTHLY_THEMES, RESULT_INDICATORS,
    LABEL_TIERS, MENU_DECORATIONS, LOADING_FRAMES, NPC_MOODS,
    EVENT_INDICATORS, get_track_quality_bar, get_energy_bar,
    format_money, format_reputation, center_text, create_box,
    get_progress_bar, get_waveform
)
from ..models import Player, Track, Genre, LabelSubmission
from ..game.game_state import GameState

console = Console()

class EnhancedUI:
    """Enhanced UI system with ASCII art and visual polish"""
    
    def __init__(self):
        self.console = Console()
        self.current_theme = "default"
        self.animations_enabled = True
        self.sound_enabled = False  # For future sound integration
        
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_loading(self, text: str = "Loading", duration: float = 2.0):
        """Show animated loading spinner"""
        if not self.animations_enabled:
            return
            
        frame_count = int(duration * 10)  # 10 FPS
        for i in range(frame_count):
            frame = LOADING_FRAMES[i % len(LOADING_FRAMES)]
            self.console.print(f"\r{frame} {text}...", end="")
            time.sleep(0.1)
        self.console.print("\r" + " " * 50 + "\r", end="")
    
    def show_splash_screen(self):
        """Display the game splash screen"""
        self.clear_screen()
        
        # Main logo
        logo_panel = Panel(
            Align.center(GAME_LOGO),
            style="bold magenta",
            border_style="bright_magenta"
        )
        
        # Subtitle
        subtitle = Text("From Bedroom to Billboard", style="italic cyan")
        subtitle_panel = Panel(
            Align.center(subtitle),
            style="cyan"
        )
        
        # Version info
        version_text = Text("v1.0.0 - The Ultimate Music Producer Simulator", style="dim")
        
        self.console.print(logo_panel)
        self.console.print(subtitle_panel)
        self.console.print(Align.center(version_text))
        
        # Animated "Press any key"
        for i in range(3):
            self.console.print(Align.center("Press any key to continue..."), style="bold yellow")
            time.sleep(0.5)
            self.console.print("\r" + " " * 80 + "\r", end="")
            time.sleep(0.5)
        
        input()
    
    def show_main_menu(self, options: List[str]) -> int:
        """Display main menu with ASCII art"""
        self.clear_screen()
        
        # Title
        title_panel = Panel(
            Align.center(TITLE_SMALL),
            style="bold blue",
            border_style="blue"
        )
        self.console.print(title_panel)
        
        # Menu options
        menu_table = Table(show_header=False, box=box.ROUNDED)
        menu_table.add_column("Option", style="bold cyan")
        menu_table.add_column("Description", style="white")
        
        for i, option in enumerate(options, 1):
            menu_table.add_row(f"{i}.", option)
        
        menu_panel = Panel(
            menu_table,
            title="🎵 Main Menu 🎵",
            style="cyan"
        )
        
        self.console.print(menu_panel)
        
        # Get user input
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if 1 <= choice <= len(options):
                    return choice - 1
                else:
                    self.console.print("Invalid choice. Please try again.", style="red")
            except ValueError:
                self.console.print("Please enter a number.", style="red")
    
    def show_character_creation(self, player_name: str, genre: Genre):
        """Display character creation with genre-specific art"""
        self.clear_screen()
        
        # Character creation header
        header = Panel(
            "🎭 Character Creation 🎭",
            style="bold green",
            border_style="green"
        )
        self.console.print(header)
        
        # Player info
        player_info = Table(show_header=False, box=None)
        player_info.add_column("Attribute", style="bold cyan")
        player_info.add_column("Value", style="white")
        
        player_info.add_row("Name:", player_name)
        player_info.add_row("Genre:", genre.value)
        player_info.add_row("Starting Money:", "$2,000")
        player_info.add_row("Starting Reputation:", "0 (Unknown)")
        
        # Genre art
        genre_key = genre.value.lower().replace(" ", "_").replace("/", "_").replace("&", "and")
        genre_art_text = GENRE_ART.get(genre_key, "♪ ♫ ♪ ♫ ♪ ♫")
        
        genre_panel = Panel(
            Align.center(genre_art_text),
            title=f"🎵 {genre.value} 🎵",
            style="magenta"
        )
        
        # Layout
        layout = Layout()
        layout.split_column(
            Layout(player_info, name="info"),
            Layout(genre_panel, name="art")
        )
        
        self.console.print(layout)
        
        # Confirmation
        confirm_panel = Panel(
            "Ready to begin your journey to electronic music stardom?",
            style="bold yellow"
        )
        self.console.print(confirm_panel)
        
        try:
            input("Press Enter to continue...")
        except EOFError:
            # Handle non-interactive environments gracefully
            pass
    
    def show_monthly_dashboard(self, game_state: GameState):
        """Display comprehensive monthly dashboard"""
        self.clear_screen()
        
        # Monthly header with theme
        month_theme = MONTHLY_THEMES.get(game_state.current_date.month, "🎵 Monthly Overview")
        header = Panel(
            f"📅 {game_state.current_date.get_display_date()} - {month_theme}",
            style="bold blue",
            border_style="blue"
        )
        self.console.print(header)
        
        # Create main layout
        layout = Layout()
        layout.split_row(
            Layout(name="left", ratio=1),
            Layout(name="right", ratio=1)
        )
        
        # Left side - Player stats
        player_stats = self._create_player_stats_panel(game_state.player)
        layout["left"].update(player_stats)
        
        # Right side - Studio and progress
        studio_panel = self._create_studio_panel(game_state)
        layout["right"].update(studio_panel)
        
        self.console.print(layout)
        
        # Bottom section - Recent activity
        recent_activity = self._create_recent_activity_panel(game_state)
        self.console.print(recent_activity)
    
    def _create_player_stats_panel(self, player: Player) -> Panel:
        """Create player statistics panel"""
        stats_table = Table(show_header=False, box=None)
        stats_table.add_column("Stat", style="bold cyan")
        stats_table.add_column("Value", style="white")
        
        # Basic info
        stats_table.add_row("Producer:", player.producer_alias or player.name)
        stats_table.add_row("Genre:", player.genre.value if player.genre else "Unknown")
        stats_table.add_row("", "")  # Spacer
        
        # Resources
        stats_table.add_row("💰 Money:", format_money(player.money))
        stats_table.add_row("⭐ Reputation:", format_reputation(player.reputation))
        stats_table.add_row("⚡ Energy:", get_energy_bar(player.energy))
        stats_table.add_row("", "")  # Spacer
        
        # Party stats
        if player.sobriety_level < 100:
            stats_table.add_row("🍺 Sobriety:", f"{player.sobriety_level}% ({player.get_sobriety_description()})")
        
        if player.hangover_level > 0:
            stats_table.add_row("🤢 Hangover:", f"{player.hangover_level}% ({player.get_hangover_description()})")
        
        if player.neighbor_complaints > 0:
            stats_table.add_row("🏠 Complaints:", f"{player.neighbor_complaints} from neighbors")
        
        return Panel(
            stats_table,
            title="👤 Player Stats",
            style="green"
        )
    
    def _create_studio_panel(self, game_state: GameState) -> Panel:
        """Create studio overview panel"""
        studio_content = ""
        
        # Studio type art
        if game_state.equipment.daw and game_state.equipment.monitors:
            studio_content += STUDIO_ART["professional"]
        elif game_state.equipment.daw:
            studio_content += STUDIO_ART["home_studio"]
        else:
            studio_content += STUDIO_ART["bedroom"]
        
        # Equipment summary
        equipment_count = 0
        if game_state.equipment.daw:
            equipment_count += 1
        if game_state.equipment.monitors:
            equipment_count += 1
        if game_state.equipment.interface:
            equipment_count += 1
        equipment_count += len(game_state.equipment.synthesizers)
        equipment_count += len(game_state.equipment.controllers)
        equipment_count += len(game_state.equipment.plugins)
        
        studio_content += f"\n📊 Equipment: {equipment_count} items"
        studio_content += f"\n🎛️ Quality Bonus: +{game_state.equipment.get_total_quality_bonus()}"
        
        return Panel(
            studio_content,
            title="🎛️ Studio Overview",
            style="cyan"
        )
    
    def _create_recent_activity_panel(self, game_state: GameState) -> Panel:
        """Create recent activity panel"""
        activity_table = Table(show_header=True, box=box.ROUNDED)
        activity_table.add_column("Recent Activity", style="bold yellow")
        
        # Add recent tracks
        recent_tracks = game_state.portfolio.tracks[-3:] if game_state.portfolio.tracks else []
        for track in recent_tracks:
            quality_bar = get_track_quality_bar(track.quality)
            activity_table.add_row(f"🎵 Created '{track.title}' - {quality_bar}")
        
        # Add recent submissions
        recent_submissions = game_state.active_submissions[-2:] if game_state.active_submissions else []
        for submission in recent_submissions:
            status_icon = "⏳" if submission.status == "pending" else "✅"
            activity_table.add_row(f"📧 {status_icon} Submitted to {submission.label_name}")
        
        if not recent_tracks and not recent_submissions:
            activity_table.add_row("No recent activity")
        
        return Panel(
            activity_table,
            title="📋 Recent Activity",
            style="yellow"
        )
    
    def show_action_menu(self, available_actions: List[tuple], game_state: GameState) -> int:
        """Display action menu with icons and status"""
        self.clear_screen()
        
        # Action menu header
        header = Panel(
            "🎯 Choose Your Action",
            style="bold magenta",
            border_style="magenta"
        )
        self.console.print(header)
        
        # Action table
        action_table = Table(show_header=True, box=box.ROUNDED)
        action_table.add_column("Option", style="bold cyan", width=8)
        action_table.add_column("Action", style="white", width=25)
        action_table.add_column("Status", style="white", width=40)
        
        for i, (action_type, action, can_perform, reason) in enumerate(available_actions, 1):
            # Get icon for action
            icon = ACTION_ICONS.get(action_type.value, "⚙️")
            
            # Status indicator
            if can_perform:
                status = f"✅ Ready (Energy: {action.energy_cost}, Cost: ${action.money_cost})"
            else:
                status = f"❌ {reason}"
            
            action_table.add_row(
                f"{i}.",
                f"{icon} {action.name}",
                status
            )
        
        action_panel = Panel(
            action_table,
            title="🎮 Available Actions",
            style="cyan"
        )
        
        self.console.print(action_panel)
        
        # Energy and money warning
        if game_state.player.energy < 50:
            self.console.print("⚠️ Low energy! Consider resting.", style="yellow")
        
        if game_state.player.money < 100:
            self.console.print("⚠️ Low funds! Consider networking or submitting demos.", style="yellow")
        
        # Get user input
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if 1 <= choice <= len(available_actions):
                    return choice - 1
                else:
                    self.console.print("Invalid choice. Please try again.", style="red")
            except ValueError:
                self.console.print("Please enter a number.", style="red")
    
    def show_action_result(self, action_name: str, result, game_state: GameState):
        """Display action result with visual feedback"""
        self.clear_screen()
        
        # Result header
        result_icon = RESULT_INDICATORS["success"] if result.success else RESULT_INDICATORS["failure"]
        header = Panel(
            f"{result_icon} {action_name} Result",
            style="bold green" if result.success else "bold red"
        )
        self.console.print(header)
        
        # Result message
        message_panel = Panel(
            result.message,
            style="white"
        )
        self.console.print(message_panel)
        
        # Changes summary
        changes_table = Table(show_header=False, box=None)
        changes_table.add_column("Change", style="bold cyan")
        changes_table.add_column("Value", style="white")
        
        if result.money_change != 0:
            money_icon = RESULT_INDICATORS["money_up"] if result.money_change > 0 else RESULT_INDICATORS["money_down"]
            changes_table.add_row(f"{money_icon} Money:", f"{result.money_change:+}")
        
        if result.reputation_change != 0:
            rep_icon = RESULT_INDICATORS["reputation_up"] if result.reputation_change > 0 else RESULT_INDICATORS["reputation_down"]
            changes_table.add_row(f"{rep_icon} Reputation:", f"{result.reputation_change:+}")
        
        if result.energy_cost != 0:
            energy_icon = RESULT_INDICATORS["energy_down"]
            changes_table.add_row(f"{energy_icon} Energy:", f"-{result.energy_cost}")
        
        if result.skill_gains:
            for skill, gain in result.skill_gains.items():
                changes_table.add_row(f"📈 {skill.value}:", f"+{gain}")
        
        if changes_table.rows:
            changes_panel = Panel(
                changes_table,
                title="📊 Changes",
                style="blue"
            )
            self.console.print(changes_panel)
        
        # Special events
        if result.special_events:
            events_table = Table(show_header=False, box=None)
            events_table.add_column("Event", style="yellow")
            
            for event in result.special_events:
                events_table.add_row(event)
            
            events_panel = Panel(
                events_table,
                title="🎲 Special Events",
                style="yellow"
            )
            self.console.print(events_panel)
        
        # Waveform for music production
        if "Produced" in result.message:
            waveform = get_waveform(60)
            waveform_panel = Panel(
                f"🎵 {waveform} 🎵",
                title="Audio Waveform",
                style="magenta"
            )
            self.console.print(waveform_panel)
        
        input("\nPress Enter to continue...")
    
    def show_portfolio(self, game_state: GameState):
        """Display portfolio with visual track quality"""
        self.clear_screen()
        
        # Portfolio header
        header = Panel(
            "🎵 Your Track Portfolio 🎵",
            style="bold purple",
            border_style="purple"
        )
        self.console.print(header)
        
        if not game_state.portfolio.tracks:
            no_tracks_panel = Panel(
                "No tracks yet. Start producing to build your portfolio!",
                style="yellow"
            )
            self.console.print(no_tracks_panel)
            try:
                input("Press Enter to continue...")
            except EOFError:
                # Handle non-interactive environments gracefully
                pass
            return
        
        # Track table
        track_table = Table(show_header=True, box=box.ROUNDED)
        track_table.add_column("Track", style="bold cyan", width=30)
        track_table.add_column("Quality", style="white", width=40)
        track_table.add_column("Status", style="white", width=20)
        
        for track in game_state.portfolio.tracks:
            quality_bar = get_track_quality_bar(track.quality)
            
            # Status
            if track.is_released:
                status = "🎉 Released"
            elif track.made_while_drunk:
                status = "🍺 Drunk Track"
            else:
                status = "📝 Unreleased"
            
            track_table.add_row(
                f"🎵 {track.title}",
                quality_bar,
                status
            )
        
        tracks_panel = Panel(
            track_table,
            title=f"📊 Portfolio ({len(game_state.portfolio.tracks)} tracks)",
            style="purple"
        )
        self.console.print(tracks_panel)
        
        # Portfolio stats
        if game_state.portfolio.tracks:
            best_track = max(game_state.portfolio.tracks, key=lambda t: t.quality)
            avg_quality = sum(t.quality for t in game_state.portfolio.tracks) / len(game_state.portfolio.tracks)
            
            stats_table = Table(show_header=False, box=None)
            stats_table.add_column("Stat", style="bold cyan")
            stats_table.add_column("Value", style="white")
            
            stats_table.add_row("Best Track:", f"'{best_track.title}' ({best_track.quality}/100)")
            stats_table.add_row("Average Quality:", f"{avg_quality:.1f}/100")
            stats_table.add_row("Released Tracks:", str(len([t for t in game_state.portfolio.tracks if t.is_released])))
            stats_table.add_row("Drunk Tracks:", str(len([t for t in game_state.portfolio.tracks if t.made_while_drunk])))
            
            stats_panel = Panel(
                stats_table,
                title="📈 Portfolio Statistics",
                style="blue"
            )
            self.console.print(stats_panel)
        
        input("\nPress Enter to continue...")
    
    def show_label_submissions(self, game_state: GameState):
        """Display label submissions with visual feedback"""
        self.clear_screen()
        
        # Submissions header
        header = Panel(
            "📧 Label Submissions 📧",
            style="bold orange",
            border_style="orange"
        )
        self.console.print(header)
        
        if not game_state.active_submissions:
            no_submissions_panel = Panel(
                "No active submissions. Create tracks and submit to labels!",
                style="yellow"
            )
            self.console.print(no_submissions_panel)
            try:
                input("Press Enter to continue...")
            except EOFError:
                # Handle non-interactive environments gracefully
                pass
            return
        
        # Submissions table
        submissions_table = Table(show_header=True, box=box.ROUNDED)
        submissions_table.add_column("Label", style="bold cyan", width=25)
        submissions_table.add_column("Track", style="white", width=25)
        submissions_table.add_column("Status", style="white", width=20)
        submissions_table.add_column("Response", style="white", width=30)
        
        for submission in game_state.active_submissions:
            # Status icon
            if submission.status == "pending":
                status_icon = "⏳ Pending"
            elif submission.status == "responded":
                status_icon = "✅ Responded"
            else:
                status_icon = "❓ Unknown"
            
            # Response
            if submission.response:
                response_text = submission.response.value
                if submission.advance_offered:
                    response_text += f" (${submission.advance_offered})"
            else:
                response_text = "Waiting..."
            
            submissions_table.add_row(
                f"🏢 {submission.label_name}",
                f"🎵 {submission.track_title}",
                status_icon,
                response_text
            )
        
        submissions_panel = Panel(
            submissions_table,
            title=f"📊 Active Submissions ({len(game_state.active_submissions)})",
            style="orange"
        )
        self.console.print(submissions_panel)
        
        # Submission stats
        pending_count = len([s for s in game_state.active_submissions if s.status == "pending"])
        accepted_count = len([s for s in game_state.active_submissions if s.response and "Accept" in s.response.value])
        
        stats_table = Table(show_header=False, box=None)
        stats_table.add_column("Stat", style="bold cyan")
        stats_table.add_column("Value", style="white")
        
        stats_table.add_row("Pending:", str(pending_count))
        stats_table.add_row("Accepted:", str(accepted_count))
        stats_table.add_row("Success Rate:", f"{(accepted_count/max(1,len(game_state.active_submissions))*100):.1f}%")
        
        stats_panel = Panel(
            stats_table,
            title="📈 Submission Statistics",
            style="blue"
        )
        self.console.print(stats_panel)
        
        input("\nPress Enter to continue...")
    
    def show_game_over(self, success: bool, final_stats: Dict[str, Any]):
        """Display game over screen"""
        self.clear_screen()
        
        if success:
            # Success screen
            self.console.print(Panel(
                "🎊 CONGRATULATIONS! 🎊\n\n"
                "You've made it to the top of the electronic music world!\n"
                "From bedroom producer to international superstar,\n"
                "you've conquered every challenge and achieved legendary status.\n\n"
                "🏆 ACHIEVEMENT UNLOCKED: ELECTRONIC MUSIC LEGEND 🏆",
                style="bold green",
                border_style="green"
            ))
        else:
            # Failure screen
            self.console.print(Panel(
                "😞 GAME OVER 😞\n\n"
                "The music industry proved too tough this time...\n"
                "But every great producer learns from failure!\n"
                "The beats must go on!\n\n"
                "💪 Ready to try again? 💪",
                style="bold red",
                border_style="red"
            ))
        
        # Final stats
        stats_table = Table(show_header=False, box=box.ROUNDED)
        stats_table.add_column("Achievement", style="bold cyan")
        stats_table.add_column("Value", style="white")
        
        for stat, value in final_stats.items():
            stats_table.add_row(stat, str(value))
        
        stats_panel = Panel(
            stats_table,
            title="📊 Final Statistics",
            style="blue"
        )
        self.console.print(stats_panel)
        
        input("\nPress Enter to continue...")
    
    def show_credits(self):
        """Display game credits"""
        self.clear_screen()
        
        credits_text = """
        🎵 BEATMAKER TYCOON 🎵
        
        A text-based music producer simulation game
        
        Created with Claude Code
        
        Special thanks to:
        • The electronic music community
        • Bedroom producers worldwide
        • Everyone chasing their musical dreams
        
        Remember: Every legend started in a bedroom
        
        Keep making beats! 🎧
        """
        
        credits_panel = Panel(
            Align.center(credits_text),
            style="bold blue",
            border_style="blue"
        )
        
        self.console.print(credits_panel)
        input("\nPress Enter to continue...")
    
    def animate_text(self, text: str, delay: float = 0.05):
        """Animate text typing effect"""
        if not self.animations_enabled:
            self.console.print(text)
            return
        
        for char in text:
            self.console.print(char, end="")
            time.sleep(delay)
        self.console.print()
    
    def show_notification(self, message: str, style: str = "info"):
        """Show a notification banner"""
        style_map = {
            "info": "blue",
            "success": "green",
            "warning": "yellow",
            "error": "red"
        }
        
        icon_map = {
            "info": "ℹ️",
            "success": "✅",
            "warning": "⚠️",
            "error": "❌"
        }
        
        notification = Panel(
            f"{icon_map.get(style, 'ℹ️')} {message}",
            style=style_map.get(style, "blue")
        )
        
        self.console.print(notification)
        time.sleep(1.5)