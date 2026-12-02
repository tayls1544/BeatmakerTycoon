"""
NPC character models for BeatMaker Tycoon
"""
from typing import List, Optional
from pydantic import BaseModel, Field
from .enums import Genre

class NPCPersonality(BaseModel):
    """NPC personality traits"""
    friendliness: int = Field(ge=0, le=100, default=50)
    professionalism: int = Field(ge=0, le=100, default=50)
    ego: int = Field(ge=0, le=100, default=50)
    helpfulness: int = Field(ge=0, le=100, default=50)
    humor: int = Field(ge=0, le=100, default=50)

class NPC(BaseModel):
    """Non-player character"""
    name: str
    role: str  # e.g., "A&R", "Local DJ", "Fellow Producer"
    personality: NPCPersonality
    
    # Relationship
    relationship_level: int = Field(ge=-100, le=100, default=0)
    meetings_count: int = Field(ge=0, default=0)
    
    # Conversation history
    last_conversation_topics: List[str] = Field(default_factory=list)
    memorable_moments: List[str] = Field(default_factory=list)
    
    # Preferences
    favorite_genres: List[Genre] = Field(default_factory=list)
    
    # Dialogue
    intro_dialogue: str
    positive_dialogues: List[str] = Field(default_factory=list)
    negative_dialogues: List[str] = Field(default_factory=list)
    advice_dialogues: List[str] = Field(default_factory=list)
    
    def get_dialogue(self) -> str:
        """Get appropriate dialogue based on relationship"""
        import random
        
        if self.meetings_count == 0:
            return self.intro_dialogue
        
        if self.relationship_level > 50:
            return random.choice(self.positive_dialogues) if self.positive_dialogues else "Hey there!"
        elif self.relationship_level < -50:
            return random.choice(self.negative_dialogues) if self.negative_dialogues else "..."
        else:
            return random.choice(self.advice_dialogues) if self.advice_dialogues else "How's it going?"
    
    def improve_relationship(self, amount: int):
        """Improve relationship with NPC"""
        self.relationship_level = min(100, self.relationship_level + amount)
        self.meetings_count += 1
    
    def damage_relationship(self, amount: int):
        """Damage relationship with NPC"""
        self.relationship_level = max(-100, self.relationship_level - amount)

