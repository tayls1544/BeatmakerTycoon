"""
Interactive music production system for BeatMaker Tycoon
Makes track creation engaging and educational
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import random

from ..models import Track, Genre, Player
from ..models.enums import SkillType

class MusicKey(Enum):
    """Musical keys"""
    C_MAJOR = ("C Major", "Happy, pure, simple")
    C_MINOR = ("C Minor", "Sad, serious, dramatic")
    D_MAJOR = ("D Major", "Triumphant, victorious")
    D_MINOR = ("D Minor", "Melancholic, serious")
    E_MAJOR = ("E Major", "Bright, joyful")
    E_MINOR = ("E Minor", "Sad, pensive")
    F_MAJOR = ("F Major", "Pastoral, calm")
    F_MINOR = ("F Minor", "Dark, passionate")
    G_MAJOR = ("G Major", "Bright, rustic")
    G_MINOR = ("G Minor", "Serious, magnificent")
    A_MAJOR = ("A Major", "Cheerful, confident")
    A_MINOR = ("A Minor", "Sad, tender")
    B_MAJOR = ("B Major", "Bright, harsh")
    B_MINOR = ("B Minor", "Dark, pensive")

class TrackStyle(Enum):
    """Track style/mood"""
    DARK = ("Dark", "Moody, underground, minimal")
    UPLIFTING = ("Uplifting", "Happy, energetic, positive")
    AGGRESSIVE = ("Aggressive", "Hard-hitting, intense")
    CHILL = ("Chill", "Relaxed, smooth, laid-back")
    EMOTIONAL = ("Emotional", "Melodic, touching, deep")
    GROOVY = ("Groovy", "Funky, danceable, rhythmic")
    EXPERIMENTAL = ("Experimental", "Weird, unique, boundary-pushing")

class DrumPattern(Enum):
    """Drum pattern styles"""
    FOUR_FLOOR = ("Four on Floor", "Classic kick on every beat")
    BREAKBEAT = ("Breakbeat", "Syncopated, complex rhythms")
    TRAP = ("Trap Hats", "Rolling hi-hats, sparse kicks")
    GARAGE = ("2-Step Garage", "Shuffled, syncopated")
    MINIMAL = ("Minimal", "Sparse, focused on groove")
    TRIBAL = ("Tribal", "Percussion-heavy, organic")

class BassType(Enum):
    """Bass sound types"""
    SUB = ("Sub Bass", "Deep, clean low frequencies")
    REESE = ("Reese Bass", "Detuned, wide, aggressive")
    ACID = ("303 Acid", "Squelchy, resonant, classic")
    WOBBLE = ("Wobble Bass", "LFO-modulated, dubstep-style")
    PLUCK = ("Plucked Bass", "Short, punchy, rhythmic")
    ANALOG = ("Analog Bass", "Warm, vintage synthesizer")

@dataclass
class ProductionChoices:
    """Player's choices for track production"""
    key: MusicKey
    tempo: int
    style: TrackStyle
    drum_pattern: DrumPattern
    bass_type: BassType
    include_vocals: bool
    arrangement_type: str  # "radio", "extended", "tool"
    production_time: int  # hours spent

@dataclass
class ProductionFeedback:
    """Detailed feedback on production choices"""
    technical_feedback: List[str]
    creative_feedback: List[str]
    market_feedback: List[str]
    quality_modifiers: Dict[str, int]
    total_quality: int

