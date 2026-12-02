"""
Equipment models for BeatMaker Tycoon
Features real-world music production gear with authentic pricing and specs
"""
from typing import Dict, List, Optional, Set
from datetime import datetime
from dataclasses import dataclass
from enum import Enum
from pydantic import BaseModel, Field

from .enums import EquipmentType, Genre, SkillType

class EquipmentCategory(Enum):
    """Equipment categories"""
    DRUM_MACHINE = "Drum Machines & Samplers"
    SYNTHESIZER = "Synthesizers"
    AUDIO_INTERFACE = "Audio Interfaces"
    STUDIO_MONITORS = "Studio Monitors"
    MIXING_CONSOLE = "Mixing Consoles"
    MIDI_CONTROLLER = "MIDI Controllers"
    HEADPHONES = "Headphones"
    MICROPHONE = "Microphones"
    ACOUSTIC_TREATMENT = "Acoustic Treatment"
    STUDIO_FURNITURE = "Studio Furniture"
    DAW = "Digital Audio Workstation"
    PLUGINS = "VST Plugins"

class EquipmentCondition(Enum):
    """Equipment condition states"""
    NEW = ("New", 1.0, 1.0)  # (name, price_multiplier, quality_multiplier)
    USED_EXCELLENT = ("Used - Excellent", 0.85, 0.95)
    USED_GOOD = ("Used - Good", 0.7, 0.9)
    USED_FAIR = ("Used - Fair", 0.55, 0.8)
    VINTAGE = ("Vintage", 1.5, 1.1)  # Vintage gear can be more expensive but higher quality

class EquipmentTier(Enum):
    """Equipment quality tiers"""
    BUDGET = ("Budget", 0, 1000)  # (name, min_price, max_price)
    PROSUMER = ("Prosumer", 1000, 3000)
    PROFESSIONAL = ("Professional", 3000, 10000)
    HIGH_END = ("High-End", 10000, 25000)
    LEGENDARY = ("Legendary", 25000, 100000)

@dataclass
class EquipmentStats:
    """Equipment statistics and bonuses"""
    # Production quality bonuses
    composition_bonus: int = 0
    mixing_bonus: int = 0
    mastering_bonus: int = 0
    sound_design_bonus: int = 0
    
    # Workflow bonuses
    creativity_bonus: int = 0
    efficiency_bonus: int = 0  # Reduces production time
    inspiration_bonus: int = 0  # Random quality boosts
    
    # Genre synergies (multipliers for specific genres)
    genre_bonuses: Dict[Genre, float] = Field(default_factory=dict)
    
    # Special effects
    vintage_character: bool = False  # Adds "vintage" sound character
    professional_quality: bool = False  # Unlocks pro-level productions
    requires_experience: int = 0  # Minimum skill level to use effectively

