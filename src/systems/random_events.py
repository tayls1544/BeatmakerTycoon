"""
Random events and luck mechanics for BeatMaker Tycoon

This system creates the addiction-inducing dopamine hits that keep players engaged:
- Small wins (track gets 100 plays)
- Medium wins (local DJ plays your track)
- Big wins (BBC Radio 1 mention)
- Jackpot wins (viral TikTok)
- Near-miss addiction mechanics
"""
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import random
from datetime import datetime, timedelta

from ..models import Player, Track, Genre, LabelTier

class EventType(Enum):
    """Types of random events"""
    SMALL_WIN = "small_win"
    MEDIUM_WIN = "medium_win"
    BIG_WIN = "big_win"
    JACKPOT_WIN = "jackpot_win"
    NEAR_MISS = "near_miss"
    SETBACK = "setback"
    OPPORTUNITY = "opportunity"
    INDUSTRY_GOSSIP = "industry_gossip"
    TECHNICAL_ISSUE = "technical_issue"
    INSPIRATION = "inspiration"

class EventTrigger(Enum):
    """What triggers random events"""
    TRACK_PRODUCTION = "track_production"
    LABEL_SUBMISSION = "label_submission"
    NETWORKING = "networking"
    MONTHLY_TICK = "monthly_tick"
    REPUTATION_MILESTONE = "reputation_milestone"
    SOCIAL_MEDIA = "social_media"
    EQUIPMENT_PURCHASE = "equipment_purchase"

@dataclass
class RandomEvent:
    """A random event that can happen to the player"""
    event_type: EventType
    title: str
    description: str
    money_change: int = 0
    reputation_change: int = 0
    energy_change: int = 0
    probability: float = 0.1  # Base probability
    requirements: Dict[str, any] = None
    effects: Dict[str, any] = None
    
    def __post_init__(self):
        if self.requirements is None:
            self.requirements = {}
        if self.effects is None:
            self.effects = {}