class InteractiveProductionSystem:
    """System for interactive track production"""
    
    def __init__(self):
        # Genre-appropriate tempo ranges
        self.genre_tempos = {
            Genre.HOUSE: (120, 128),
            Genre.TECH_HOUSE: (124, 130),
            Genre.TECHNO: (125, 140),
            Genre.TRANCE: (128, 145),
            Genre.PROGRESSIVE_HOUSE: (120, 126),
            Genre.DUBSTEP: (135, 145),
            Genre.FUTURE_BASS: (140, 175),
            Genre.DRUM_AND_BASS: (160, 180)
        }
        
        # Genre style preferences
        self.genre_style_affinity = {
            Genre.HOUSE: [TrackStyle.UPLIFTING, TrackStyle.GROOVY, TrackStyle.EMOTIONAL],
            Genre.TECH_HOUSE: [TrackStyle.GROOVY, TrackStyle.DARK, TrackStyle.AGGRESSIVE],
            Genre.TECHNO: [TrackStyle.DARK, TrackStyle.AGGRESSIVE, TrackStyle.EXPERIMENTAL],
            Genre.TRANCE: [TrackStyle.UPLIFTING, TrackStyle.EMOTIONAL, TrackStyle.AGGRESSIVE],
            Genre.PROGRESSIVE_HOUSE: [TrackStyle.EMOTIONAL, TrackStyle.CHILL, TrackStyle.UPLIFTING],
            Genre.DUBSTEP: [TrackStyle.AGGRESSIVE, TrackStyle.DARK, TrackStyle.EXPERIMENTAL],
            Genre.FUTURE_BASS: [TrackStyle.EMOTIONAL, TrackStyle.UPLIFTING, TrackStyle.EXPERIMENTAL],
            Genre.DRUM_AND_BASS: [TrackStyle.AGGRESSIVE, TrackStyle.DARK, TrackStyle.GROOVY]
        }
    
    def get_tempo_range(self, genre: Genre) -> Tuple[int, int]:
        """Get appropriate tempo range for genre"""
        return self.genre_tempos.get(genre, (120, 130))
    
    def get_recommended_styles(self, genre: Genre) -> List[TrackStyle]:
        """Get recommended styles for genre"""
        return self.genre_style_affinity.get(genre, list(TrackStyle))
    
    def evaluate_choices(self, choices: ProductionChoices, player: Player) -> ProductionFeedback:
        """Evaluate production choices and calculate quality"""
        quality_modifiers = {}
        technical_feedback = []
        creative_feedback = []
        market_feedback = []
        
        # Base quality from skills
        base_quality = (
            player.skills.composition * 0.3 +
            player.skills.mixing * 0.25 +
            player.skills.mastering * 0.15 +
            player.skills.sound_design * 0.2
        )
        
        # Evaluate tempo choice
        tempo_range = self.get_tempo_range(player.genre)
        if tempo_range[0] <= choices.tempo <= tempo_range[1]:
            quality_modifiers["tempo"] = 5
            technical_feedback.append(f"✓ Perfect tempo for {player.genre.value}")
        else:
            quality_modifiers["tempo"] = -10
            technical_feedback.append(f"✗ Unusual tempo for {player.genre.value}")
        
        # Evaluate style choice
        recommended_styles = self.get_recommended_styles(player.genre)
        if choices.style in recommended_styles:
            quality_modifiers["style"] = 10
            creative_feedback.append(f"✓ {choices.style.value[0]} works great for {player.genre.value}")
        else:
            quality_modifiers["style"] = -5
            creative_feedback.append(f"⚠ {choices.style.value[0]} is unconventional for {player.genre.value}")
        
        # Evaluate drum pattern
        if player.genre in [Genre.HOUSE, Genre.TECH_HOUSE, Genre.TECHNO]:
            if choices.drum_pattern == DrumPattern.FOUR_FLOOR:
                quality_modifiers["drums"] = 5
                technical_feedback.append("✓ Classic four-on-floor pattern")
            elif choices.drum_pattern == DrumPattern.MINIMAL:
                quality_modifiers["drums"] = 3
                technical_feedback.append("✓ Minimal drums work well")
            else:
                quality_modifiers["drums"] = -3
                technical_feedback.append("⚠ Unusual drum pattern choice")
        
        # Evaluate bass choice
        bass_genre_match = {
            BassType.SUB: [Genre.DUBSTEP, Genre.FUTURE_BASS, Genre.DRUM_AND_BASS],
            BassType.ACID: [Genre.TECHNO, Genre.TECH_HOUSE],
            BassType.REESE: [Genre.DRUM_AND_BASS, Genre.DUBSTEP],
            BassType.WOBBLE: [Genre.DUBSTEP],
            BassType.PLUCK: [Genre.HOUSE, Genre.PROGRESSIVE_HOUSE],
            BassType.ANALOG: [Genre.TECHNO, Genre.HOUSE]
        }
        
        for bass_type, genres in bass_genre_match.items():
            if choices.bass_type == bass_type and player.genre in genres:
                quality_modifiers["bass"] = 5
                technical_feedback.append(f"✓ {bass_type.value[0]} is perfect for this genre")
                break
        else:
            quality_modifiers["bass"] = 0
            technical_feedback.append(f"• {choices.bass_type.value[0]} is an interesting choice")
        
        # Evaluate vocals
        if choices.include_vocals:
            if player.genre in [Genre.HOUSE, Genre.PROGRESSIVE_HOUSE, Genre.FUTURE_BASS]:
                quality_modifiers["vocals"] = 5
                creative_feedback.append("✓ Vocals add commercial appeal")
            else:
                quality_modifiers["vocals"] = -2
                creative_feedback.append("⚠ Vocals might not fit the underground vibe")
        
        # Evaluate arrangement
        if choices.arrangement_type == "radio":
            market_feedback.append("✓ Radio-friendly length (3-4 minutes)")
            quality_modifiers["arrangement"] = 3
        elif choices.arrangement_type == "extended":
            market_feedback.append("✓ DJ-friendly extended mix (6-8 minutes)")
            quality_modifiers["arrangement"] = 5
        else:  # tool
            market_feedback.append("• Tool version for DJs to mix")
            quality_modifiers["arrangement"] = 2
        
        # Production time bonus
        if choices.production_time >= 8:
            quality_modifiers["time"] = 5
            technical_feedback.append("✓ Solid production time invested")
        elif choices.production_time >= 4:
            quality_modifiers["time"] = 2
            technical_feedback.append("• Decent production time")
        else:
            quality_modifiers["time"] = -5
            technical_feedback.append("✗ Rushed production")
        
        # Calculate total quality
        total_quality = base_quality + sum(quality_modifiers.values())
        total_quality = max(10, min(100, int(total_quality)))
        
        # Add some randomness
        total_quality += random.randint(-5, 5)
        
        return ProductionFeedback(
            technical_feedback=technical_feedback,
            creative_feedback=creative_feedback,
            market_feedback=market_feedback,
            quality_modifiers=quality_modifiers,
            total_quality=total_quality
        )
    
    def generate_track_name(self, choices: ProductionChoices, genre: Genre) -> str:
        """Generate a track name based on choices"""
        # Key-based words
        key_words = {
            "Major": ["Sunrise", "Light", "Dream", "Hope", "Joy"],
            "Minor": ["Shadow", "Night", "Deep", "Dark", "Soul"]
        }
        
        # Style-based words
        style_words = {
            TrackStyle.DARK: ["Void", "Abyss", "Underground", "Ritual"],
            TrackStyle.UPLIFTING: ["Euphoria", "Rising", "Heaven", "Bliss"],
            TrackStyle.AGGRESSIVE: ["Pressure", "Force", "Impact", "Power"],
            TrackStyle.CHILL: ["Flow", "Drift", "Breeze", "Calm"],
            TrackStyle.EMOTIONAL: ["Feelings", "Journey", "Story", "Heart"],
            TrackStyle.GROOVY: ["Groove", "Funk", "Move", "Rhythm"],
            TrackStyle.EXPERIMENTAL: ["Experiment", "Future", "Unknown", "Beyond"]
        }
        
        # Pick words based on choices
        key_type = "Major" if "Major" in choices.key.value[0] else "Minor"
        first_word = random.choice(key_words[key_type])
        second_word = random.choice(style_words.get(choices.style, ["Vibes"]))
        
        # Sometimes add tempo reference
        if random.random() < 0.3:
            return f"{first_word} {second_word} ({choices.tempo} BPM)"
        else:
            return f"{first_word} {second_word}"
    
    def create_track_from_choices(self, choices: ProductionChoices, player: Player, feedback: ProductionFeedback) -> Track:
        """Create a track based on production choices"""
        track = Track(
            title=self.generate_track_name(choices, player.genre),
            genre=player.genre,
            quality=feedback.total_quality,
            production_time=choices.production_time,
            composition_quality=min(100, player.skills.composition + feedback.quality_modifiers.get("style", 0)),
            mix_quality=min(100, player.skills.mixing + feedback.quality_modifiers.get("tempo", 0)),
            master_quality=min(100, player.skills.mastering + feedback.quality_modifiers.get("time", 0)),
            originality=random.randint(40, 90) + (10 if choices.style == TrackStyle.EXPERIMENTAL else 0)
        )
        
        # Add metadata about choices
        track.metadata = {
            "key": choices.key.value[0],
            "tempo": choices.tempo,
            "style": choices.style.value[0],
            "drum_pattern": choices.drum_pattern.value[0],
            "bass_type": choices.bass_type.value[0],
            "has_vocals": choices.include_vocals,
            "arrangement": choices.arrangement_type
        }
        
        return track