class EquipmentItem(BaseModel):
    """Individual piece of equipment - Enhanced version"""
    # Basic info
    name: str
    brand: str = ""
    category: EquipmentCategory = EquipmentCategory.DAW
    equipment_type: EquipmentType = EquipmentType.DAW  # Keep for backwards compatibility
    tier: EquipmentTier = EquipmentTier.BUDGET
    
    # Pricing
    base_price: int = Field(ge=0)
    price: int = Field(ge=0)  # Keep for backwards compatibility
    current_condition: EquipmentCondition = EquipmentCondition.NEW
    
    # Specifications  
    description: str
    real_world_info: str = ""  # Educational info about the actual equipment
    stats: EquipmentStats = Field(default_factory=EquipmentStats)
    quality_bonus: int = Field(ge=0, le=50, default=0)  # Keep for backwards compatibility
    
    # Requirements
    requires_equipment: List[str] = Field(default_factory=list)  # Other equipment needed
    unlocked_at_reputation: int = 0
    
    # Ownership info
    owned: bool = False
    purchase_date: Optional[datetime] = None
    purchase_price: Optional[int] = None
    
    # Special properties
    is_vintage: bool = False
    is_iconic: bool = False  # Famous pieces like TR-808, Minimoog
    
    def __init__(self, **data):
        super().__init__(**data)
        # Sync old and new price fields
        if 'base_price' not in data and 'price' in data:
            self.base_price = data['price']
        elif 'price' not in data and 'base_price' in data:
            self.price = data['base_price']
        
        # Create default stats from quality_bonus if not provided
        if not data.get('stats') and data.get('quality_bonus', 0) > 0:
            self.stats = EquipmentStats(
                composition_bonus=data['quality_bonus'] // 4,
                mixing_bonus=data['quality_bonus'] // 3,
                mastering_bonus=data['quality_bonus'] // 4,
                sound_design_bonus=data['quality_bonus'] // 5
            )
    
    def get_current_price(self) -> int:
        """Calculate current price based on condition"""
        base = self.base_price or self.price
        condition_multiplier = self.current_condition.value[1]
        return int(base * condition_multiplier)
    
    def get_effective_stats(self, player_skills: Dict[SkillType, int]) -> EquipmentStats:
        """Get equipment stats adjusted for player skill level"""
        stats = EquipmentStats(
            composition_bonus=self.stats.composition_bonus,
            mixing_bonus=self.stats.mixing_bonus,
            mastering_bonus=self.stats.mastering_bonus,
            sound_design_bonus=self.stats.sound_design_bonus,
            creativity_bonus=self.stats.creativity_bonus,
            efficiency_bonus=self.stats.efficiency_bonus,
            inspiration_bonus=self.stats.inspiration_bonus,
            genre_bonuses=self.stats.genre_bonuses.copy(),
            vintage_character=self.stats.vintage_character,
            professional_quality=self.stats.professional_quality
        )
        
        # Reduce effectiveness if player lacks experience
        if self.stats.requires_experience > 0:
            relevant_skill = max(
                player_skills.get(SkillType.MIXING, 0),
                player_skills.get(SkillType.MASTERING, 0),
                player_skills.get(SkillType.SOUND_DESIGN, 0)
            )
            
            if relevant_skill < self.stats.requires_experience:
                # Reduce bonuses if player isn't skilled enough
                skill_ratio = relevant_skill / self.stats.requires_experience
                stats.composition_bonus = int(stats.composition_bonus * skill_ratio)
                stats.mixing_bonus = int(stats.mixing_bonus * skill_ratio)
                stats.mastering_bonus = int(stats.mastering_bonus * skill_ratio)
                stats.sound_design_bonus = int(stats.sound_design_bonus * skill_ratio)
        
        return stats
    
