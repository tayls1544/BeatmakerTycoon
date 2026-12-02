"""
Enumerations for BeatMaker Tycoon
"""
from enum import Enum, auto

class Genre(Enum):
    """Electronic music genres available in the game"""
    HOUSE = "House Music"
    TECH_HOUSE = "Tech House"
    TECHNO = "Techno"
    TRANCE = "Trance"
    PROGRESSIVE_HOUSE = "Progressive House"
    DUBSTEP = "Dubstep/Bass Music"
    FUTURE_BASS = "Future Bass/Melodic Dubstep"
    DRUM_AND_BASS = "Drum & Bass"

class LabelTier(Enum):
    """Record label tiers"""
    INDEPENDENT = 1  # 0-500 reputation
    EMERGING = 2     # 500-1500 reputation
    ESTABLISHED = 3  # 1500-3000 reputation
    MAJOR_INDIE = 4  # 3000-5000 reputation
    INDUSTRY_GIANT = 5  # 5000+ reputation

class VenueType(Enum):
    """Performance venue types"""
    HOUSE_PARTY = "House Party"
    LOCAL_BAR = "Local Bar/Club"
    UNDERGROUND = "Underground Venue"
    ESTABLISHED_CLUB = "Established Club"
    FESTIVAL = "Festival"

class SkillType(Enum):
    """Types of skills player can develop"""
    COMPOSITION = "Composition"
    MIXING = "Mixing"
    MASTERING = "Mastering"
    SOUND_DESIGN = "Sound Design"
    NETWORKING = "Networking"
    MARKETING = "Marketing"
    BUSINESS = "Business"

class EquipmentType(Enum):
    """Types of equipment available"""
    DAW = "Digital Audio Workstation"
    MONITORS = "Studio Monitors"
    INTERFACE = "Audio Interface"
    SYNTHESIZER = "Synthesizer"
    CONTROLLER = "MIDI Controller"
    PLUGINS = "VST Plugins"
    ACOUSTIC_TREATMENT = "Acoustic Treatment"

class StudioType(Enum):
    """Types of studio spaces"""
    BEDROOM = "Parents' Bedroom"
    GARAGE = "Parents' Garage"
    HOME_STUDIO = "Home Studio"
    SHARED_STUDIO = "Shared Studio Space"
    PROFESSIONAL = "Professional Studio"

class DemoResponse(Enum):
    """Types of demo submission responses"""
    IMMEDIATE_REJECT = "Immediate Rejection"
    STANDARD_REJECT = "Standard Rejection"
    FEEDBACK_REJECT = "Feedback Rejection"
    MAYBE_HOLD = "Maybe/Hold"
    CONDITIONAL_ACCEPT = "Conditional Accept"
    IMMEDIATE_ACCEPT = "Immediate Accept"