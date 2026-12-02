"""
Monthly action system for BeatMaker Tycoon
"""
from typing import List, Dict, Optional, Any
from enum import Enum
from dataclasses import dataclass
import random

from ..models import Player, Genre, SkillType, DEFAULT_EQUIPMENT, Track, DEFAULT_NPCS
from ..game.game_state import GameState
from ..systems.ai_dialogue import NPCConversationManager
from ..systems.drunk_producer import DrunkProductionSystem
from ..systems.label_submission import LabelSubmissionSystem
from ..systems.random_events import RandomEventSystem, EventTrigger
from ..systems.save_system import SaveSystem
from ..systems.interactive_production import InteractiveProductionSystem
from ..systems.enhanced_learning import EnhancedLearningSystem
from ..ui.conversation import ConversationUI
from ..ui.production_ui import ProductionUI
from ..ui.learning_ui import LearningUI

class ActionType(Enum):
    """Types of actions players can take"""
    PRODUCE_MUSIC = "produce_music"
    UPGRADE_EQUIPMENT = "upgrade_equipment"
    LEARN_SKILLS = "learn_skills"
    NETWORK = "network"
    SUBMIT_DEMO = "submit_demo"
    PLAY_GIG = "play_gig"
    REST = "rest"
    MANAGE_FINANCES = "manage_finances"
    GO_OUT_PARTY = "go_out_party"
    MORNING_REVIEW = "morning_review"
    CHECK_SUBMISSIONS = "check_submissions"
    CHECK_EVENTS = "check_events"
    SAVE_GAME = "save_game"
    LOAD_GAME = "load_game"

@dataclass
class ActionResult:
    """Result of performing an action"""
    success: bool
    message: str
    skill_gains: Dict[SkillType, int]
    money_change: int
    reputation_change: int
    energy_cost: int
    special_events: List[str]