class Equipment(BaseModel):
    """Player's equipment collection - Enhanced version"""
    # Legacy single-item fields (for backwards compatibility)
    daw: Optional[EquipmentItem] = None
    monitors: Optional[EquipmentItem] = None
    interface: Optional[EquipmentItem] = None
    acoustic_treatment: Optional[EquipmentItem] = None
    
    # Collection fields
    synthesizers: List[EquipmentItem] = Field(default_factory=list)
    controllers: List[EquipmentItem] = Field(default_factory=list)
    plugins: List[EquipmentItem] = Field(default_factory=list)
    
    # New comprehensive equipment collections
    drum_machines: List[EquipmentItem] = Field(default_factory=list)
    mixing_consoles: List[EquipmentItem] = Field(default_factory=list)
    headphones: List[EquipmentItem] = Field(default_factory=list)
    microphones: List[EquipmentItem] = Field(default_factory=list)
    studio_furniture: List[EquipmentItem] = Field(default_factory=list)
    
    # Studio setup info
    total_investment: int = 0
    setup_rating: int = 0  # Overall studio quality rating
    room_size: str = "Bedroom"  # Bedroom, Home Studio, Professional Studio
    acoustic_treatment_level: int = 0  # 0-100
    
    def add_equipment(self, item: EquipmentItem, purchase_price: Optional[int] = None) -> bool:
        """Add equipment to collection"""
        # Set ownership info
        item.owned = True
        item.purchase_date = datetime.now()
        item.purchase_price = purchase_price or item.get_current_price()
        
        # Add to appropriate collection based on category/type
        if item.category == EquipmentCategory.DAW or item.equipment_type == EquipmentType.DAW:
            self.daw = item
        elif item.category == EquipmentCategory.STUDIO_MONITORS or item.equipment_type == EquipmentType.MONITORS:
            self.monitors = item
        elif item.category == EquipmentCategory.AUDIO_INTERFACE or item.equipment_type == EquipmentType.INTERFACE:
            self.interface = item
        elif item.category == EquipmentCategory.SYNTHESIZER or item.equipment_type == EquipmentType.SYNTHESIZER:
            self.synthesizers.append(item)
        elif item.category == EquipmentCategory.MIDI_CONTROLLER or item.equipment_type == EquipmentType.CONTROLLER:
            self.controllers.append(item)
        elif item.category == EquipmentCategory.PLUGINS or item.equipment_type == EquipmentType.PLUGINS:
            self.plugins.append(item)
        elif item.category == EquipmentCategory.ACOUSTIC_TREATMENT or item.equipment_type == EquipmentType.ACOUSTIC_TREATMENT:
            self.acoustic_treatment = item
        elif item.category == EquipmentCategory.DRUM_MACHINE:
            self.drum_machines.append(item)
        elif item.category == EquipmentCategory.MIXING_CONSOLE:
            self.mixing_consoles.append(item)
        elif item.category == EquipmentCategory.HEADPHONES:
            self.headphones.append(item)
        elif item.category == EquipmentCategory.MICROPHONE:
            self.microphones.append(item)
        elif item.category == EquipmentCategory.STUDIO_FURNITURE:
            self.studio_furniture.append(item)
        else:
            return False
        
        # Update investment and rating
        self.total_investment += item.purchase_price or 0
        self._calculate_setup_rating()
        return True
    
    def remove_equipment(self, equipment_name: str) -> Optional[EquipmentItem]:
        """Remove and return equipment (for selling)"""
        # Check single items first
        if self.daw and self.daw.name == equipment_name:
            removed = self.daw
            self.daw = None
            removed.owned = False
            self._calculate_setup_rating()
            return removed
        
        if self.monitors and self.monitors.name == equipment_name:
            removed = self.monitors
            self.monitors = None
            removed.owned = False
            self._calculate_setup_rating()
            return removed
        
        if self.interface and self.interface.name == equipment_name:
            removed = self.interface
            self.interface = None
            removed.owned = False
            self._calculate_setup_rating()
            return removed
        
        if self.acoustic_treatment and self.acoustic_treatment.name == equipment_name:
            removed = self.acoustic_treatment
            self.acoustic_treatment = None
            removed.owned = False
            self._calculate_setup_rating()
            return removed
        
        # Check collections
        collections = [
            self.synthesizers, self.controllers, self.plugins, self.drum_machines,
            self.mixing_consoles, self.headphones, self.microphones, self.studio_furniture
        ]
        
        for collection in collections:
            for i, eq in enumerate(collection):
                if eq.name == equipment_name:
                    removed = collection.pop(i)
                    removed.owned = False
                    self._calculate_setup_rating()
                    return removed
        
        return None
    
    def get_all_equipment(self) -> List[EquipmentItem]:
        """Get all equipment as a single list"""
        equipment = []
        
        # Add single items
        if self.daw:
            equipment.append(self.daw)
        if self.monitors:
            equipment.append(self.monitors)
        if self.interface:
            equipment.append(self.interface)
        if self.acoustic_treatment:
            equipment.append(self.acoustic_treatment)
        
        # Add collections
        equipment.extend(self.synthesizers)
        equipment.extend(self.controllers)
        equipment.extend(self.plugins)
        equipment.extend(self.drum_machines)
        equipment.extend(self.mixing_consoles)
        equipment.extend(self.headphones)
        equipment.extend(self.microphones)
        equipment.extend(self.studio_furniture)
        
        return equipment
    
    def get_equipment_by_category(self, category: EquipmentCategory) -> List[EquipmentItem]:
        """Get all equipment in a specific category"""
        return [eq for eq in self.get_all_equipment() if eq.category == category]
    
    def get_total_quality_bonus(self) -> int:
        """Calculate total quality bonus from all equipment (legacy method)"""
        total = 0
        for item in self.get_all_equipment():
            total += item.quality_bonus
        return total
    
    def get_total_bonuses(self, genre: Genre, player_skills: Dict[SkillType, int]) -> EquipmentStats:
        """Calculate total bonuses from all equipment"""
        total_stats = EquipmentStats()
        
        for equipment in self.get_all_equipment():
            eq_stats = equipment.get_effective_stats(player_skills)
            
            # Apply genre bonuses
            genre_multiplier = eq_stats.genre_bonuses.get(genre, 1.0)
            
            total_stats.composition_bonus += int(eq_stats.composition_bonus * genre_multiplier)
            total_stats.mixing_bonus += int(eq_stats.mixing_bonus * genre_multiplier)
            total_stats.mastering_bonus += int(eq_stats.mastering_bonus * genre_multiplier)
            total_stats.sound_design_bonus += int(eq_stats.sound_design_bonus * genre_multiplier)
            total_stats.creativity_bonus += eq_stats.creativity_bonus
            total_stats.efficiency_bonus += eq_stats.efficiency_bonus
            total_stats.inspiration_bonus += eq_stats.inspiration_bonus
        
        return total_stats
    
    def has_basic_setup(self) -> bool:
        """Check if player has minimum equipment to produce"""
        return self.daw is not None
    
    def has_professional_setup(self) -> bool:
        """Check if studio has professional-level equipment"""
        return any(eq.stats.professional_quality for eq in self.get_all_equipment())
    
    def get_missing_essentials(self) -> List[str]:
        """Get list of essential equipment categories that are missing"""
        essentials = [
            EquipmentCategory.AUDIO_INTERFACE,
            EquipmentCategory.STUDIO_MONITORS,
            EquipmentCategory.HEADPHONES
        ]
        
        owned_categories = {eq.category for eq in self.get_all_equipment()}
        missing = [cat.value for cat in essentials if cat not in owned_categories]
        return missing
    
    def _calculate_setup_rating(self):
        """Calculate overall studio setup rating"""
        equipment = self.get_all_equipment()
        if not equipment:
            self.setup_rating = 0
            return
        
        # Base rating from equipment tiers
        tier_points = {
            EquipmentTier.BUDGET: 10,
            EquipmentTier.PROSUMER: 25,
            EquipmentTier.PROFESSIONAL: 50,
            EquipmentTier.HIGH_END: 80,
            EquipmentTier.LEGENDARY: 100
        }
        
        total_points = sum(tier_points.get(eq.tier, 0) for eq in equipment)
        
        # Bonus for having essential categories
        essential_bonus = 0
        owned_categories = {eq.category for eq in equipment}
        essentials = [EquipmentCategory.AUDIO_INTERFACE, EquipmentCategory.STUDIO_MONITORS, EquipmentCategory.HEADPHONES]
        
        for essential in essentials:
            if essential in owned_categories:
                essential_bonus += 20
        
        # Acoustic treatment bonus
        acoustic_bonus = self.acoustic_treatment_level * 0.5
        
        self.setup_rating = min(100, int((total_points + essential_bonus + acoustic_bonus) / len(equipment)))

