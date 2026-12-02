#!/usr/bin/env python3
"""
Standalone test to show dialogue improvements
"""
import random
from dataclasses import dataclass
from enum import Enum

# Just enough code to show the improvements

class HorrorStoryType(Enum):
    EQUIPMENT_DISASTER = "equipment_disaster"
    NEIGHBOR_COMPLAINT = "neighbor_complaint"
    CREATIVE_STRUGGLE = "creative_struggle"
    SOCIAL_MEDIA_REALITY = "social_media_reality"

@dataclass
class SampleHorrorStory:
    title: str
    description: str
    npc_reactions: list

# Sample horror stories
HORROR_STORIES = {
    HorrorStoryType.EQUIPMENT_DISASTER: [
        SampleHorrorStory(
            "The $20 Interface Death",
            "Your audio interface starts making 'dying robot' sounds and begins smoking during recording. Everything now sounds like a drunk chipmunk.",
            [
                "I heard your interface caught fire. That's one way to make 'hot' tracks!",
                "So that's why your last track sounded like it was recorded underwater...",
                "Maybe invest in something that costs more than a pizza next time?"
            ]
        ),
        SampleHorrorStory(
            "The Laptop Meltdown",
            "Your laptop is now hot enough to fry an egg. The fan noise is louder than your kick drum. Export time: 3 hours for a 4-minute track.",
            [
                "I can hear your laptop fan in your mixdown. New production technique?",
                "Your laptop sounds like it's trying to achieve liftoff."
            ]
        )
    ],
    HorrorStoryType.NEIGHBOR_COMPLAINT: [
        SampleHorrorStory(
            "Mrs. Henderson Strikes Again",
            "Mrs. Henderson calls the police. The officer asks if you're 'torturing small animals with synthesizers.'",
            [
                "I heard the police know you by name now. That's... not ideal.",
                "Mrs. Henderson posted about you on NextDoor. You're famous!"
            ]
        )
    ],
    HorrorStoryType.CREATIVE_STRUGGLE: [
        SampleHorrorStory(
            "The 8-Hour Hi-Hat Session",
            "You've spent 6 hours adjusting the hi-hat. It now sounds exactly like it did this morning, but you're convinced it's better.",
            [
                "Still working on that hi-hat? It's been three days...",
                "This is why people use presets."
            ]
        )
    ],
    HorrorStoryType.SOCIAL_MEDIA_REALITY: [
        SampleHorrorStory(
            "SoundCloud Echo Chamber",
            "Your track has 15 plays! 12 are from your family, 2 are from bots, and 1 is from someone who clicked by accident.",
            [
                "I see your mom is still your biggest fan.",
                "15 plays? You're practically viral!"
            ]
        )
    ]
}

# Sample NPCs with expanded dialogue
SAMPLE_NPCS = {
    "Chad Wellington-Smythe (Posh A&R)": {
        "intro": "I say, another bedroom producer? How... quaint.",
        "positive": [
            "Well well, you've certainly improved since we last met.",
            "I might actually consider listening to your demo now.",
            "You're almost approaching adequacy. Bravo.",
            "Hmm, less terrible than usual. Progress, I suppose.",
            "Your latest track only made me wince twice. Improvement!",
            "I played your track at the country club. They didn't immediately leave.",
            "You're becoming almost... tolerable. Don't let it go to your head."
        ],
        "negative": [
            "Still making that ghastly noise, I see.",
            "Your music is what I imagine poverty sounds like.",
            "I played your track to my therapist. She's charging me double now.",
            "This is why we don't sign people without trust funds.",
            "My ears are filing a restraining order."
        ]
    },
    "DJ Ego-Maniac": {
        "intro": "You know who I am, right? I'm basically the king of this scene.",
        "positive": [
            "Your tracks are almost as good as mine now. Almost.",
            "Not bad! You must have been studying my sets.",
            "I'll play this... at the 6am slot when everyone's gone.",
            "This reminds me of my early work. But worse.",
            "Keep it up and you might open for me... in 10 years."
        ],
        "negative": [
            "Your music is why people leave the dancefloor.",
            "This is what happens when you don't follow me on Instagram.",
            "My grandma makes better beats. And she's dead.",
            "I played this last night. The crowd started a riot.",
            "Are you trying to end my career by association?"
        ]
    },
    "Brad 'The Algorithm' Johnson": {
        "intro": "Yo! I can make ANYTHING go viral. Last week I made a sneeze hit 2M views.",
        "positive": [
            "This could work! Just needs more cowbell and a dance.",
            "I'm getting viral vibes! Like, 500K minimum.",
            "This slaps! The 12-year-olds are gonna love it.",
            "We could sync this to a cat video. Instant millions.",
            "This is giving main character energy!"
        ],
        "negative": [
            "The algorithm said no. It's not me, it's the AI.",
            "This is too long. Nobody has attention spans anymore.",
            "Sorry, this isn't meme-able enough.",
            "The vibe check failed. Try adding airhorns?",
            "My nephew could make something more viral."
        ]
    },
    "Klaus 'The Purist' Schmidt": {
        "intro": "*stares in German* You make... 'techno'?",
        "positive": [
            "*slight nod* This is... acceptable.",
            "Finally, something that doesn't insult Berghain.",
            "The kick drum is almost correct. Almost.",
            "You begin to understand the essence of techno.",
            "*approving grunt*"
        ],
        "negative": [
            "This is not techno. This is capitalism.",
            "I can hear the fun in this track. Remove it.",
            "Too many melodies. Techno is about the void.",
            "Did you produce this sober? That's your problem.",
            "This belongs in an Ibiza beach club. I'm insulted."
        ]
    }
}

