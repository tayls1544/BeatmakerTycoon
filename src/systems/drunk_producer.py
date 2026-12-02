"""
Drunk producer humor system for BeatMaker Tycoon
"""
import random
from typing import List, Tuple, Optional
from ..models import Genre, Track, Player

class DrunkProductionSystem:
    """System for handling drunk music production scenarios"""
    
    def __init__(self):
        self.drunk_track_titles = {
            Genre.HOUSE: [
                "Untitled_drunk_4am_v3_final_FINAL",
                "Deep_Whoops_I_Think",
                "Soulful_Regret_128bpm",
                "Groovy_Mistake_Export",
                "Funky_Why_Did_I_Make_This",
                "Underground_Embarrassment"
            ],
            Genre.TECH_HOUSE: [
                "Minimal_Maximum_Confusion",
                "Peak_Time_Disaster",
                "Warehouse_Nightmare",
                "Driving_Into_A_Wall",
                "Underground_Overground_Whatground",
                "Techno_But_Not_Really"
            ],
            Genre.TECHNO: [
                "Industrial_Accident_140bpm",
                "Berlin_Regret_Protocol",
                "Hypnotic_Headache_Loop",
                "Raw_Like_My_Emotions",
                "Dark_Like_My_Future",
                "Machinery_Having_Breakdown"
            ],
            Genre.TRANCE: [
                "Uplifting_Downward_Spiral",
                "Euphoric_Existential_Crisis",
                "Emotional_Journey_To_Nowhere",
                "Progressive_Regression",
                "Cosmic_Consciousness_Lost",
                "138bpm_Of_Pure_Confusion"
            ],
            Genre.PROGRESSIVE_HOUSE: [
                "Journey_To_The_Kitchen",
                "Atmospheric_Pressure_Drop",
                "Melodic_Breakdown_Literally",
                "Cinematic_Disaster_8min",
                "Evolving_Into_Something_Awful",
                "Breakdown_Like_My_Life"
            ],
            Genre.DUBSTEP: [
                "Filthy_Like_My_Apartment",
                "Massive_Mistake_140",
                "Crushing_My_Dreams",
                "Brutal_Reality_Check",
                "Heavy_Like_My_Heart",
                "Wobble_Like_My_Walk_Home"
            ],
            Genre.FUTURE_BASS: [
                "Melodic_Mess_Trap_Influenced",
                "Emotional_Damage_Future",
                "Dreamy_Nightmare_Colorful",
                "Ethereal_Embarrassment",
                "Colorful_Disaster_Drops",
                "Future_Past_Present_Confusion"
            ],
            Genre.DRUM_AND_BASS: [
                "Liquid_Courage_170bpm",
                "Neurofunk_Neuro_Broken",
                "Breakbeat_Breakdown_Mental",
                "Jungle_Fever_Dream",
                "Rolling_Down_Hill_Fast",
                "Complex_Patterns_Simple_Regret"
            ]
        }
        
        self.drunk_production_events = [
            "You've somehow sampled your own burp and it's now the main bassline",
            "Your track is in the key of 'confused' and changes tempo 7 times",
            "You spent 4 hours perfecting a hi-hat that sounds like a dying smoke alarm",
            "Your kick drum is pitched to 35Hz and sounds like a dying whale",
            "You've accidentally created a 23-minute ambient breakdown",
            "Your 'masterpiece' is just white noise with a kick drum",
            "You wake up to find 17 variations of the same 4-bar loop",
            "Your track somehow has more reverb than the Grand Canyon",
            "You've invented a new time signature: 7/5.5",
            "Your bassline is so low only dogs and disappointed parents can hear it",
            "You've accidentally made a track that sounds like a dial-up modem having a panic attack",
            "Your snare drum is replaced by the sound of your own disappointment"
        ]
        
        self.genre_specific_drunk_disasters = {
            Genre.HOUSE: [
                "Your soulful house track now sounds like robots having an argument",
                "The vocal sample is just you crying into the microphone",
                "Your deep house is so deep it's reached the Earth's core",
                "The groove is so funky it's actually just broken"
            ],
            Genre.TECH_HOUSE: [
                "Your minimal techno has somehow become maximal chaos",
                "The driving bassline is driving everyone away",
                "Your peak-time track is actually a valley-time disaster",
                "The warehouse vibes are more like 'abandoned building' vibes"
            ],
            Genre.TECHNO: [
                "Your German techno is somehow more confusing than German grammar",
                "The 4/4 kick pattern is now a 3.7/4.2 existential crisis",
                "Your industrial sounds are more like 'post-industrial unemployment'",
                "The hypnotic elements have hypnotized you into making terrible music"
            ],
            Genre.TRANCE: [
                "Your uplifting trance is more depressing than a funeral march",
                "The emotional journey goes from confusion to more confusion",
                "Your 138 BPM is actually 138 BPM of pure regret",
                "The breakdown is so epic it broke down your will to live"
            ],
            Genre.PROGRESSIVE_HOUSE: [
                "Your 8-minute journey feels like 8 hours of suffering",
                "The atmospheric elements are more like 'toxic atmosphere'",
                "Your cinematic track is like a B-movie horror film",
                "The evolution is actually devolution"
            ],
            Genre.DUBSTEP: [
                "Your drop is so heavy it broke the laws of physics",
                "The wobble bass is wobbling like your life choices",
                "Your sound design is more like 'sound destruction'",
                "The filthy drop is actually just filthy"
            ],
            Genre.FUTURE_BASS: [
                "Your melodic future bass sounds like the past having a breakdown",
                "The emotional content is just you being emotional about being drunk",
                "Your dreamy track is actually a nightmare",
                "The trap influences have trapped you in mediocrity"
            ],
            Genre.DRUM_AND_BASS: [
                "Your liquid D&B is more like 'solid regret'",
                "The complex drum patterns are just complexly bad",
                "Your neurofunk is more like 'neuro-broken'",
                "The rolling bassline is rolling away from your speakers in shame"
            ]
        }
    
    def calculate_drunk_quality_penalty(self, sobriety_level: int) -> int:
        """Calculate quality penalty based on sobriety level"""
        if sobriety_level >= 70:
            return 0  # Sober enough
        elif sobriety_level >= 50:
            return random.randint(5, 15)  # Tipsy - slight penalty
        elif sobriety_level >= 30:
            return random.randint(20, 35)  # Drunk - significant penalty
        elif sobriety_level >= 10:
            return random.randint(40, 55)  # Hammered - major penalty
        else:
            return random.randint(60, 80)  # Obliterated - catastrophic penalty
    
    def get_drunk_track_title(self, genre: Genre) -> str:
        """Get a drunk track title for the genre"""
        titles = self.drunk_track_titles.get(genre, ["Untitled_Drunk_Mistake"])
        return random.choice(titles)
    
    def get_drunk_production_event(self, genre: Genre) -> str:
        """Get a drunk production event"""
        # Generic drunk events
        events = self.drunk_production_events.copy()
        
        # Add genre-specific disasters
        if genre in self.genre_specific_drunk_disasters:
            events.extend(self.genre_specific_drunk_disasters[genre])
        
        return random.choice(events)
    
    def apply_drunk_effects(self, track: Track, sobriety_level: int) -> Tuple[Track, List[str]]:
        """Apply drunk effects to a track"""
        special_events = []
        
        if sobriety_level >= 70:
            # Sober - no effects
            return track, special_events
        
        # Mark as drunk track
        track.made_while_drunk = True
        track.drunk_level_when_made = sobriety_level
        
        # Apply quality penalty
        quality_penalty = self.calculate_drunk_quality_penalty(sobriety_level)
        track.quality = max(1, track.quality - quality_penalty)
        
        # Drunk track title
        if sobriety_level < 50:
            track.title = self.get_drunk_track_title(track.genre)
        
        # Add drunk production event
        drunk_event = self.get_drunk_production_event(track.genre)
        special_events.append(f"🍺 {drunk_event}")
        
        # Very drunk additional effects
        if sobriety_level < 30:
            # Chance of genre drift
            if random.random() < 0.3:
                special_events.append("🌀 Your track has mysteriously become German techno")
            
            # Chance of neighbor complaint
            if random.random() < 0.5:
                special_events.append("😤 Mrs. Henderson pounds on the wall - it's 3am!")
        
        # Extremely drunk catastrophic effects
        if sobriety_level < 10:
            special_events.append("🤮 You wake up to find your track is just 45 minutes of the same snare hit")
            track.quality = min(track.quality, 5)  # Cap quality at 5 when obliterated
        
        return track, special_events
    
    def generate_morning_after_review(self, track: Track) -> str:
        """Generate morning after review text"""
        if not track.made_while_drunk:
            return "This track sounds the same as when you made it."
        
        drunk_level = track.drunk_level_when_made
        
        if drunk_level >= 50:
            return "Not bad! The liquid courage actually helped with creativity."
        elif drunk_level >= 30:
            return "Hmm... it's not as good as you thought, but it's not terrible either."
        elif drunk_level >= 10:
            return "Oh no. This sounds like a washing machine having an existential crisis."
        else:
            return "What have you done? This is an auditory war crime."
    
    def calculate_hangover_effects(self, sobriety_level: int) -> int:
        """Calculate hangover severity based on how drunk the player was"""
        if sobriety_level >= 70:
            return 0  # No hangover
        elif sobriety_level >= 50:
            return random.randint(5, 15)  # Mild hangover
        elif sobriety_level >= 30:
            return random.randint(20, 40)  # Moderate hangover
        elif sobriety_level >= 10:
            return random.randint(45, 70)  # Severe hangover
        else:
            return random.randint(75, 100)  # Catastrophic hangover
    
    def apply_hangover_penalties(self, player: Player) -> List[str]:
        """Apply hangover penalties to player"""
        penalties = []
        
        if player.hangover_level == 0:
            return penalties
        
        # Energy penalty
        energy_penalty = min(player.hangover_level // 2, 40)
        player.energy = max(0, player.energy - energy_penalty)
        penalties.append(f"💀 Hangover drains {energy_penalty} energy")
        
        # Temporary skill penalties (not permanent)
        if player.hangover_level > 50:
            penalties.append("🤢 All skills temporarily reduced due to hangover")
        
        return penalties
    
    def get_hangover_recovery_actions(self) -> List[str]:
        """Get list of hangover recovery actions"""
        return [
            "Drink lots of water",
            "Eat greasy breakfast",
            "Take paracetamol",
            "Hair of the dog",
            "Suffer in silence",
            "Apologize to neighbors"
        ]