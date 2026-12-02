"""
Label submission UI for BeatMaker Tycoon
"""
from typing import List
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from ..models import Label, LabelSubmission, Player, DemoResponse
from ..game.game_state import GameState
from ..systems.label_submission import LabelSubmissionSystem

console = Console()

class LabelUI:
    """UI for label submission system"""
    
    def __init__(self):
        self.submission_system = LabelSubmissionSystem()
    
    def show_available_labels(self, game_state: GameState):
        """Display available labels for submission"""
        suitable_labels = self.submission_system.get_label_recommendations(
            game_state.player, game_state.available_labels
        )
        
        if not suitable_labels:
            console.print("[red]No suitable labels available for your current level[/red]")
            return
        
        console.print("[bold cyan]Available Labels for Your Genre:[/bold cyan]")
        console.print()
        
        for label in suitable_labels[:5]:  # Show top 5 suitable labels
            self._display_label_info(label, game_state.player)
            console.print()
    
    def _display_label_info(self, label: Label, player: Player):
        """Display detailed label information"""
        # Label header
        tier_colors = {
            1: "green",
            2: "yellow", 
            3: "orange",
            4: "red",
            5: "magenta"
        }
        tier_color = tier_colors.get(label.tier.value, "white")
        
        console.print(f"[bold {tier_color}]{label.name}[/bold {tier_color}] ({label.tier.name})")
        
        # Requirements table
        req_table = Table(show_header=False, box=None, padding=0)
        req_table.add_column("", style="dim")
        req_table.add_column("", style="white")
        req_table.add_column("", style="dim")
        
        # Check if player meets requirements
        rep_check = "✓" if player.reputation >= label.min_reputation else "✗"
        rep_color = "green" if player.reputation >= label.min_reputation else "red"
        
        req_table.add_row(
            "Reputation:",
            f"[{rep_color}]{label.min_reputation}+ ({rep_check})[/{rep_color}]",
            f"(You have {player.reputation})"
        )
        
        req_table.add_row(
            "Quality:",
            f"{label.min_track_quality}+ required",
            ""
        )
        
        req_table.add_row(
            "Advance:",
            f"${label.advance_range[0]:,} - ${label.advance_range[1]:,}",
            ""
        )
        
        req_table.add_row(
            "Split:",
            f"{label.royalty_split}% (your share)",
            ""
        )
        
        req_table.add_row(
            "Rejection:",
            f"{label.rejection_rate}% rejection rate",
            ""
        )
        
        console.print(req_table)
        
        # Label description
        console.print(f"[dim]{label.description}[/dim]")
    
    def show_submission_history(self, game_state: GameState):
        """Display submission history"""
        if not game_state.active_submissions:
            console.print("[yellow]No submissions yet[/yellow]")
            return
        
        console.print("[bold cyan]Demo Submission History:[/bold cyan]")
        console.print()
        
        # Create submissions table
        submissions_table = Table(show_header=True, box=box.ROUNDED)
        submissions_table.add_column("Label", style="bold")
        submissions_table.add_column("Track", style="cyan")
        submissions_table.add_column("Status", style="white")
        submissions_table.add_column("Response", style="white")
        submissions_table.add_column("Date", style="dim")
        
        for submission in game_state.active_submissions[-10:]:  # Show last 10
            status_color = "yellow" if submission.status == "pending" else "white"
            response_text = "Pending..." if submission.status == "pending" else self._get_response_display(submission.response)
            
            submissions_table.add_row(
                submission.label_name,
                submission.track_title,
                f"[{status_color}]{submission.status}[/{status_color}]",
                response_text,
                submission.submission_date
            )
        
        console.print(submissions_table)
        
        # Show statistics
        stats = self.submission_system.get_submission_statistics(game_state.active_submissions)
        console.print(f"\n[bold]Statistics:[/bold]")
        console.print(f"Total: {stats['total']} | Pending: {stats['pending']} | Accepted: {stats['accepted']} | Rejected: {stats['rejected']}")
        console.print(f"Success Rate: {stats['success_rate']:.1f}%")
    
    def _get_response_display(self, response: DemoResponse) -> str:
        """Get colored response display"""
        if response == DemoResponse.IMMEDIATE_ACCEPT:
            return "[green]Accepted![/green]"
        elif response == DemoResponse.CONDITIONAL_ACCEPT:
            return "[green]Conditional Accept[/green]"
        elif response == DemoResponse.MAYBE_HOLD:
            return "[yellow]Maybe/Hold[/yellow]"
        elif response == DemoResponse.FEEDBACK_REJECT:
            return "[orange]Feedback Rejection[/orange]"
        elif response == DemoResponse.STANDARD_REJECT:
            return "[red]Standard Rejection[/red]"
        elif response == DemoResponse.IMMEDIATE_REJECT:
            return "[red]Brutal Rejection[/red]"
        else:
            return "[dim]Unknown[/dim]"
    
    def show_detailed_response(self, submission: LabelSubmission):
        """Show detailed response from a label"""
        console.clear()
        
        # Header
        response_color = "green" if "Accept" in submission.response.value else "red"
        console.print(Panel(
            f"[bold {response_color}]{submission.label_name} Response[/bold {response_color}]",
            subtitle=f"Track: {submission.track_title}",
            border_style=response_color
        ))
        
        # Response details
        console.print(f"[bold]Response Type:[/bold] {self._get_response_display(submission.response)}")
        console.print(f"[bold]Feedback:[/bold]")
        console.print(f"[italic]{submission.feedback}[/italic]")
        
        # Additional details for acceptances
        if submission.advance_offered:
            console.print(f"\n[bold green]💰 Advance Offered: ${submission.advance_offered:,}[/bold green]")
        
        if submission.contract_terms:
            console.print(f"\n[bold]Contract Terms:[/bold]")
            terms = submission.contract_terms
            console.print(f"  • Royalty Split: {terms.get('royalty_split', 'N/A')}%")
            console.print(f"  • Exclusivity: {terms.get('exclusivity_months', 'N/A')} months")
            console.print(f"  • Tracks Required: {terms.get('tracks_required', 'N/A')}")
            console.print(f"  • Marketing Budget: ${terms.get('marketing_budget', 0):,}")
        
        console.print("\n[dim]Press Enter to continue...[/dim]")
        input()
    
    def show_label_tier_progression(self, player: Player):
        """Show label tier progression system"""
        console.print("[bold cyan]Label Tier Progression:[/bold cyan]")
        console.print()
        
        tiers = [
            (1, "Independent", "0-500 reputation", "Local bedroom producer labels"),
            (2, "Emerging", "500-1500 reputation", "Small but growing labels"),
            (3, "Established", "1500-3000 reputation", "Respected underground labels"),
            (4, "Major Independent", "3000-5000 reputation", "Industry heavyweights"),
            (5, "Industry Giants", "5000+ reputation", "The absolute top tier")
        ]
        
        tier_table = Table(show_header=True, box=box.ROUNDED)
        tier_table.add_column("Tier", style="bold")
        tier_table.add_column("Level", style="cyan")
        tier_table.add_column("Requirements", style="white")
        tier_table.add_column("Description", style="dim")
        tier_table.add_column("Status", style="white")
        
        for tier, level, req, desc in tiers:
            min_rep = int(req.split('-')[0])
            status = "✓ Available" if player.reputation >= min_rep else f"Need {min_rep - player.reputation} more rep"
            status_color = "green" if player.reputation >= min_rep else "red"
            
            tier_table.add_row(
                str(tier),
                level,
                req,
                desc,
                f"[{status_color}]{status}[/{status_color}]"
            )
        
        console.print(tier_table)
        console.print(f"\n[bold]Your Current Reputation: {player.reputation}[/bold]")
    
    def show_genre_labels(self, game_state: GameState):
        """Show labels that accept player's genre"""
        console.print(f"[bold cyan]Labels accepting {game_state.player.genre.value}:[/bold cyan]")
        console.print()
        
        genre_labels = [
            label for label in game_state.available_labels
            if game_state.player.genre in label.genres
        ]
        
        if not genre_labels:
            console.print("[red]No labels found for your genre[/red]")
            return
        
        # Group by tier
        for tier in range(1, 6):
            tier_labels = [l for l in genre_labels if l.tier.value == tier]
            if tier_labels:
                console.print(f"[bold]Tier {tier}:[/bold]")
                for label in tier_labels:
                    rep_status = "✓" if game_state.player.reputation >= label.min_reputation else "✗"
                    rep_color = "green" if game_state.player.reputation >= label.min_reputation else "red"
                    console.print(f"  [{rep_color}]{rep_status}[/{rep_color}] {label.name} (need {label.min_reputation} rep)")
                console.print()
    
    def show_submission_tips(self):
        """Show tips for successful submissions"""
        console.print("[bold cyan]Demo Submission Tips:[/bold cyan]")
        console.print()
        
        tips = [
            "🎵 Quality matters most - aim for 70+ quality tracks",
            "🎯 Target labels that match your genre exactly",
            "📈 Build reputation before targeting major labels",
            "🎧 Study the label's recent releases for style guidance",
            "📝 Read submission guidelines carefully",
            "⏰ Be patient - responses can take weeks",
            "🍺 Never submit drunk tracks to major labels",
            "🤝 Network with A&Rs at industry events",
            "📊 Track your submission statistics",
            "🎬 Professional presentation matters"
        ]
        
        for tip in tips:
            console.print(f"  • {tip}")
        
        console.print("\n[dim]Press Enter to continue...[/dim]")
        input()