def show_dialogue_variety():
    print("\n=== NPC DIALOGUE VARIETY ===\n")
    
    for npc_name, dialogues in SAMPLE_NPCS.items():
        print(f"\n{npc_name}")
        print(f"Intro: '{dialogues['intro']}'")
        print(f"\nPositive dialogues ({len(dialogues['positive'])} variations):")
        for i, dialogue in enumerate(random.sample(dialogues['positive'], min(3, len(dialogues['positive']))), 1):
            print(f"  {i}. {dialogue}")
        print(f"\nNegative dialogues ({len(dialogues['negative'])} variations):")
        for i, dialogue in enumerate(random.sample(dialogues['negative'], min(3, len(dialogues['negative']))), 1):
            print(f"  {i}. {dialogue}")

def show_horror_stories():
    print("\n\n=== PRODUCER HORROR STORIES ===\n")
    
    for story_type, stories in HORROR_STORIES.items():
        print(f"\n{story_type.value.replace('_', ' ').upper()}:")
        for story in stories:
            print(f"\n  📍 {story.title}")
            print(f"  {story.description}")
            print(f"  \n  NPCs might say:")
            for reaction in random.sample(story.npc_reactions, min(2, len(story.npc_reactions))):
                print(f"    • {reaction}")

def show_improvements_summary():
    print("\n\n=== IMPROVEMENTS SUMMARY ===\n")
    print("✅ Fixed NPC dialogue repetition:")
    print("   • Each NPC now has 5-7 dialogue variations per mood")
    print("   • Random selection ensures variety")
    print("   • Contextual responses based on player state")
    
    print("\n✅ Added hilarious producer horror stories:")
    print("   • Equipment disasters (interfaces catching fire, etc)")
    print("   • Neighbor complaints and roommate ultimatums")
    print("   • Creative struggles (8-hour hi-hat sessions)")
    print("   • Social media reality (15 SoundCloud plays)")
    
    print("\n✅ New funny NPCs added:")
    print("   • Brad 'The Algorithm' - TikTok obsessed")
    print("   • Klaus 'The Purist' - Berlin techno gatekeeper")
    print("   • Crystal Moonbeam - Festival lifestyle blogger")
    
    print("\n✅ Integration features:")
    print("   • Horror stories appear as random events")
    print("   • NPCs reference recent disasters in conversations")
    print("   • Dynamic dialogue system with fallback to varied responses")

def main():
    print("BeatMaker Tycoon - Dialogue & Story Improvements Demo")
    print("=" * 60)
    
    show_dialogue_variety()
    show_horror_stories()
    show_improvements_summary()
    
    print("\n\n🎮 The game is now much funnier and more engaging!")
    print("NPCs no longer repeat the same line - they have personality and variety!")

if __name__ == "__main__":
    main()