class RandomEventSystem:
    """System for managing random events and luck mechanics"""
    
    def __init__(self):
        self.event_history: List[RandomEvent] = []
        self.near_miss_streak = 0  # Track near misses for addiction mechanics
        self.last_jackpot_date = None
        self.viral_track_cooldown = 0
        
        # Import horror stories for integration
        from .producer_horror_stories import ProducerHorrorStories
        self.horror_stories = ProducerHorrorStories()
        
    def trigger_events(self, trigger: EventTrigger, player: Player, 
                      track: Optional[Track] = None, 
                      context: Optional[Dict] = None) -> List[RandomEvent]:
        """Trigger random events based on trigger type"""
        events = []
        context = context or {}
        
        # Get possible events for this trigger
        possible_events = self._get_events_for_trigger(trigger, player, track, context)
        
        # Roll for each possible event
        for event_template in possible_events:
            if self._should_trigger_event(event_template, player, track, context):
                # Create actual event instance
                event = self._create_event_instance(event_template, player, track, context)
                events.append(event)
                self.event_history.append(event)
                
                # Update system state
                self._update_system_state(event)
        
        return events
    
    def _get_events_for_trigger(self, trigger: EventTrigger, player: Player, 
                               track: Optional[Track], context: Dict) -> List[RandomEvent]:
        """Get all possible events for a trigger"""
        events = []
        
        if trigger == EventTrigger.TRACK_PRODUCTION:
            events.extend(self._get_production_events(player, track))
        elif trigger == EventTrigger.LABEL_SUBMISSION:
            events.extend(self._get_submission_events(player, track, context))
        elif trigger == EventTrigger.NETWORKING:
            events.extend(self._get_networking_events(player, context))
        elif trigger == EventTrigger.MONTHLY_TICK:
            events.extend(self._get_monthly_events(player))
        elif trigger == EventTrigger.REPUTATION_MILESTONE:
            events.extend(self._get_reputation_milestone_events(player, context))
        elif trigger == EventTrigger.SOCIAL_MEDIA:
            events.extend(self._get_social_media_events(player, track))
        elif trigger == EventTrigger.EQUIPMENT_PURCHASE:
            events.extend(self._get_equipment_events(player, context))
        
        return events
    
    def _get_production_events(self, player: Player, track: Track) -> List[RandomEvent]:
        """Events that can happen during track production"""
        events = []
        
        # Small wins - track quality milestones
        if track.quality > 80:
            events.append(RandomEvent(
                event_type=EventType.SMALL_WIN,
                title="🎵 Creative Breakthrough",
                description=f"'{track.title}' feels like your best work yet! You can't stop listening to it.",
                reputation_change=5,
                probability=0.3
            ))
        
        # Technical issues
        if track.quality < 40:
            events.append(RandomEvent(
                event_type=EventType.TECHNICAL_ISSUE,
                title="💻 DAW Crash Nightmare",
                description="Your DAW crashes and you lose 2 hours of work. Time to invest in better equipment?",
                energy_change=-10,
                probability=0.15
            ))
        
        # Inspiration strikes
        if player.reputation > 500:
            events.append(RandomEvent(
                event_type=EventType.INSPIRATION,
                title="✨ Lightning in a Bottle",
                description="You stumble upon a melody that gives you chills. This could be 'the one'.",
                reputation_change=10,
                probability=0.1,
                effects={"track_quality_bonus": 15}
            ))
        
        # Neighbor complaints for loud production
        if track.production_time > 6 and player.neighbor_complaints > 0:
            events.append(RandomEvent(
                event_type=EventType.SETBACK,
                title="🏠 Noise Complaint",
                description="Mrs. Henderson calls the landlord about your late-night sessions. Maybe time to soundproof?",
                reputation_change=-2,
                probability=0.2
            ))
        
        return events
    
    def _get_submission_events(self, player: Player, track: Track, context: Dict) -> List[RandomEvent]:
        """Events that can happen during label submissions"""
        events = []
        
        # Near miss - almost signed
        if track.quality > 70:
            events.append(RandomEvent(
                event_type=EventType.NEAR_MISS,
                title="🤏 So Close!",
                description="Label A&R says 'We loved it but it's not quite right for us. Keep us posted on future releases!'",
                reputation_change=3,
                probability=0.25,
                effects={"near_miss": True}
            ))
        
        # Industry gossip
        if player.reputation > 1000:
            events.append(RandomEvent(
                event_type=EventType.INDUSTRY_GOSSIP,
                title="👂 Industry Chatter",
                description="Someone on a producer forum mentions your name. 'That producer is one to watch.'",
                reputation_change=8,
                probability=0.15
            ))
        
        return events
    
    def _get_networking_events(self, player: Player, context: Dict) -> List[RandomEvent]:
        """Events that can happen during networking"""
        events = []
        
        # Opportunity - collaboration offer
        if player.reputation > 300:
            events.append(RandomEvent(
                event_type=EventType.OPPORTUNITY,
                title="🤝 Collaboration Offer",
                description="A fellow producer wants to collaborate. They have connections at major labels.",
                reputation_change=15,
                probability=0.2,
                effects={"collaboration_offer": True}
            ))
        
        # Industry gossip
        events.append(RandomEvent(
            event_type=EventType.INDUSTRY_GOSSIP,
            title="☕ Coffee Shop Intel",
            description="Overhear A&R talking about signing 'fresh talent' in your genre. Interesting...",
            reputation_change=2,
            probability=0.1
        ))
        
        return events
    
    def _get_monthly_events(self, player: Player) -> List[RandomEvent]:
        """Events that can happen during monthly tick"""
        events = []
        
        # Add horror story events
        horror_story = self.horror_stories.get_contextual_story(player)
        if horror_story:
            events.append(RandomEvent(
                event_type=EventType.SETBACK,
                title=horror_story.title,
                description=horror_story.description,
                money_change=horror_story.effects.get("money", 0),
                reputation_change=horror_story.effects.get("reputation", 0),
                energy_change=horror_story.effects.get("energy", 0),
                probability=0.3,  # 30% chance of horror story
                effects={"horror_story": True}
            ))
        
        # Viral moment - jackpot win
        if player.reputation > 2000 and self.viral_track_cooldown <= 0:
            events.append(RandomEvent(
                event_type=EventType.JACKPOT_WIN,
                title="📱 VIRAL MOMENT!",
                description="Your track explodes on TikTok! 2.3M views overnight. Labels are calling.",
                money_change=5000,
                reputation_change=500,
                probability=0.02,  # Very rare
                effects={"viral_moment": True}
            ))
        
        # BBC Radio 1 mention - big win
        if player.reputation > 1500:
            events.append(RandomEvent(
                event_type=EventType.BIG_WIN,
                title="📻 BBC Radio 1 Play!",
                description="Pete Tong just played your track on Radio 1! Your phone won't stop buzzing.",
                money_change=1000,
                reputation_change=200,
                probability=0.05
            ))
        
        # Local DJ play - medium win
        if player.reputation > 500:
            events.append(RandomEvent(
                event_type=EventType.MEDIUM_WIN,
                title="🎧 Local DJ Love",
                description="A respected local DJ has been hammering your track. People are asking 'Who made this?'",
                reputation_change=50,
                probability=0.1
            ))
        
        # Streaming milestone - small win
        if player.reputation > 100:
            events.append(RandomEvent(
                event_type=EventType.SMALL_WIN,
                title="📈 Streaming Milestone",
                description="Your track just hit 1,000 plays on Spotify! The algorithm is picking up on it.",
                money_change=25,
                reputation_change=10,
                probability=0.15
            ))
        
        # Equipment failure setback (now using horror stories)
        from .producer_horror_stories import HorrorStoryType
        equipment_story = self.horror_stories.get_random_story(HorrorStoryType.EQUIPMENT_DISASTER)
        if equipment_story and player.money > 500:
            events.append(RandomEvent(
                event_type=EventType.SETBACK,
                title=equipment_story.title,
                description=equipment_story.description,
                money_change=equipment_story.effects.get("money", -300),
                probability=0.08
            ))
        
        # Inspiration from listening to other music
        events.append(RandomEvent(
            event_type=EventType.INSPIRATION,
            title="🎼 Musical Revelation",
            description="You hear a track that completely shifts your perspective. New creative doors open.",
            energy_change=20,
            probability=0.12,
            effects={"inspiration_bonus": 10}
        ))
        
        return events
    
    def _get_reputation_milestone_events(self, player: Player, context: Dict) -> List[RandomEvent]:
        """Events triggered by reputation milestones"""
        events = []
        milestone = context.get("milestone", 0)
        
        if milestone == 1000:
            events.append(RandomEvent(
                event_type=EventType.OPPORTUNITY,
                title="🏆 Underground Recognition",
                description="You're getting noticed in the underground scene. Better booking opportunities open up.",
                reputation_change=25,
                probability=1.0,  # Guaranteed
                effects={"unlock_better_gigs": True}
            ))
        
        elif milestone == 2500:
            events.append(RandomEvent(
                event_type=EventType.OPPORTUNITY,
                title="🎯 Industry Attention",
                description="Major labels are starting to take notice. You're on their radar now.",
                reputation_change=50,
                probability=1.0,
                effects={"industry_attention": True}
            ))
        
        elif milestone == 5000:
            events.append(RandomEvent(
                event_type=EventType.JACKPOT_WIN,
                title="⭐ Breakthrough Artist",
                description="You've officially 'made it' in the industry. The phone won't stop ringing.",
                money_change=2000,
                reputation_change=100,
                probability=1.0,
                effects={"breakthrough_status": True}
            ))
        
        return events
    
    def _get_social_media_events(self, player: Player, track: Track) -> List[RandomEvent]:
        """Events related to social media and online presence"""
        events = []
        
        # Influencer discovers your track
        if track and track.quality > 75:
            events.append(RandomEvent(
                event_type=EventType.MEDIUM_WIN,
                title="📱 Influencer Boost",
                description="A music influencer with 50k followers just posted your track. Comments are pouring in!",
                reputation_change=30,
                probability=0.08
            ))
        
        # Playlist addition
        if player.reputation > 800:
            events.append(RandomEvent(
                event_type=EventType.SMALL_WIN,
                title="📝 Playlist Addition",
                description="Your track gets added to a popular Spotify playlist. Streams are climbing!",
                money_change=100,
                reputation_change=15,
                probability=0.12
            ))
        
        return events
    
    def _get_equipment_events(self, player: Player, context: Dict) -> List[RandomEvent]:
        """Events related to equipment purchases"""
        events = []
        
        # Inspiration from new gear
        events.append(RandomEvent(
            event_type=EventType.INSPIRATION,
            title="⚡ New Gear Inspiration",
            description="Your new equipment opens up creative possibilities you never imagined.",
            energy_change=15,
            probability=0.3,
            effects={"gear_inspiration": True}
        ))
        
        # Buyer's remorse
        if context.get("expensive_purchase", False):
            events.append(RandomEvent(
                event_type=EventType.SETBACK,
                title="💸 Buyer's Remorse",
                description="Did you really need that expensive plugin? Your bank account suggests otherwise.",
                energy_change=-5,
                probability=0.15
            ))
        
        return events
    
    def _should_trigger_event(self, event: RandomEvent, player: Player, 
                            track: Optional[Track], context: Dict) -> bool:
        """Determine if an event should trigger"""
        # Check base probability
        if random.random() > event.probability:
            return False
        
        # Check requirements
        if not self._check_requirements(event, player, track, context):
            return False
        
        # Addiction mechanics - increase probability after near misses
        if event.event_type in [EventType.SMALL_WIN, EventType.MEDIUM_WIN]:
            if self.near_miss_streak > 0:
                # Increase probability by 20% per near miss
                boosted_probability = min(1.0, event.probability * (1 + 0.2 * self.near_miss_streak))
                if random.random() > boosted_probability:
                    return False
        
        return True
    
    def _check_requirements(self, event: RandomEvent, player: Player, 
                          track: Optional[Track], context: Dict) -> bool:
        """Check if event requirements are met"""
        if not event.requirements:
            return True
        
        # Check reputation requirement
        if "min_reputation" in event.requirements:
            if player.reputation < event.requirements["min_reputation"]:
                return False
        
        # Check track quality requirement
        if "min_track_quality" in event.requirements and track:
            if track.quality < event.requirements["min_track_quality"]:
                return False
        
        # Check money requirement
        if "min_money" in event.requirements:
            if player.money < event.requirements["min_money"]:
                return False
        
        return True
    
    def _create_event_instance(self, template: RandomEvent, player: Player, 
                             track: Optional[Track], context: Dict) -> RandomEvent:
        """Create a specific event instance from template"""
        # Customize description based on context
        description = template.description
        
        if track:
            description = description.replace("{track_title}", track.title)
            description = description.replace("{genre}", track.genre.value)
        
        description = description.replace("{player_name}", player.name)
        description = description.replace("{reputation}", str(player.reputation))
        
        # Create new event instance
        return RandomEvent(
            event_type=template.event_type,
            title=template.title,
            description=description,
            money_change=template.money_change,
            reputation_change=template.reputation_change,
            energy_change=template.energy_change,
            probability=template.probability,
            requirements=template.requirements.copy(),
            effects=template.effects.copy()
        )
    
    def _update_system_state(self, event: RandomEvent):
        """Update system state after event"""
        # Track near misses for addiction mechanics
        if event.event_type == EventType.NEAR_MISS:
            self.near_miss_streak += 1
        elif event.event_type in [EventType.SMALL_WIN, EventType.MEDIUM_WIN, EventType.BIG_WIN]:
            self.near_miss_streak = 0  # Reset streak on win
        
        # Track jackpot timing
        if event.event_type == EventType.JACKPOT_WIN:
            self.last_jackpot_date = datetime.now()
            self.viral_track_cooldown = 6  # 6 month cooldown
        
        # Reduce viral cooldown monthly
        if self.viral_track_cooldown > 0:
            self.viral_track_cooldown -= 1
    
    def get_event_statistics(self) -> Dict[str, any]:
        """Get statistics about events"""
        if not self.event_history:
            return {
                "total_events": 0,
                "event_types": {},
                "total_money_gained": 0,
                "total_reputation_gained": 0,
                "near_miss_streak": self.near_miss_streak
            }
        
        event_types = {}
        total_money = 0
        total_reputation = 0
        
        for event in self.event_history:
            event_type = event.event_type.value
            event_types[event_type] = event_types.get(event_type, 0) + 1
            total_money += event.money_change
            total_reputation += event.reputation_change
        
        return {
            "total_events": len(self.event_history),
            "event_types": event_types,
            "total_money_gained": total_money,
            "total_reputation_gained": total_reputation,
            "near_miss_streak": self.near_miss_streak,
            "last_jackpot": self.last_jackpot_date.strftime("%Y-%m-%d") if self.last_jackpot_date else None
        }
    
    def get_recent_events(self, limit: int = 10) -> List[RandomEvent]:
        """Get recent events"""
        return self.event_history[-limit:] if self.event_history else []
    
    def apply_event_effects(self, event: RandomEvent, player: Player, 
                          track: Optional[Track] = None) -> Dict[str, any]:
        """Apply event effects to player/track"""
        effects_applied = {}
        
        if not event.effects:
            return effects_applied
        
        # Apply track quality bonus
        if "track_quality_bonus" in event.effects and track:
            bonus = event.effects["track_quality_bonus"]
            track.quality = min(100, track.quality + bonus)
            effects_applied["track_quality_bonus"] = bonus
        
        # Apply inspiration bonus to next track
        if "inspiration_bonus" in event.effects:
            # This would be stored in player state for next production
            effects_applied["inspiration_bonus"] = event.effects["inspiration_bonus"]
        
        # Unlock features
        if "unlock_better_gigs" in event.effects:
            effects_applied["unlock_better_gigs"] = True
        
        if "industry_attention" in event.effects:
            effects_applied["industry_attention"] = True
        
        if "breakthrough_status" in event.effects:
            effects_applied["breakthrough_status"] = True
        
        return effects_applied