class MonthlyAction:
    """Base class for monthly actions"""
    
    def __init__(self, name: str, description: str, energy_cost: int, money_cost: int = 0):
        self.name = name
        self.description = description
        self.energy_cost = energy_cost
        self.money_cost = money_cost
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        if not game_state.has_energy_for_action(self.energy_cost):
            return False, f"Not enough energy (need {self.energy_cost}, have {game_state.player.energy})"
        
        if not game_state.can_afford_action(self.money_cost):
            return False, f"Not enough money (need ${self.money_cost}, have ${game_state.player.money})"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Perform the action"""
        raise NotImplementedError("Subclasses must implement perform()")

class ProduceMusicAction(MonthlyAction):
    """Interactive action to produce a new track"""
    
    def __init__(self):
        super().__init__(
            name="Produce Music",
            description="Create a new track in your home studio",
            energy_cost=0,  # Variable based on production time
            money_cost=0
        )
        self.drunk_system = DrunkProductionSystem()
        self.event_system = RandomEventSystem()
        self.production_system = InteractiveProductionSystem()
        self.production_ui = ProductionUI()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        if not game_state.equipment.has_basic_setup():
            return False, "You need a DAW to produce music!"
        
        if game_state.player.energy < 10:
            return False, "Not enough energy to produce (need at least 10)"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Interactive track production"""
        # Start interactive production session
        choices = self.production_ui.start_production_session(game_state.player)
        
        # Check if player has enough energy for chosen production time
        energy_costs = {2: 10, 4: 15, 8: 25, 12: 35}
        actual_energy_cost = energy_costs.get(choices.production_time, 25)
        
        if game_state.player.energy < actual_energy_cost:
            return ActionResult(
                success=False,
                message="Not enough energy for that production time!",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        # Evaluate production choices
        feedback = self.production_system.evaluate_choices(choices, game_state.player)
        
        # Create track based on choices
        track = self.production_system.create_track_from_choices(choices, game_state.player, feedback)
        
        # Apply drunk effects if player is not sober
        drunk_effects = []
        if game_state.player.sobriety_level < 100:
            track, drunk_effects = self.drunk_system.apply_drunk_effects(
                track, game_state.player.sobriety_level
            )
            
            # Track drunk production stats
            if track.made_while_drunk:
                game_state.player.drunk_tracks_made += 1
        
        # Add track to portfolio
        game_state.portfolio.add_track(track)
        
        # Show detailed feedback
        self.production_ui.show_production_feedback(feedback)
        
        # Calculate skill gains based on production choices and time
        skill_gains = self._calculate_skill_gains(choices, game_state.player)
        
        # Apply skill gains
        for skill, gain in skill_gains.items():
            game_state.player.skills.improve_skill(skill, gain)
        
        # Generate neighbor reactions based on choices
        neighbor_events = self._generate_neighbor_reactions(choices, game_state)
        
        # Special events
        special_events = drunk_effects + neighbor_events
        
        # Reputation change based on quality
        reputation_change = max(1, track.quality // 20)
        if track.quality > 80:
            special_events.append("🎵 You've created something special!")
            reputation_change += 5
        
        # Trigger random events
        random_events = self.event_system.trigger_events(
            EventTrigger.TRACK_PRODUCTION, 
            game_state.player, 
            track
        )
        
        for event in random_events:
            special_events.append(f"{event.title}: {event.description}")
        
        return ActionResult(
            success=True,
            message=f"Produced '{track.title}' (Quality: {track.quality}/100)",
            skill_gains=skill_gains,
            money_change=0,
            reputation_change=reputation_change,
            energy_cost=actual_energy_cost,
            special_events=special_events
        )
    
    def _calculate_skill_gains(self, choices, player) -> Dict[SkillType, int]:
        """Calculate skill gains based on production choices"""
        from ..systems.interactive_production import TrackStyle, DrumPattern, BassType
        
        gains = {}
        
        # Base gains based on production time
        time_multiplier = {2: 0.5, 4: 1.0, 8: 1.5, 12: 2.0}
        multiplier = time_multiplier.get(choices.production_time, 1.0)
        
        # Composition gains
        base_composition = random.randint(2, 5)
        if choices.style in [TrackStyle.EMOTIONAL, TrackStyle.EXPERIMENTAL]:
            base_composition += 1
        gains[SkillType.COMPOSITION] = int(base_composition * multiplier)
        
        # Mixing gains
        base_mixing = random.randint(1, 3)
        if choices.production_time >= 8:  # Longer sessions = more mixing focus
            base_mixing += 1
        gains[SkillType.MIXING] = int(base_mixing * multiplier)
        
        # Sound design gains
        base_sound_design = random.randint(1, 4)
        if choices.bass_type in [BassType.WOBBLE, BassType.REESE]:
            base_sound_design += 1
        if choices.style == TrackStyle.EXPERIMENTAL:
            base_sound_design += 2
        gains[SkillType.SOUND_DESIGN] = int(base_sound_design * multiplier)
        
        # Mastering gains (only for longer sessions)
        if choices.production_time >= 8:
            gains[SkillType.MASTERING] = int(random.randint(1, 2) * multiplier)
        
        return gains
    
    def _generate_neighbor_reactions(self, choices, game_state) -> List[str]:
        """Generate neighbor reactions based on production choices"""
        from ..systems.interactive_production import TrackStyle, BassType
        
        reactions = []
        
        # Base neighbor system - multiple neighbors
        neighbors = [
            {
                "name": "Mrs. Henderson",
                "hates": [BassType.SUB, BassType.WOBBLE],
                "personality": "grumpy",
                "reactions": {
                    "loud": "😤 Mrs. Henderson calls the building manager about 'that awful noise'",
                    "bass": "😡 Mrs. Henderson: 'That bass is giving me a migraine!'",
                    "late": "📞 Mrs. Henderson calls the police - it's past 10pm!",
                    "good": "🤔 Mrs. Henderson grudgingly admits 'At least it has a melody'"
                }
            },
            {
                "name": "Jake the Producer",
                "likes": [TrackStyle.EXPERIMENTAL, TrackStyle.DARK],
                "personality": "supportive",
                "reactions": {
                    "good": "🎵 Jake next door shouts 'That's fire!' through the wall",
                    "experimental": "👏 Jake: 'Love the experimental vibes, bro!'",
                    "tips": "💡 Jake slides a note under your door with mixing tips",
                    "bass": "🔊 Jake cranks his monitors to match your energy"
                }
            },
            {
                "name": "Party Girl Sarah",
                "likes": [TrackStyle.UPLIFTING, TrackStyle.GROOVY],
                "personality": "party",
                "reactions": {
                    "dance": "💃 Sarah is dancing in her apartment - you can hear her through the wall",
                    "party": "🍾 Sarah texts: 'Playing this at my party tonight!'",
                    "boring": "😴 Sarah: 'Where's the energy? I need something to dance to!'",
                    "good": "📱 Sarah posts your beat on her Instagram story"
                }
            }
        ]
        
        # Track volume/intensity
        volume_level = 0
        if choices.bass_type in [BassType.SUB, BassType.WOBBLE]:
            volume_level += 2
        if choices.style in [TrackStyle.AGGRESSIVE, TrackStyle.DARK]:
            volume_level += 1
        if choices.production_time >= 8:
            volume_level += 1
        
        # Generate reactions based on neighbors and choices
        for neighbor in neighbors:
            if neighbor["name"] == "Mrs. Henderson":
                if volume_level >= 3:
                    reactions.append(neighbor["reactions"]["loud"])
                    game_state.player.neighbor_complaints += 1
                elif choices.bass_type in neighbor.get("hates", []):
                    reactions.append(neighbor["reactions"]["bass"])
                elif choices.include_vocals:
                    reactions.append(neighbor["reactions"]["good"])
            
            elif neighbor["name"] == "Jake the Producer":
                if choices.style in neighbor.get("likes", []):
                    reactions.append(neighbor["reactions"]["experimental"])
                elif volume_level >= 2:
                    reactions.append(neighbor["reactions"]["bass"])
                elif random.random() < 0.3:
                    reactions.append(neighbor["reactions"]["tips"])
            
            elif neighbor["name"] == "Party Girl Sarah":
                if choices.style in neighbor.get("likes", []):
                    reactions.append(neighbor["reactions"]["dance"])
                elif choices.tempo >= 128:
                    reactions.append(neighbor["reactions"]["party"])
                elif choices.style == TrackStyle.CHILL:
                    reactions.append(neighbor["reactions"]["boring"])
        
        # Limit to 1-2 reactions to avoid spam
        return reactions[:2]
    
    def _generate_track_title(self, genre: Genre) -> str:
        """Generate a track title based on genre"""
        genre_words = {
            Genre.HOUSE: ["Deep", "Soulful", "Funky", "Groovy", "Underground"],
            Genre.TECH_HOUSE: ["Minimal", "Driving", "Peak", "Underground", "Warehouse"],
            Genre.TECHNO: ["Dark", "Industrial", "Hypnotic", "Raw", "Berlin"],
            Genre.TRANCE: ["Uplifting", "Euphoric", "Emotional", "Progressive", "Cosmic"],
            Genre.PROGRESSIVE_HOUSE: ["Journey", "Atmospheric", "Melodic", "Cinematic", "Evolving"],
            Genre.DUBSTEP: ["Heavy", "Filthy", "Massive", "Crushing", "Brutal"],
            Genre.FUTURE_BASS: ["Melodic", "Emotional", "Dreamy", "Colorful", "Ethereal"],
            Genre.DRUM_AND_BASS: ["Liquid", "Neurofunk", "Breakbeat", "Jungle", "Rolling"]
        }
        
        suffixes = ["Nights", "Dreams", "Vibes", "Flow", "Energy", "Pressure", "Elements", "Feelings"]
        
        words = genre_words.get(genre, ["Unknown"])
        return f"{random.choice(words)} {random.choice(suffixes)}"

class UpgradeEquipmentAction(MonthlyAction):
    """Interactive action to browse and purchase equipment"""
    
    def __init__(self):
        super().__init__(
            name="Upgrade Equipment",
            description="Browse and purchase professional studio equipment",
            energy_cost=10,
            money_cost=0
        )
        # Import here to avoid circular imports
        from ..ui.equipment_ui import EquipmentUI
        self.equipment_ui = EquipmentUI()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        if game_state.player.energy < self.energy_cost:
            return False, f"Not enough energy (need {self.energy_cost})"
        
        # Check if there's any equipment available
        available_equipment = [
            item for item in game_state.equipment_catalog
            if (item.unlocked_at_reputation <= game_state.player.reputation and
                not item.owned)
        ]
        
        if not available_equipment:
            return False, "No equipment available at your reputation level"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Show interactive equipment shopping"""
        # Show equipment shop interface
        selected_item = self.equipment_ui.show_equipment_shop(game_state)
        
        if selected_item is None:
            return ActionResult(
                success=False,
                message="Equipment shopping cancelled",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,  # No energy cost if cancelled
                special_events=[]
            )
        
        # Attempt to purchase the selected equipment
        price = selected_item.get_current_price()
        
        if not game_state.player.can_afford(price):
            return ActionResult(
                success=False,
                message=f"Cannot afford {selected_item.name} (${price:,})",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=[]
            )
        
        if game_state.purchase_equipment(selected_item):
            # Create special events based on equipment type
            special_events = []
            
            if selected_item.is_iconic:
                special_events.append(f"🎉 You own a legendary piece of music history!")
            
            if selected_item.stats and selected_item.stats.professional_quality:
                special_events.append(f"🏆 Your studio now has professional-grade equipment!")
            
            # Add quality bonus message
            if selected_item.quality_bonus > 0:
                special_events.append(f"📈 Studio quality improved: +{selected_item.quality_bonus} bonus")
            
            # Add specific bonuses
            bonus_messages = []
            if selected_item.stats:
                if selected_item.stats.composition_bonus > 0:
                    bonus_messages.append(f"Composition +{selected_item.stats.composition_bonus}")
                if selected_item.stats.mixing_bonus > 0:
                    bonus_messages.append(f"Mixing +{selected_item.stats.mixing_bonus}")
                if selected_item.stats.mastering_bonus > 0:
                    bonus_messages.append(f"Mastering +{selected_item.stats.mastering_bonus}")
                if selected_item.stats.creativity_bonus > 0:
                    bonus_messages.append(f"Creativity +{selected_item.stats.creativity_bonus}")
            
            if bonus_messages:
                special_events.append(f"🎛️ Equipment bonuses: {' | '.join(bonus_messages)}")
            
            return ActionResult(
                success=True,
                message=f"Purchased {selected_item.name} for ${price:,}",
                skill_gains={},
                money_change=-price,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=special_events
            )
        else:
            return ActionResult(
                success=False,
                message="Failed to purchase equipment",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=[]
            )

class LearnSkillsAction(MonthlyAction):
    """Interactive action to learn specific skills"""
    
    def __init__(self):
        super().__init__(
            name="Learn Skills",
            description="Choose specific skills and learning methods",
            energy_cost=0,  # Variable based on method
            money_cost=0   # Variable based on method
        )
        self.learning_system = EnhancedLearningSystem()
        self.learning_ui = LearningUI()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        if game_state.player.energy < 10:
            return False, "Not enough energy to learn (need at least 10)"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Interactive learning session"""
        # Start interactive learning session
        result = self.learning_ui.show_learning_menu(game_state.player)
        
        if result is None:
            return ActionResult(
                success=False,
                message="Learning session cancelled",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        skill, method, tutorial = result
        
        # Calculate learning effectiveness
        session = self.learning_system.calculate_learning_effectiveness(
            skill, method, game_state.player, tutorial
        )
        
        # Check if player can afford this
        if game_state.player.money < session.cost:
            return ActionResult(
                success=False,
                message=f"Cannot afford {method.value[0]} (costs ${session.cost})",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        if game_state.player.energy < session.energy_cost:
            return ActionResult(
                success=False,
                message=f"Not enough energy for {method.value[0]} (need {session.energy_cost})",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        # Apply learning results
        game_state.player.skills.improve_skill(session.skill, session.skill_gain)
        
        # Show detailed feedback
        self.learning_ui.show_learning_result(session)
        
        # Create skill gains dict
        skill_gains = {session.skill: session.skill_gain}
        
        # Special events from learning
        special_events = [session.description] + session.additional_effects
        
        return ActionResult(
            success=True,
            message=f"Improved {session.skill.value} by {session.skill_gain} points",
            skill_gains=skill_gains,
            money_change=-session.cost,
            reputation_change=0,
            energy_cost=session.energy_cost,
            special_events=special_events
        )

class NetworkAction(MonthlyAction):
    """Action to network with industry people"""
    
    def __init__(self):
        super().__init__(
            name="Network",
            description="Meet with industry contacts and build relationships",
            energy_cost=15,
            money_cost=25
        )
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Network with NPCs"""
        # Select random NPC to meet
        available_npcs = [npc for npc in game_state.npcs if npc.meetings_count < 5]
        
        if not available_npcs:
            return ActionResult(
                success=False,
                message="No new networking opportunities available this month",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=[]
            )
        
        npc = random.choice(available_npcs)
        
        # Simple networking outcome
        relationship_change = random.randint(-5, 15)
        if relationship_change > 0:
            npc.improve_relationship(relationship_change)
        else:
            npc.damage_relationship(abs(relationship_change))
        
        # Networking improves networking skill
        skill_gains = {SkillType.NETWORKING: random.randint(2, 5)}
        game_state.player.skills.improve_skill(SkillType.NETWORKING, skill_gains[SkillType.NETWORKING])
        
        # Sometimes leads to opportunities
        special_events = []
        if relationship_change > 10:
            special_events.append(f"🤝 Great connection with {npc.name}!")
            game_state.player.gain_reputation(5)
        elif relationship_change < -3:
            special_events.append(f"😬 Awkward encounter with {npc.name}")
        
        return ActionResult(
            success=True,
            message=f"Met with {npc.name} - {npc.role}",
            skill_gains=skill_gains,
            money_change=-self.money_cost,
            reputation_change=2,
            energy_cost=self.energy_cost,
            special_events=special_events
        )

class RestAction(MonthlyAction):
    """Action to rest and recover energy"""
    
    def __init__(self):
        super().__init__(
            name="Rest & Recover",
            description="Take a break and recharge your energy",
            energy_cost=0,
            money_cost=0
        )
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Rest and recover energy"""
        energy_gained = random.randint(30, 50)
        game_state.player.rest(energy_gained)
        
        return ActionResult(
            success=True,
            message=f"Rested and recovered {energy_gained} energy",
            skill_gains={},
            money_change=0,
            reputation_change=0,
            energy_cost=0,
            special_events=["😴 Sometimes you need to step back to move forward"]
        )

class GoOutPartyAction(MonthlyAction):
    """Action to go out and party"""
    
    def __init__(self):
        super().__init__(
            name="Go Out & Party",
            description="Hit the town, network, and have a few drinks",
            energy_cost=30,
            money_cost=100
        )
        self.drunk_system = DrunkProductionSystem()
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Go out partying"""
        venues = [
            "The Local Pub",
            "Underground Club",
            "Warehouse Rave",
            "Rooftop Bar",
            "Festival Afterparty"
        ]
        
        venue = random.choice(venues)
        
        # Drinking effects
        drinks_consumed = random.randint(3, 8)
        alcohol_effect = drinks_consumed * random.randint(8, 15)
        game_state.player.drink_alcohol(alcohol_effect)
        
        # Networking opportunities while drunk
        networking_bonus = random.randint(1, 5)
        game_state.player.skills.improve_skill(SkillType.NETWORKING, networking_bonus)
        
        # Set last night activities
        game_state.player.last_night_activities = f"partied at {venue}"
        
        # Special events
        special_events = [
            f"🍺 Hit up {venue} and had {drinks_consumed} drinks",
            f"🤝 Met some interesting people (+{networking_bonus} networking)"
        ]
        
        # Random party events
        party_events = [
            "🎵 Discovered a new track that blew your mind",
            "😅 Got into a deep conversation about 909 drum machines",
            "🕺 Danced until your feet hurt",
            "🤪 Convinced someone that your music is 'revolutionary'",
            "📱 Got three new Instagram followers",
            "🎧 Argued with someone about the 'real' definition of techno",
            "💸 Bought everyone a round (and regretted it)",
            "🚗 Took an expensive Uber home"
        ]
        
        special_events.append(random.choice(party_events))
        
        # Very drunk events
        if game_state.player.sobriety_level < 30:
            drunk_events = [
                "🤮 You may have told an A&R your life story",
                "📞 Drunk texted your ex about your 'amazing' beats",
                "🏠 Somehow ended up at a house party in a different city",
                "🎤 Performed an impromptu DJ set on your phone",
                "🚨 Nearly got kicked out for being too 'enthusiastic'"
            ]
            special_events.append(random.choice(drunk_events))
        
        return ActionResult(
            success=True,
            message=f"Went out to {venue} - {game_state.player.get_sobriety_description()}",
            skill_gains={SkillType.NETWORKING: networking_bonus},
            money_change=-self.money_cost,
            reputation_change=2,  # Some reputation from being seen
            energy_cost=self.energy_cost,
            special_events=special_events
        )

class MorningReviewAction(MonthlyAction):
    """Action to review last night's work"""
    
    def __init__(self):
        super().__init__(
            name="Morning After Review",
            description="Listen to what you made last night (if you dare)",
            energy_cost=10,
            money_cost=0
        )
        self.drunk_system = DrunkProductionSystem()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        base_check = super().can_perform(game_state)
        if not base_check[0]:
            return base_check
        
        # Can only review if there are drunk tracks
        drunk_tracks = [t for t in game_state.portfolio.tracks if t.made_while_drunk and t.morning_after_rating is None]
        if not drunk_tracks:
            return False, "No drunk tracks to review"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Review drunk tracks"""
        # Find unreviewed drunk tracks
        drunk_tracks = [t for t in game_state.portfolio.tracks if t.made_while_drunk and t.morning_after_rating is None]
        
        if not drunk_tracks:
            return ActionResult(
                success=False,
                message="No drunk tracks to review",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        # Review the most recent drunk track
        track = drunk_tracks[-1]
        
        # Generate morning after review
        review_text = self.drunk_system.generate_morning_after_review(track)
        
        # Rate the track when sober
        sober_rating = max(1, track.quality - random.randint(10, 30))
        track.morning_after_rating = sober_rating
        
        special_events = [
            f"🌅 Morning review of '{track.title}':",
            f"😱 {review_text}",
            f"🎯 Sober rating: {sober_rating}/100 (was {track.quality}/100 when drunk)"
        ]
        
        # Option to delete the track
        if sober_rating < 20:
            special_events.append("🗑️ This track is so bad you consider deleting it")
        
        # Recovery from hangover
        if game_state.player.hangover_level > 0:
            recovery = random.randint(5, 15)
            game_state.player.recover_from_hangover(recovery)
            special_events.append(f"💊 Hangover recovery: -{recovery}")
        
        return ActionResult(
            success=True,
            message=f"Reviewed '{track.title}' with fresh (sober) ears",
            skill_gains={},
            money_change=0,
            reputation_change=0,
            energy_cost=self.energy_cost,
            special_events=special_events
        )

class SubmitDemoAction(MonthlyAction):
    """Action to submit demos to record labels"""
    
    def __init__(self):
        super().__init__(
            name="Submit Demo",
            description="Send your tracks to record labels for consideration",
            energy_cost=15,
            money_cost=0  # Variable cost per submission
        )
        self.submission_system = LabelSubmissionSystem()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        base_check = super().can_perform(game_state)
        if not base_check[0]:
            return base_check
        
        # Need tracks to submit
        if not game_state.portfolio.get_unreleased_tracks():
            return False, "No unreleased tracks to submit"
        
        # Need available labels
        suitable_labels = self.submission_system.get_label_recommendations(
            game_state.player, game_state.available_labels
        )
        if not suitable_labels:
            return False, "No suitable labels available for your current level"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Submit demo to labels"""
        # Get suitable labels
        suitable_labels = self.submission_system.get_label_recommendations(
            game_state.player, game_state.available_labels
        )
        
        if not suitable_labels:
            return ActionResult(
                success=False,
                message="No suitable labels available",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=[]
            )
        
        # Get best unreleased track
        unreleased_tracks = game_state.portfolio.get_unreleased_tracks()
        if not unreleased_tracks:
            return ActionResult(
                success=False,
                message="No unreleased tracks to submit",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=[]
            )
        
        # Select best track
        best_track = max(unreleased_tracks, key=lambda t: t.quality)
        
        # Submit to 1-3 labels
        submissions_made = 0
        total_cost = 0
        special_events = []
        
        for label in suitable_labels[:3]:  # Try up to 3 labels
            if game_state.player.money >= 25:  # Minimum submission cost
                result = self.submission_system.submit_demo(best_track, label, game_state.player)
                
                if result.success:
                    game_state.active_submissions.append(result.submission)
                    game_state.player.money -= result.cost
                    total_cost += result.cost
                    submissions_made += 1
                    
                    special_events.append(f"📧 {result.message}")
                    
                    # Generate industry buzz for high-quality tracks
                    if best_track.quality > 70:
                        buzz_events = self.submission_system.simulate_industry_buzz(best_track, game_state.player)
                        special_events.extend(buzz_events)
        
        if submissions_made == 0:
            return ActionResult(
                success=False,
                message="Could not afford any submissions",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=[]
            )
        
        # Business skill improvement
        skill_gains = {SkillType.BUSINESS: random.randint(1, 3)}
        game_state.player.skills.improve_skill(SkillType.BUSINESS, skill_gains[SkillType.BUSINESS])
        
        return ActionResult(
            success=True,
            message=f"Submitted '{best_track.title}' to {submissions_made} labels",
            skill_gains=skill_gains,
            money_change=-total_cost,
            reputation_change=1,  # Small rep boost for being active
            energy_cost=self.energy_cost,
            special_events=special_events
        )

class CheckSubmissionsAction(MonthlyAction):
    """Action to check demo submission responses"""
    
    def __init__(self):
        super().__init__(
            name="Check Submissions",
            description="Review responses from record labels",
            energy_cost=5,
            money_cost=0
        )
        self.submission_system = LabelSubmissionSystem()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if action can be performed"""
        base_check = super().can_perform(game_state)
        if not base_check[0]:
            return base_check
        
        # Need pending submissions
        pending_submissions = [s for s in game_state.active_submissions if s.status == "pending"]
        if not pending_submissions:
            return False, "No pending submissions to check"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Check submission responses"""
        from datetime import datetime
        
        # Find submissions ready for response
        current_date = datetime.now().strftime("%Y-%m-%d")
        ready_submissions = [
            s for s in game_state.active_submissions 
            if s.status == "pending" and s.response_due_date <= current_date
        ]
        
        if not ready_submissions:
            return ActionResult(
                success=False,
                message="No responses ready yet",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=self.energy_cost,
                special_events=["⏰ Still waiting for label responses..."]
            )
        
        special_events = []
        total_reputation_change = 0
        
        for submission in ready_submissions[:3]:  # Process up to 3 responses
            # Find the label and track
            label = next((l for l in game_state.available_labels if l.name == submission.label_name), None)
            track = next((t for t in game_state.portfolio.tracks if t.title == submission.track_title), None)
            
            if label and track:
                # Process the response
                updated_submission = self.submission_system.process_submission_response(
                    submission, label, track, game_state.player
                )
                
                # Update in game state
                for i, s in enumerate(game_state.active_submissions):
                    if s.label_name == submission.label_name and s.track_title == submission.track_title:
                        game_state.active_submissions[i] = updated_submission
                        break
                
                # Generate event based on response
                response_emoji = self._get_response_emoji(updated_submission.response)
                special_events.append(f"{response_emoji} {updated_submission.label_name}: {updated_submission.feedback}")
                
                # Handle different response types
                if updated_submission.response.value in ["Immediate Accept", "Conditional Accept"]:
                    total_reputation_change += 20
                    if updated_submission.advance_offered:
                        special_events.append(f"💰 Advance offered: ${updated_submission.advance_offered}")
                elif updated_submission.response.value == "Feedback Rejection":
                    total_reputation_change += 2  # Small boost for getting feedback
                elif updated_submission.response.value == "Immediate Rejection":
                    total_reputation_change -= 5  # Reputation hit for terrible submissions
        
        return ActionResult(
            success=True,
            message=f"Checked {len(ready_submissions)} submission responses",
            skill_gains={},
            money_change=0,
            reputation_change=total_reputation_change,
            energy_cost=self.energy_cost,
            special_events=special_events
        )
    
    def _get_response_emoji(self, response) -> str:
        """Get emoji for response type"""
        emoji_map = {
            "Immediate Accept": "🎉",
            "Conditional Accept": "✨",
            "Maybe/Hold": "🤔",
            "Feedback Rejection": "📝",
            "Standard Rejection": "📋",
            "Immediate Rejection": "💀"
        }
        return emoji_map.get(response.value, "📧")

class CheckEventsAction(MonthlyAction):
    """Action to check for random events and opportunities"""
    
    def __init__(self):
        super().__init__(
            name="Check Events",
            description="Check for random events, opportunities, and industry news",
            energy_cost=5,
            money_cost=0
        )
        self.event_system = RandomEventSystem()
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Check for random events"""
        # Trigger monthly events
        random_events = self.event_system.trigger_events(
            EventTrigger.MONTHLY_TICK, 
            game_state.player
        )
        
        # Also check for social media events
        social_events = self.event_system.trigger_events(
            EventTrigger.SOCIAL_MEDIA,
            game_state.player,
            game_state.portfolio.tracks[-1] if game_state.portfolio.tracks else None
        )
        
        all_events = random_events + social_events
        special_events = []
        total_money_change = 0
        total_reputation_change = 0
        total_energy_change = 0
        
        if not all_events:
            # Always show something to keep player engaged
            mundane_events = [
                "📱 No new notifications. Your phone feels unusually quiet.",
                "📧 Just spam in your email. The music industry is cruel.",
                "🎵 You browse SoundCloud for inspiration but find nothing exciting.",
                "📊 Check your streaming stats - slow but steady progress.",
                "🤔 Wonder if you should try a different genre...",
                "📰 Read industry news. Everyone else seems to be 'making it'.",
                "🎧 Listen to your old tracks. Were they always this bad?",
                "💭 Contemplate the meaning of 'underground' music.",
                "🌟 Dream about your breakthrough moment.",
                "⏰ Time passes. The grind continues."
            ]
            special_events.append(random.choice(mundane_events))
        else:
            # Apply event effects
            for event in all_events:
                event_effects = self.event_system.apply_event_effects(event, game_state.player)
                special_events.append(f"🎲 {event.title}: {event.description}")
                
                # Apply event changes
                game_state.player.money += event.money_change
                game_state.player.reputation += event.reputation_change
                game_state.player.energy += event.energy_change
                
                total_money_change += event.money_change
                total_reputation_change += event.reputation_change
                total_energy_change += event.energy_change
        
        # Show event statistics
        stats = self.event_system.get_event_statistics()
        if stats["total_events"] > 0:
            special_events.append(f"📊 Event History: {stats['total_events']} events, {stats['near_miss_streak']} near misses")
        
        return ActionResult(
            success=True,
            message=f"Checked events and opportunities ({len(all_events)} new events)",
            skill_gains={},
            money_change=total_money_change,
            reputation_change=total_reputation_change,
            energy_cost=self.energy_cost + total_energy_change,
            special_events=special_events
        )

class SaveGameAction(MonthlyAction):
    """Action to save the game"""
    
    def __init__(self):
        super().__init__(
            name="Save Game",
            description="Save your progress to a save slot",
            energy_cost=0,
            money_cost=0
        )
        self.save_system = SaveSystem()
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Save the game"""
        # For demo purposes, save to slot 1
        # In full implementation, this would show a save slot selection menu
        try:
            success = self.save_system.save_game(game_state, slot_id=1, 
                                               description="Auto-save during gameplay")
            
            if success:
                return ActionResult(
                    success=True,
                    message="Game saved successfully to slot 1",
                    skill_gains={},
                    money_change=0,
                    reputation_change=0,
                    energy_cost=0,
                    special_events=["💾 Progress saved - you can continue later"]
                )
            else:
                return ActionResult(
                    success=False,
                    message="Failed to save game",
                    skill_gains={},
                    money_change=0,
                    reputation_change=0,
                    energy_cost=0,
                    special_events=["❌ Save failed - try again"]
                )
        
        except Exception as e:
            return ActionResult(
                success=False,
                message=f"Save error: {str(e)}",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=["❌ Save system error"]
            )

class LoadGameAction(MonthlyAction):
    """Action to load a saved game"""
    
    def __init__(self):
        super().__init__(
            name="Load Game",
            description="Load progress from a save slot",
            energy_cost=0,
            money_cost=0
        )
        self.save_system = SaveSystem()
    
    def can_perform(self, game_state: GameState) -> tuple[bool, str]:
        """Check if load is possible"""
        # Check if there are any saves
        save_slots = self.save_system.get_save_slots()
        has_saves = any(slot['exists'] for slot in save_slots)
        
        if not has_saves:
            return False, "No saved games found"
        
        return True, ""
    
    def perform(self, game_state: GameState) -> ActionResult:
        """Load a saved game"""
        # For demo purposes, load from slot 1
        # In full implementation, this would show a load slot selection menu
        try:
            # Get save slot info
            save_slots = self.save_system.get_save_slots()
            slot_1_info = save_slots[0]  # Slot 1 is index 0
            
            if not slot_1_info['exists']:
                return ActionResult(
                    success=False,
                    message="No saved game in slot 1",
                    skill_gains={},
                    money_change=0,
                    reputation_change=0,
                    energy_cost=0,
                    special_events=["📂 Save slot 1 is empty"]
                )
            
            # Load the game
            loaded_state = self.save_system.load_game(slot_id=1)
            
            # Copy loaded state to current game state
            # This is a simplified approach - in full implementation, 
            # you'd return the loaded state to replace the current one
            game_state.player = loaded_state.player
            game_state.portfolio = loaded_state.portfolio
            game_state.equipment = loaded_state.equipment
            game_state.npcs = loaded_state.npcs
            game_state.active_submissions = loaded_state.active_submissions
            game_state.current_date = loaded_state.current_date
            game_state.stats = loaded_state.stats
            game_state.difficulty = loaded_state.difficulty
            game_state.tutorial_completed = loaded_state.tutorial_completed
            
            return ActionResult(
                success=True,
                message=f"Loaded game: {slot_1_info['producer_alias']} ({slot_1_info['genre']})",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[
                    f"📂 Loaded: {slot_1_info['producer_alias']}",
                    f"🌟 Reputation: {slot_1_info['reputation']}",
                    f"💰 Money: ${slot_1_info['money']}",
                    f"🎵 Tracks: {slot_1_info['total_tracks']}",
                    f"📅 Date: {loaded_state.current_date.get_display_date()}"
                ]
            )
        
        except Exception as e:
            return ActionResult(
                success=False,
                message=f"Load error: {str(e)}",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=["❌ Load system error"]
            )

class ActionManager:
    """Manages available actions and their execution"""
    
    def __init__(self):
        self.actions = {
            ActionType.PRODUCE_MUSIC: ProduceMusicAction(),
            ActionType.UPGRADE_EQUIPMENT: UpgradeEquipmentAction(),
            ActionType.LEARN_SKILLS: LearnSkillsAction(),
            ActionType.NETWORK: NetworkAction(),
            ActionType.REST: RestAction(),
            ActionType.GO_OUT_PARTY: GoOutPartyAction(),
            ActionType.MORNING_REVIEW: MorningReviewAction(),
            ActionType.SUBMIT_DEMO: SubmitDemoAction(),
            ActionType.CHECK_SUBMISSIONS: CheckSubmissionsAction(),
            ActionType.CHECK_EVENTS: CheckEventsAction(),
            ActionType.SAVE_GAME: SaveGameAction(),
            ActionType.LOAD_GAME: LoadGameAction()
        }
    
    def get_available_actions(self, game_state: GameState) -> List[tuple[ActionType, MonthlyAction, bool, str]]:
        """Get list of available actions with their availability status"""
        available_actions = []
        
        for action_type, action in self.actions.items():
            can_perform, reason = action.can_perform(game_state)
            available_actions.append((action_type, action, can_perform, reason))
        
        return available_actions
    
    def perform_action(self, action_type: ActionType, game_state: GameState) -> ActionResult:
        """Perform an action"""
        action = self.actions.get(action_type)
        if not action:
            return ActionResult(
                success=False,
                message="Unknown action",
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        can_perform, reason = action.can_perform(game_state)
        if not can_perform:
            return ActionResult(
                success=False,
                message=reason,
                skill_gains={},
                money_change=0,
                reputation_change=0,
                energy_cost=0,
                special_events=[]
            )
        
        # Perform the action
        result = action.perform(game_state)
        
        # Apply changes to game state
        game_state.player.use_energy(result.energy_cost)
        game_state.player.money += result.money_change
        game_state.player.reputation += result.reputation_change
        
        return result