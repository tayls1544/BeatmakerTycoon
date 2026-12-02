"""
Producer Horror Stories - Funny and relatable scenarios for BeatMaker Tycoon
Based on real producer experiences with added humor
"""
import random
from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum

from ..models import Player, Track, Genre

class HorrorStoryType(Enum):
    """Types of producer horror stories"""
    EQUIPMENT_DISASTER = "equipment_disaster"
    NEIGHBOR_COMPLAINT = "neighbor_complaint"
    CREATIVE_STRUGGLE = "creative_struggle"
    SOCIAL_MEDIA_REALITY = "social_media_reality"
    LIVE_PERFORMANCE = "live_performance"
    BUDGET_STRUGGLE = "budget_struggle"
    FAMILY_MISUNDERSTANDING = "family_misunderstanding"
    TECHNICAL_ISSUE = "technical_issue"
    INDUSTRY_REALITY = "industry_reality"

@dataclass
class ProducerHorrorStory:
    """A funny/relatable producer scenario"""
    story_type: HorrorStoryType
    title: str
    description: str
    effects: Dict[str, int]  # money, reputation, energy changes
    dialogues: List[str]  # What NPCs might say about this
    
class ProducerHorrorStories:
    """System for generating funny producer scenarios"""
    
    def __init__(self):
        self.stories = self._initialize_stories()
        
    def _initialize_stories(self) -> Dict[HorrorStoryType, List[ProducerHorrorStory]]:
        """Initialize all horror stories"""
        return {
            HorrorStoryType.EQUIPMENT_DISASTER: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.EQUIPMENT_DISASTER,
                    title="The $20 Interface Death",
                    description="Your audio interface starts making 'dying robot' sounds and begins smoking during recording. Everything now sounds like a drunk chipmunk.",
                    effects={"money": -100, "reputation": -5, "energy": -20},
                    dialogues=[
                        "I heard your interface caught fire. That's one way to make 'hot' tracks!",
                        "So that's why your last track sounded like it was recorded underwater...",
                        "Maybe invest in something that costs more than a pizza next time?"
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.EQUIPMENT_DISASTER,
                    title="The Laptop Meltdown",
                    description="Your laptop is now hot enough to fry an egg. The fan noise is louder than your kick drum. Export time: 3 hours for a 4-minute track.",
                    effects={"money": 0, "reputation": -10, "energy": -30},
                    dialogues=[
                        "I can hear your laptop fan in your mixdown. New production technique?",
                        "Thermal throttling is not a mixing effect, you know.",
                        "Your laptop sounds like it's trying to achieve liftoff."
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.EQUIPMENT_DISASTER,
                    title="MIDI Keyboard Rebellion",
                    description="Your MIDI keyboard has achieved sentience and is now playing free jazz. Your house track sounds like John Cage.",
                    effects={"money": 0, "reputation": -15, "energy": -15},
                    dialogues=[
                        "Interesting artistic choice with the random notes...",
                        "Is this some new experimental genre I'm not aware of?",
                        "Your keyboard seems to have better ideas than you do."
                    ]
                )
            ],
            
            HorrorStoryType.NEIGHBOR_COMPLAINT: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.NEIGHBOR_COMPLAINT,
                    title="Mrs. Henderson Strikes Again",
                    description="Mrs. Henderson calls the police. The officer asks if you're 'torturing small animals with synthesizers.'",
                    effects={"money": -50, "reputation": -20, "energy": -10},
                    dialogues=[
                        "I heard the police know you by name now. That's... not ideal.",
                        "Mrs. Henderson posted about you on NextDoor. You're famous!",
                        "Maybe try headphones after 6pm?"
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.NEIGHBOR_COMPLAINT,
                    title="The Roommate Ultimatum",
                    description="Your roommate left a note: 'If I hear that same 4-bar loop one more time, I'm burning your computer.'",
                    effects={"money": 0, "reputation": -5, "energy": -20},
                    dialogues=[
                        "Your roommate messaged me about 'that fucking loop.'",
                        "I heard someone's looking for a new place to live...",
                        "Loop syndrome is real. Seek help."
                    ]
                )
            ],
            
            HorrorStoryType.CREATIVE_STRUGGLE: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.CREATIVE_STRUGGLE,
                    title="The 8-Hour Hi-Hat Session",
                    description="You've spent 6 hours adjusting the hi-hat. It now sounds exactly like it did this morning, but you're convinced it's better.",
                    effects={"money": 0, "reputation": 0, "energy": -40},
                    dialogues=[
                        "Still working on that hi-hat? It's been three days...",
                        "The hi-hat sounded fine yesterday. And the day before.",
                        "This is why people use presets."
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.CREATIVE_STRUGGLE,
                    title="The Infinite Loop Trap",
                    description="You've been working on the same drop for 3 months. Your friends now refer to it as 'that fucking loop.'",
                    effects={"money": 0, "reputation": -10, "energy": -30},
                    dialogues=[
                        "Is this the same track from last year?",
                        "I've heard this loop in my nightmares.",
                        "Maybe try... finishing a track?"
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.CREATIVE_STRUGGLE,
                    title="Reference Track Depression",
                    description="You compared your track to Skrillex. You immediately question every life choice that led to this moment.",
                    effects={"money": 0, "reputation": 0, "energy": -25},
                    dialogues=[
                        "Comparing yourself to Skrillex? That's masochistic.",
                        "Your track is good... for a beginner... who started yesterday.",
                        "Maybe compare to other bedroom producers instead?"
                    ]
                )
            ],
            
            HorrorStoryType.SOCIAL_MEDIA_REALITY: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.SOCIAL_MEDIA_REALITY,
                    title="SoundCloud Echo Chamber",
                    description="Your track has 15 plays! 12 are from your family, 2 are from bots, and 1 is from someone who clicked by accident.",
                    effects={"money": 0, "reputation": -5, "energy": -15},
                    dialogues=[
                        "I see your mom is still your biggest fan.",
                        "Those SoundCloud bots really love your work!",
                        "15 plays? You're practically viral!"
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.SOCIAL_MEDIA_REALITY,
                    title="Instagram vs Reality",
                    description="You spent 4 hours making an Instagram story about your studio setup. You made 0 minutes of music.",
                    effects={"money": 0, "reputation": 2, "energy": -20},
                    dialogues=[
                        "Sick Instagram story! Where's the music though?",
                        "Your cable management is better than your mixdowns.",
                        "Maybe spend less time on the 'gram?"
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.SOCIAL_MEDIA_REALITY,
                    title="Spotify Royalty Check",
                    description="Congratulations! Your track has been streamed 10,000 times. Here's your payment: $0.67. You could make more money finding coins in sofa cushions.",
                    effects={"money": 1, "reputation": 5, "energy": -10},
                    dialogues=[
                        "I heard you can almost afford a coffee with your royalties!",
                        "10,000 streams! That's like... one pizza slice in revenue.",
                        "Living the dream, one cent at a time."
                    ]
                )
            ],
            
            HorrorStoryType.LIVE_PERFORMANCE: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.LIVE_PERFORMANCE,
                    title="Wrong BPM Disaster",
                    description="You dropped from 140 to 115 BPM. The dancefloor now looks like a zombie apocalypse movie.",
                    effects={"money": -50, "reputation": -30, "energy": -20},
                    dialogues=[
                        "I heard you cleared the floor in record time!",
                        "That tempo change was... brave. Stupid, but brave.",
                        "The promoter wants to talk to you. It's not good."
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.LIVE_PERFORMANCE,
                    title="USB Stick Death",
                    description="Your USB stick died 5 minutes before your set. You're now playing your 'demo ideas' folder to 500 confused ravers.",
                    effects={"money": -100, "reputation": -40, "energy": -30},
                    dialogues=[
                        "Your 'experimental' set was... interesting.",
                        "I didn't know unfinished loops were a genre.",
                        "Always bring a backup. And a backup's backup."
                    ]
                )
            ],
            
            HorrorStoryType.BUDGET_STRUGGLE: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.BUDGET_STRUGGLE,
                    title="Ramen Diet Activated",
                    description="You've eaten nothing but instant noodles for 2 weeks to afford that compressor plugin. Your friends stage an intervention.",
                    effects={"money": -200, "reputation": 0, "energy": -10},
                    dialogues=[
                        "You're looking a bit... malnourished.",
                        "That plugin better be worth the scurvy risk.",
                        "There are food banks, you know."
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.BUDGET_STRUGGLE,
                    title="Gear Acquisition Syndrome",
                    description="You bought a $2000 modular synth instead of paying rent. Your landlord doesn't accept 'sick basslines' as payment.",
                    effects={"money": -2000, "reputation": 10, "energy": 0},
                    dialogues=[
                        "Nice synth! Where are you living now?",
                        "Priorities: Shelter < Sick basslines",
                        "Your landlord called me looking for you..."
                    ]
                )
            ],
            
            HorrorStoryType.FAMILY_MISUNDERSTANDING: [
                ProducerHorrorStory(
                    story_type=HorrorStoryType.FAMILY_MISUNDERSTANDING,
                    title="The Family Confusion",
                    description="Your dad told everyone you're 'basically Skrillex.' Now your entire extended family expects you to play their wedding.",
                    effects={"money": 0, "reputation": -10, "energy": -20},
                    dialogues=[
                        "Your aunt called. She wants you to DJ her dog's birthday.",
                        "So when's that wedding gig your dad promised?",
                        "Family expectations vs reality. Classic."
                    ]
                ),
                ProducerHorrorStory(
                    story_type=HorrorStoryType.FAMILY_MISUNDERSTANDING,
                    title="Career Explanation Fail",
                    description="You tried to explain what you do. Your parents now think you 'play with computers' and suggest accounting instead.",
                    effects={"money": 0, "reputation": 0, "energy": -15},
                    dialogues=[
                        "Your mom asked if I could get you a 'real job.'",
                        "Accounting has stable hours, just saying...",
                        "Maybe just tell them you're a DJ. It's simpler."
                    ]
                )
            ]
        }
    
    def get_random_story(self, story_type: Optional[HorrorStoryType] = None) -> ProducerHorrorStory:
        """Get a random horror story"""
        if story_type:
            stories = self.stories.get(story_type, [])
        else:
            all_stories = []
            for story_list in self.stories.values():
                all_stories.extend(story_list)
            stories = all_stories
            
        return random.choice(stories) if stories else None
    
    def get_contextual_story(self, player: Player, recent_action: Optional[str] = None) -> Optional[ProducerHorrorStory]:
        """Get a story based on current context"""
        # Low money -> budget struggles
        if player.money < 100:
            return self.get_random_story(HorrorStoryType.BUDGET_STRUGGLE)
        
        # High neighbor complaints -> more neighbor stories
        if player.neighbor_complaints > 3:
            return self.get_random_story(HorrorStoryType.NEIGHBOR_COMPLAINT)
        
        # Recent performance -> performance disasters
        if recent_action == "play_gig":
            return self.get_random_story(HorrorStoryType.LIVE_PERFORMANCE)
        
        # Default to random
        return self.get_random_story()
    
    def apply_story_effects(self, story: ProducerHorrorStory, player: Player) -> Dict[str, int]:
        """Apply the effects of a horror story to the player"""
        effects_applied = {}
        
        if "money" in story.effects:
            player.money = max(0, player.money + story.effects["money"])
            effects_applied["money"] = story.effects["money"]
            
        if "reputation" in story.effects:
            if story.effects["reputation"] > 0:
                player.gain_reputation(story.effects["reputation"])
            else:
                player.lose_reputation(abs(story.effects["reputation"]))
            effects_applied["reputation"] = story.effects["reputation"]
            
        if "energy" in story.effects:
            player.energy = max(0, min(100, player.energy + story.effects["energy"]))
            effects_applied["energy"] = story.effects["energy"]
            
        return effects_applied