# Predefined NPCs
DEFAULT_NPCS = [
    NPC(
        name="Chad Wellington-Smythe",
        role="Posh A&R at Major Label",
        personality=NPCPersonality(
            friendliness=20,
            professionalism=80,
            ego=95,
            helpfulness=10,
            humor=5
        ),
        favorite_genres=[Genre.HOUSE, Genre.PROGRESSIVE_HOUSE],
        intro_dialogue="I say, another bedroom producer? How... quaint.",
        positive_dialogues=[
            "Well well, you've certainly improved since we last met.",
            "I might actually consider listening to your demo now.",
            "You're almost approaching adequacy. Bravo.",
            "Hmm, less terrible than usual. Progress, I suppose.",
            "Your latest track only made me wince twice. Improvement!",
            "I played your track at the country club. They didn't immediately leave.",
            "You're becoming almost... tolerable. Don't let it go to your head."
        ],
        negative_dialogues=[
            "Still making that ghastly noise, I see.",
            "I thought I made it clear - don't contact me again.",
            "Security! How did this person get in here?",
            "Your music is what I imagine poverty sounds like.",
            "I played your track to my therapist. She's charging me double now.",
            "This is why we don't sign people without trust funds.",
            "My ears are filing a restraining order."
        ],
        advice_dialogues=[
            "Your production lacks a certain... je ne sais quoi.",
            "Have you considered a different career path? Banking perhaps?",
            "The mix is muddy and the master is... well, let's not discuss it.",
            "Perhaps try making music people actually want to hear?",
            "Your kick drum sounds like someone dropping wet laundry.",
            "I've heard better production from a Nokia ringtone.",
            "The arrangement has all the sophistication of a child with pots and pans."
        ]
    ),
    
    NPC(
        name="DJ Ego-Maniac",
        role="Local Club DJ",
        personality=NPCPersonality(
            friendliness=30,
            professionalism=20,
            ego=100,
            helpfulness=25,
            humor=60
        ),
        favorite_genres=[Genre.TECH_HOUSE, Genre.HOUSE],
        intro_dialogue="You know who I am, right? I'm basically the king of this scene.",
        positive_dialogues=[
            "Your tracks are almost as good as mine now. Almost.",
            "I might play your track... if you put my name on it.",
            "You're learning from the best - me!",
            "Not bad! You must have been studying my sets.",
            "I'll play this... at the 6am slot when everyone's gone.",
            "This reminds me of my early work. But worse.",
            "Keep it up and you might open for me... in 10 years."
        ],
        negative_dialogues=[
            "Your music is why people leave the dancefloor.",
            "I wouldn't play your track if you paid me.",
            "Stick to SoundCloud, mate.",
            "This is what happens when you don't follow me on Instagram.",
            "My grandma makes better beats. And she's dead.",
            "I played this last night. The crowd started a riot.",
            "Are you trying to end my career by association?"
        ],
        advice_dialogues=[
            "Your track needs more... me. I should remix it.",
            "The secret is to copy my style exactly.",
            "Have you seen my Instagram? 847 followers!",
            "You need to network more. Start by buying me drinks.",
            "The drop needs to be bigger. Like my ego.",
            "Try using the same preset pack I use. I'll sell it to you for $500.",
            "Your problem is you're not me. Work on that."
        ]
    ),
    
    NPC(
        name="Sarah 'Vinyl' Chen",
        role="Veteran Producer & Mentor",
        personality=NPCPersonality(
            friendliness=75,
            professionalism=85,
            ego=30,
            helpfulness=90,
            humor=65
        ),
        favorite_genres=[Genre.TECHNO, Genre.HOUSE],
        intro_dialogue="Hey! Always excited to meet new producers. Need any help?",
        positive_dialogues=[
            "Your progress is amazing! Keep pushing those boundaries.",
            "That last track was fire! Want to collab sometime?",
            "You're really finding your sound. I'm proud of you!",
            "This is exactly why I love mentoring - watching people grow!",
            "You've got that special something. Don't lose it.",
            "I've been telling other producers about you. You're making waves!",
            "Remember when you couldn't EQ a kick? Look at you now!"
        ],
        negative_dialogues=[
            "You seem distracted lately. Everything okay?",
            "That wasn't your best work. What happened?",
            "Maybe take a break and come back fresh?",
            "Don't let the industry grind you down. We've all been there.",
            "I know rejection hurts, but it's part of the journey.",
            "You're overthinking it. Sometimes simple is better.",
            "Hey, even deadmau5 made terrible tracks starting out."
        ],
        advice_dialogues=[
            "Try layering your kicks with a sub bass around 40-60Hz.",
            "Your arrangements are good but the energy drops in the break.",
            "Have you experimented with sidechain compression yet?",
            "Reference tracks are your friend, but don't copy - inspire.",
            "The best reverb is the one you don't notice until it's gone.",
            "Mix at low volumes. If it sounds good quiet, it'll bang loud.",
            "Your track doesn't need 47 layers. Less is often more."
        ]
    ),
    
    NPC(
        name="Karen from Accounts",
        role="Record Label Accountant",
        personality=NPCPersonality(
            friendliness=15,
            professionalism=40,
            ego=70,
            helpfulness=5,
            humor=10
        ),
        favorite_genres=[],
        intro_dialogue="Payments? Oh, you must be new here. How adorable.",
        positive_dialogues=[
            "Your payment might process this quarter. Maybe.",
            "Congratulations on your release! Payment in 6-8 months.",
            "I found your invoice! It's in the 'maybe later' pile.",
            "Good news! Your check is in the mail. Bad news: we didn't put postage.",
            "You're in our system! Right between 'Ignore' and 'Delete'.",
            "Payment approved! Just kidding. But your face was priceless.",
            "Our new policy: We pay when Mercury is in retrograde."
        ],
        negative_dialogues=[
            "Stop calling about your payment. It's only been 6 months.",
            "The contract clearly states payment 'when we feel like it'.",
            "Oh, you need money for rent? How is that my problem?",
            "Artists wanting money? In THIS economy? Hilarious.",
            "I'm filing your complaint under 'Things I'll Never Read'.",
            "Have you tried exposure? I hear it's better than money.",
            "Sir, this is accounting. We subtract, not add."
        ],
        advice_dialogues=[
            "Pro tip: Don't expect payment. Ever.",
            "Read the fine print next time. Page 47, subsection 3c.",
            "Our CEO's third yacht won't buy itself, you know.",
            "Try our new payment plan: Hope and prayers.",
            "Money is just a social construct. Unlike our profits.",
            "We operate on blockchain time: Nobody knows when anything happens.",
            "Consider it an investment in disappointment."
        ]
    ),
    
    NPC(
        name="Brad 'The Algorithm' Johnson",
        role="TikTok Music Consultant",
        personality=NPCPersonality(
            friendliness=50,
            professionalism=30,
            ego=60,
            helpfulness=40,
            humor=80
        ),
        favorite_genres=[Genre.FUTURE_BASS, Genre.DUBSTEP],
        intro_dialogue="Yo! I can make ANYTHING go viral. Last week I made a sneeze hit 2M views.",
        positive_dialogues=[
            "This could work! Just needs more cowbell and a dance.",
            "I'm getting viral vibes! Like, 500K minimum.",
            "Your track just needs a catchy 15-second hook. That's it.",
            "This slaps! The 12-year-olds are gonna love it.",
            "We could sync this to a cat video. Instant millions.",
            "The algorithm loves you today, bestie!",
            "This is giving main character energy!"
        ],
        negative_dialogues=[
            "The algorithm said no. It's not me, it's the AI.",
            "This is too long. Nobody has attention spans anymore.",
            "Needs more bass drops. Kids love bass drops.",
            "Sorry, this isn't meme-able enough.",
            "The vibe check failed. Try adding airhorns?",
            "This is giving millennial energy. Not good.",
            "My nephew could make something more viral."
        ],
        advice_dialogues=[
            "Speed it up to 150 BPM. Trust me, TikTok loves speed.",
            "Can you make a version that's exactly 14.7 seconds?",
            "Add a vocal chop that sounds like 'sheesh'. It's trending.",
            "The drop needs to hit at exactly 7 seconds. Algorithm stuff.",
            "Try using the same sounds as that corn song.",
            "Make it sound more Gen Z. Less effort, more vibes.",
            "Remember: It's not about music, it's about content."
        ]
    ),
    
    NPC(
        name="Klaus 'The Purist' Schmidt",
        role="Berlin Techno Gatekeeper",
        personality=NPCPersonality(
            friendliness=10,
            professionalism=90,
            ego=85,
            helpfulness=15,
            humor=5
        ),
        favorite_genres=[Genre.TECHNO],
        intro_dialogue="*stares in German* You make... 'techno'?",
        positive_dialogues=[
            "*slight nod* This is... acceptable.",
            "Finally, something that doesn't insult Berghain.",
            "I might play this. At my apartment. Alone.",
            "Less terrible than expected. Progress.",
            "The kick drum is almost correct. Almost.",
            "You begin to understand the essence of techno.",
            "*approving grunt*"
        ],
        negative_dialogues=[
            "This is not techno. This is capitalism.",
            "I can hear the fun in this track. Remove it.",
            "Too many melodies. Techno is about the void.",
            "Did you produce this sober? That's your problem.",
            "This belongs in an Ibiza beach club. I'm insulted.",
            "My grandmother's heart monitor has better rhythm.",
            "Please never mention my name in connection with this."
        ],
        advice_dialogues=[
            "Remove everything except the kick drum. Then remove half.",
            "If people can dance to it easily, you've failed.",
            "True techno is made at 5 AM in a basement, not your bedroom.",
            "Study the Roland 909 for 10 years. Then we talk.",
            "Your problem is you want people to enjoy this.",
            "Techno is not music. Techno is a way of life.",
            "Delete all presets. Use only sine waves. Suffer for art."
        ]
    ),
    
    NPC(
        name="Crystal Moonbeam",
        role="Festival Lifestyle Blogger",
        personality=NPCPersonality(
            friendliness=90,
            professionalism=20,
            ego=30,
            helpfulness=60,
            humor=70
        ),
        favorite_genres=[Genre.FUTURE_BASS, Genre.PROGRESSIVE_HOUSE],
        intro_dialogue="OMG hiiii! I literally LIVE for the music, you know? What's your spirit animal?",
        positive_dialogues=[
            "This track gives me such good vibes! My chakras are aligned!",
            "I can totally see people doing yoga to this at sunrise!",
            "The universe definitely brought us together for a reason!",
            "This is going straight to my 'Spiritual Journey' playlist!",
            "I'm literally crying! This touched my third eye!",
            "Can I use this for my crystal healing sessions?",
            "This frequency is raising the collective consciousness!"
        ],
        negative_dialogues=[
            "Hmm, the energy feels blocked. Have you tried meditation?",
            "This is giving me Mercury retrograde vibes...",
            "I don't think my crystals resonate with this frequency.",
            "My spirit guides are saying 'no' to this one.",
            "This disrupted my flow state. Not cool.",
            "The bass is too aggressive for my aura.",
            "Did you produce this during a full moon? It shows."
        ],
        advice_dialogues=[
            "Try producing during the golden hour. The vibes are immaculate.",
            "Have you considered adding singing bowls to the intro?",
            "The drop needs more... transcendence, you know?",
            "Burn some sage in your studio. Clear those negative frequencies.",
            "This needs 432 Hz tuning for maximum healing properties.",
            "Add some nature sounds. The algorithm loves authenticity.",
            "Remember: it's not about the music, it's about the journey."
        ]
    )
]