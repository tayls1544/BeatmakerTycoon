"""
Label submission and response system for BeatMaker Tycoon
"""
import random
from typing import List, Tuple, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass

from ..models import Label, LabelSubmission, Track, Player, DemoResponse, ContractTerms

@dataclass
class SubmissionResult:
    """Result of a label submission"""
    success: bool
    message: str
    cost: int
    submission: Optional[LabelSubmission] = None

class LabelSubmissionSystem:
    """System for handling demo submissions to record labels"""
    
    def __init__(self):
        self.brutal_rejection_messages = {
            "Defected Records": [
                "Your track made our A&R team physically ill, though not in the way you intended.",
                "We thought this was a practical joke. It wasn't funny.",
                "Please consider a career in accounting instead.",
                "This track lacks the soulful energy we're looking for... and basic musicality.",
                "We've heard better house music from a broken washing machine."
            ],
            "Drumcode": [
                "Adam Beyer listened to your track and asked if we were being pranked.",
                "This isn't techno. We're not sure what it is, but it's not techno.",
                "Your track made our mastering engineer cry. Not in a good way.",
                "We don't sign tracks that sound like construction equipment malfunctioning.",
                "Please learn what a kick drum is before contacting us again."
            ],
            "Spinnin' Records": [
                "Your track made it exactly 23 seconds into our review process.",
                "We've forwarded this to our comedy department. They weren't amused.",
                "This caused our intern to quit and pursue mime artistry.",
                "We consider this a new record for disappointing submissions.",
                "Your track has been used as an example of what NOT to do."
            ],
            "Anjunabeats": [
                "This lacks the Anjuna magic... and basic musical structure.",
                "We're looking for emotional journeys, not emotional damage.",
                "Your track made Above & Beyond consider retiring.",
                "This doesn't fit the Anjuna sound or any known sound.",
                "We're sending this to our therapy fund for traumatized A&Rs."
            ],
            "Monstercat": [
                "We embrace innovation, but this is just confusing.",
                "Your track broke our gaming playlist algorithm.",
                "This made our cat mascot hide under the desk.",
                "We're not sure what genre this is supposed to be.",
                "Our community reported this as a virus."
            ]
        }
        
        self.polite_rejection_messages = [
            "Thank you for your submission. While your track shows promise, it's not quite the right fit for our current roster.",
            "We appreciate you thinking of us, but this doesn't align with our current A&R direction.",
            "Your production skills are developing, but we're looking for something more polished.",
            "Not bad, but we're looking for tracks that stand out more in the current market.",
            "This is a decent effort, but we need something that fits our label aesthetic better."
        ]
        
        self.feedback_messages = [
            "Your mixdown needs work - the low end is muddy and the highs are harsh.",
            "The arrangement is repetitive - try adding more variation in the breakdown.",
            "Your track has potential but needs better sound design and more original elements.",
            "The energy doesn't build properly - work on your tension and release.",
            "Good ideas but the execution needs refinement. Keep working on your craft."
        ]
        
        self.conditional_accept_messages = [
            "We love the concept but need you to rework the drop section.",
            "Great track! Can you make it 30 seconds shorter and boost the energy?",
            "This has potential - can you get it professionally mastered?",
            "We're interested but need you to clear that vocal sample first.",
            "Love it! Can you create a radio edit and an extended mix?"
        ]
        
        self.acceptance_messages = [
            "Congratulations! We'd love to sign this track. Contract details to follow.",
            "This is exactly what we've been looking for. Welcome to the family!",
            "Your track fits perfectly with our upcoming compilation. Let's make a deal!",
            "We're impressed with your production quality. This is going straight to our priority list.",
            "This track has hit potential. We want to fast-track this release."
        ]
    
    def submit_demo(self, track: Track, label: Label, player: Player) -> SubmissionResult:
        """Submit a demo to a label"""
        submission_cost = random.randint(5, 25)  # Demo submission fees
        
        # Check if player can afford submission
        if player.money < submission_cost:
            return SubmissionResult(
                success=False,
                message=f"Cannot afford ${submission_cost} submission fee",
                cost=0
            )
        
        # Check if player meets minimum requirements
        if player.reputation < label.min_reputation:
            return SubmissionResult(
                success=False,
                message=f"Need {label.min_reputation} reputation to submit to {label.name}",
                cost=0
            )
        
        # Check if track meets genre requirements
        if track.genre not in label.genres:
            return SubmissionResult(
                success=False,
                message=f"{label.name} doesn't accept {track.genre.value}",
                cost=0
            )
        
        # Create submission
        submission_date = datetime.now()
        response_date = submission_date + timedelta(weeks=label.response_time_weeks)
        
        submission = LabelSubmission(
            label_name=label.name,
            track_title=track.title,
            submission_date=submission_date.strftime("%Y-%m-%d"),
            response_due_date=response_date.strftime("%Y-%m-%d"),
            status="pending"
        )
        
        return SubmissionResult(
            success=True,
            message=f"Submitted '{track.title}' to {label.name} (${submission_cost})",
            cost=submission_cost,
            submission=submission
        )
    
    def process_submission_response(self, submission: LabelSubmission, label: Label, track: Track, player: Player) -> LabelSubmission:
        """Process a label's response to a submission"""
        # Calculate response based on track quality, player reputation, and label requirements
        response_chance = self._calculate_response_chance(track, label, player)
        
        # Determine response type
        response_type = self._determine_response_type(response_chance, label)
        
        submission.response = response_type
        submission.status = "responded"
        
        # Generate response message and details
        if response_type == DemoResponse.IMMEDIATE_REJECT:
            submission.feedback = self._get_brutal_rejection_message(label.name)
        elif response_type == DemoResponse.STANDARD_REJECT:
            submission.feedback = random.choice(self.polite_rejection_messages)
        elif response_type == DemoResponse.FEEDBACK_REJECT:
            submission.feedback = random.choice(self.feedback_messages)
        elif response_type == DemoResponse.MAYBE_HOLD:
            submission.feedback = f"We're considering your track for our {random.choice(['summer', 'winter', 'spring', 'autumn'])} compilation. Keep in touch!"
        elif response_type == DemoResponse.CONDITIONAL_ACCEPT:
            submission.feedback = random.choice(self.conditional_accept_messages)
        elif response_type == DemoResponse.IMMEDIATE_ACCEPT:
            submission.feedback = random.choice(self.acceptance_messages)
            submission.advance_offered = label.calculate_advance(track.quality, player.reputation)
            submission.contract_terms = self._generate_contract_terms(label, track, player)
        
        return submission
    
    def _calculate_response_chance(self, track: Track, label: Label, player: Player) -> float:
        """Calculate the chance of a positive response"""
        base_chance = 0.1  # 10% base chance
        
        # Track quality factor (most important)
        if track.quality >= label.min_track_quality:
            quality_bonus = (track.quality - label.min_track_quality) / 100 * 0.4
            base_chance += quality_bonus
        else:
            base_chance -= 0.3  # Penalty for low quality
        
        # Player reputation factor
        if player.reputation >= label.min_reputation:
            rep_bonus = min(0.2, (player.reputation - label.min_reputation) / 5000 * 0.2)
            base_chance += rep_bonus
        
        # Label preferences
        if label.prefers_vocals and "vocal" in track.title.lower():
            base_chance += 0.1
        
        if label.prefers_originality and track.originality > 70:
            base_chance += 0.15
        
        # Drunk track penalty
        if track.made_while_drunk:
            drunk_penalty = (100 - track.drunk_level_when_made) / 100 * 0.4
            base_chance -= drunk_penalty
        
        # Genre fit bonus
        if track.genre in label.genres:
            base_chance += 0.1
        
        return max(0.01, min(0.95, base_chance))
    
    def _determine_response_type(self, response_chance: float, label: Label) -> DemoResponse:
        """Determine the type of response based on chance"""
        roll = random.random()
        
        # Adjust chances based on label's rejection rate
        rejection_factor = label.rejection_rate / 100
        
        if roll < rejection_factor * 0.3:
            return DemoResponse.IMMEDIATE_REJECT
        elif roll < rejection_factor * 0.7:
            return DemoResponse.STANDARD_REJECT
        elif roll < rejection_factor * 0.9:
            return DemoResponse.FEEDBACK_REJECT
        elif roll < rejection_factor * 0.95:
            return DemoResponse.MAYBE_HOLD
        elif roll < rejection_factor * 0.99:
            return DemoResponse.CONDITIONAL_ACCEPT
        else:
            return DemoResponse.IMMEDIATE_ACCEPT
    
    def _get_brutal_rejection_message(self, label_name: str) -> str:
        """Get a brutal rejection message for a specific label"""
        if label_name in self.brutal_rejection_messages:
            return random.choice(self.brutal_rejection_messages[label_name])
        else:
            return "We're not interested in your submission at this time."
    
    def _generate_contract_terms(self, label: Label, track: Track, player: Player) -> dict:
        """Generate contract terms for an accepted track"""
        advance = label.calculate_advance(track.quality, player.reputation)
        
        return {
            "advance": advance,
            "royalty_split": label.royalty_split,
            "label_tier": label.tier.value,
            "exclusivity_months": random.randint(6, 24),
            "tracks_required": random.randint(1, 3),
            "marketing_budget": advance * random.randint(1, 3)
        }
    
    def get_submission_statistics(self, submissions: List[LabelSubmission]) -> dict:
        """Get statistics about submissions"""
        total = len(submissions)
        if total == 0:
            return {"total": 0, "pending": 0, "accepted": 0, "rejected": 0, "success_rate": 0}
        
        pending = len([s for s in submissions if s.status == "pending"])
        accepted = len([s for s in submissions if s.response in [DemoResponse.IMMEDIATE_ACCEPT, DemoResponse.CONDITIONAL_ACCEPT]])
        rejected = len([s for s in submissions if s.response in [DemoResponse.IMMEDIATE_REJECT, DemoResponse.STANDARD_REJECT, DemoResponse.FEEDBACK_REJECT]])
        
        success_rate = (accepted / total) * 100 if total > 0 else 0
        
        return {
            "total": total,
            "pending": pending,
            "accepted": accepted,
            "rejected": rejected,
            "success_rate": success_rate
        }
    
    def get_label_recommendations(self, player: Player, available_labels: List[Label]) -> List[Label]:
        """Get labels that player can realistically submit to"""
        suitable_labels = []
        
        for label in available_labels:
            # Check basic requirements
            if player.reputation >= label.min_reputation:
                # Check if player's genre matches
                if player.genre in label.genres:
                    suitable_labels.append(label)
        
        # Sort by tier (easier labels first)
        suitable_labels.sort(key=lambda l: l.tier.value)
        
        return suitable_labels
    
    def simulate_industry_buzz(self, track: Track, player: Player) -> List[str]:
        """Simulate industry buzz around a track"""
        buzz_events = []
        
        if track.quality > 80:
            buzz_events.extend([
                f"🎵 '{track.title}' is getting radio play on underground stations",
                f"🎧 Several DJs are asking for the track ID",
                f"📱 Track is being shared in producer WhatsApp groups",
                f"🏠 Getting plays at local venues"
            ])
        
        if track.quality > 90:
            buzz_events.extend([
                f"🔥 '{track.title}' is causing a stir in the {track.genre.value} scene",
                f"🎤 Industry blogs are mentioning your track",
                f"📊 Track is climbing the Beatport charts",
                f"👥 Other producers are trying to copy your sound"
            ])
        
        # Drunk track buzz (usually negative)
        if track.made_while_drunk and track.quality < 30:
            buzz_events.extend([
                f"😬 '{track.title}' is being shared as a 'what not to do' example",
                f"🤣 Track has gone viral on producer meme accounts",
                f"💬 People are debating if it's art or accident",
                f"🎭 Track is being used in 'worst submissions' compilations"
            ])
        
        return random.sample(buzz_events, min(2, len(buzz_events)))
    
    def check_label_blacklist(self, player: Player, label: Label) -> bool:
        """Check if player is blacklisted from a label"""
        # Simple blacklist logic - could be expanded
        if player.drunk_tracks_made > 5 and label.tier.value >= 4:
            return True
        
        if player.reputation < 0:
            return True
        
        return False