# Default equipment catalog - Updated for compatibility
DEFAULT_EQUIPMENT = [
    # DAWs
    EquipmentItem(
        name="Free DAW (Reaper Trial)",
        brand="Cockos",
        category=EquipmentCategory.DAW,
        equipment_type=EquipmentType.DAW,
        tier=EquipmentTier.BUDGET,
        base_price=0,
        price=0,
        quality_bonus=0,
        description="60-day trial of Reaper. It works, barely.",
        real_world_info="Reaper is actually a full-featured DAW with a generous trial period."
    ),
    EquipmentItem(
        name="FL Studio Fruity Edition",
        brand="Image-Line",
        category=EquipmentCategory.DAW,
        equipment_type=EquipmentType.DAW,
        tier=EquipmentTier.BUDGET,
        base_price=99,
        price=99,
        quality_bonus=5,
        description="Entry-level DAW, popular with bedroom producers",
        real_world_info="Lifetime free updates and great for electronic music production."
    ),
    EquipmentItem(
        name="Ableton Live Standard",
        brand="Ableton",
        category=EquipmentCategory.DAW,
        equipment_type=EquipmentType.DAW,
        tier=EquipmentTier.PROSUMER,
        base_price=449,
        price=449,
        quality_bonus=15,
        description="Industry standard for electronic music production",
        real_world_info="The go-to DAW for electronic music and live performance."
    ),
    EquipmentItem(
        name="Ableton Live Suite",
        brand="Ableton",
        category=EquipmentCategory.DAW,
        equipment_type=EquipmentType.DAW,
        tier=EquipmentTier.PROFESSIONAL,
        base_price=749,
        price=749,
        quality_bonus=25,
        description="Full suite with all instruments and effects",
        real_world_info="Complete package with Wavetable, Operator, and massive sample library."
    ),
    
    # Monitors
    EquipmentItem(
        name="Laptop Speakers",
        brand="Generic",
        category=EquipmentCategory.STUDIO_MONITORS,
        equipment_type=EquipmentType.MONITORS,
        tier=EquipmentTier.BUDGET,
        base_price=0,
        price=0,
        quality_bonus=0,
        description="Your laptop's built-in speakers. Terrible for mixing.",
        real_world_info="Built-in laptop speakers have poor frequency response and no bass extension."
    ),
    EquipmentItem(
        name="PreSonus Eris E3.5",
        brand="PreSonus",
        category=EquipmentCategory.STUDIO_MONITORS,
        equipment_type=EquipmentType.MONITORS,
        tier=EquipmentTier.BUDGET,
        base_price=99,
        price=99,
        quality_bonus=5,
        description="Entry-level studio monitors",
        real_world_info="3.5\" active monitors for desktop setups. Basic but honest sound."
    ),
    EquipmentItem(
        name="KRK Rokit 5",
        brand="KRK",
        category=EquipmentCategory.STUDIO_MONITORS,
        equipment_type=EquipmentType.MONITORS,
        tier=EquipmentTier.PROSUMER,
        base_price=299,
        price=299,
        quality_bonus=10,
        description="The classic yellow cone monitors",
        real_world_info="5\" bi-amp powered monitors. The yellow cone monitors trusted by bedroom producers worldwide."
    ),
    EquipmentItem(
        name="Adam Audio A7X",
        brand="Adam Audio",
        category=EquipmentCategory.STUDIO_MONITORS,
        equipment_type=EquipmentType.MONITORS,
        tier=EquipmentTier.PROFESSIONAL,
        base_price=1499,
        price=1499,
        quality_bonus=20,
        description="Professional studio monitors",
        real_world_info="7\" woofer with X-ART ribbon tweeter. German engineering with exceptional detail."
    ),
    
    # Audio Interfaces
    EquipmentItem(
        name="Built-in Soundcard",
        brand="Generic",
        category=EquipmentCategory.AUDIO_INTERFACE,
        equipment_type=EquipmentType.INTERFACE,
        tier=EquipmentTier.BUDGET,
        base_price=0,
        price=0,
        quality_bonus=0,
        description="Your computer's built-in audio. Latency city.",
        real_world_info="Built-in audio has high latency and poor quality converters."
    ),
    EquipmentItem(
        name="Behringer U-Phoria UM2",
        brand="Behringer",
        category=EquipmentCategory.AUDIO_INTERFACE,
        equipment_type=EquipmentType.INTERFACE,
        tier=EquipmentTier.BUDGET,
        base_price=49,
        price=49,
        quality_bonus=3,
        description="Ultra-budget interface that sometimes works",
        real_world_info="USB interface with basic MIDAS preamps. Basic but functional."
    ),
    EquipmentItem(
        name="Focusrite Scarlett 2i2",
        brand="Focusrite",
        category=EquipmentCategory.AUDIO_INTERFACE,
        equipment_type=EquipmentType.INTERFACE,
        tier=EquipmentTier.PROSUMER,
        base_price=169,
        price=169,
        quality_bonus=8,
        description="The go-to starter interface",
        real_world_info="USB interface with 2 inputs, 2 outputs. The world's best-selling audio interface."
    ),
    EquipmentItem(
        name="Universal Audio Apollo Twin",
        brand="Universal Audio",
        category=EquipmentCategory.AUDIO_INTERFACE,
        equipment_type=EquipmentType.INTERFACE,
        tier=EquipmentTier.PROFESSIONAL,
        base_price=899,
        price=899,
        quality_bonus=15,
        description="Professional interface with DSP processing",
        real_world_info="Thunderbolt interface with Unison preamps and real-time UAD plugins."
    ),
]