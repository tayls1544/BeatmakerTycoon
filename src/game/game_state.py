"""
Core game state management for BeatMaker Tycoon
"""
from typing import List, Optional, Dict
from datetime import datetime, timedelta
from pydantic import BaseModel, Field

from ..models import (
    Player, Equipment, Portfolio, Genre,
    Label, LabelSubmission, NPC,
    MAJOR_LABELS, UNDERGROUND_LABELS, DEFAULT_NPCS,
    DEFAULT_EQUIPMENT, EquipmentItem,
    SignedContract
)
from ..models.equipment import EquipmentCategory, EquipmentTier, EquipmentStats, EquipmentCondition

def create_comprehensive_equipment_catalog() -> List[EquipmentItem]:
    """Create the comprehensive equipment catalog"""
    catalog = DEFAULT_EQUIPMENT.copy()  # Start with basic equipment
    
    # Add professional drum machines
    catalog.extend([
        EquipmentItem(
            name="Roland TR-808",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.LEGENDARY,
            base_price=10000,
            price=10000,
            description="The legendary 808. The sound that defined hip-hop, trap, and modern electronic music.",
            real_world_info="Released 1980-1983. Only ~12,000 made. The booming bass and crisp snare that shaped music history.",
            stats=EquipmentStats(
                composition_bonus=15,
                sound_design_bonus=25,
                creativity_bonus=20,
                inspiration_bonus=15,
                vintage_character=True,
                genre_bonuses={
                    Genre.FUTURE_BASS: 1.5,
                    Genre.DUBSTEP: 1.3,
                    Genre.HOUSE: 1.2
                }
            ),
            is_vintage=True,
            is_iconic=True,
            unlocked_at_reputation=1000,
            quality_bonus=30
        ),
        
        EquipmentItem(
            name="Roland TR-909",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.LEGENDARY,
            base_price=8000,
            price=8000,
            description="The aggressive 909. Punchy kicks and sizzling hi-hats that defined techno and house.",
            real_world_info="Released 1983-1984. Only ~10,000 made. First Roland with MIDI and sampling capabilities.",
            stats=EquipmentStats(
                composition_bonus=12,
                sound_design_bonus=20,
                creativity_bonus=15,
                inspiration_bonus=12,
                vintage_character=True,
                genre_bonuses={
                    Genre.TECHNO: 1.5,
                    Genre.HOUSE: 1.4,
                    Genre.TECH_HOUSE: 1.4
                }
            ),
            is_vintage=True,
            is_iconic=True,
            unlocked_at_reputation=800,
            quality_bonus=25
        ),
        
        EquipmentItem(
            name="Roland TR-8S",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=699,
            price=699,
            description="Modern interpretation with authentic 808, 909, and more. Sample import capability.",
            real_world_info="Current production. ACB (Analog Circuit Behavior) modeling of classic Roland machines.",
            stats=EquipmentStats(
                composition_bonus=10,
                mixing_bonus=8,
                sound_design_bonus=15,
                creativity_bonus=12,
                professional_quality=True
            ),
            unlocked_at_reputation=200,
            quality_bonus=18
        ),
        
        # Professional Synthesizers
        EquipmentItem(
            name="Moog Minimoog Model D",
            brand="Moog",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.HIGH_END,
            base_price=4000,
            price=4000,
            description="The most famous synthesizer in history. Legendary bass and lead sounds.",
            real_world_info="2022 reissue of the 1970 classic. Hand-built in Asheville, NC.",
            stats=EquipmentStats(
                composition_bonus=20,
                sound_design_bonus=25,
                creativity_bonus=25,
                inspiration_bonus=20,
                professional_quality=True,
                vintage_character=True,
                requires_experience=40,
                genre_bonuses={
                    Genre.HOUSE: 1.3,
                    Genre.TECHNO: 1.4,
                    Genre.PROGRESSIVE_HOUSE: 1.3
                }
            ),
            is_iconic=True,
            unlocked_at_reputation=800,
            quality_bonus=35
        ),
        
        # Professional Monitors
        EquipmentItem(
            name="Yamaha HS8",
            brand="Yamaha",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=349,
            price=349,
            description="8\" Yamaha accuracy with extended low-end. Professional monitoring.",
            real_world_info="8\" woofer with 38Hz-30kHz response. Trusted in professional studios.",
            stats=EquipmentStats(
                mixing_bonus=15,
                mastering_bonus=12,
                professional_quality=True
            ),
            unlocked_at_reputation=200,
            quality_bonus=22
        ),
        
        EquipmentItem(
            name="KRK Rokit 8 G4",
            brand="KRK",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.PROSUMER,
            base_price=229,
            price=229,
            description="8\" KRKs with serious low-end extension. Feel that bass response.",
            real_world_info="8\" woofer extends low frequency response down to 35Hz.",
            stats=EquipmentStats(
                mixing_bonus=12,
                mastering_bonus=8,
                genre_bonuses={
                    Genre.DUBSTEP: 1.2,
                    Genre.DRUM_AND_BASS: 1.2,
                    Genre.FUTURE_BASS: 1.1
                }
            ),
            unlocked_at_reputation=100,
            quality_bonus=15
        ),
        
        # Professional Headphones
        EquipmentItem(
            name="Sennheiser HD600",
            brand="Sennheiser",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=399,
            price=399,
            description="The neutral reference standard. Legendary accuracy for critical listening.",
            real_world_info="Open-back design with legendary HD580/600 driver. Studio reference since 1997.",
            stats=EquipmentStats(
                mixing_bonus=15,
                mastering_bonus=18,
                professional_quality=True,
                requires_experience=20
            ),
            unlocked_at_reputation=250,
            quality_bonus=25
        ),
        
        # Professional Audio Interfaces
        EquipmentItem(
            name="Universal Audio Apollo Twin X Duo",
            brand="Universal Audio",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=1199,
            price=1199,
            description="Professional interface with UAD DSP processing. Industry standard quality.",
            real_world_info="Thunderbolt 3 interface with Unison preamps and real-time UAD plugins.",
            stats=EquipmentStats(
                mixing_bonus=15,
                mastering_bonus=12,
                sound_design_bonus=8,
                professional_quality=True,
                requires_experience=20
            ),
            unlocked_at_reputation=300,
            quality_bonus=28
        ),
        
        # MIDI Controllers
        EquipmentItem(
            name="Ableton Push 3",
            brand="Ableton",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.HIGH_END,
            base_price=799,
            price=799,
            description="Standalone groovebox and Ableton controller. The ultimate Live integration.",
            real_world_info="Can operate standalone or with Live. 64 velocity-sensitive pads with aftertouch.",
            stats=EquipmentStats(
                composition_bonus=18,
                creativity_bonus=20,
                efficiency_bonus=15,
                professional_quality=True,
                requires_experience=25,
                genre_bonuses={
                    Genre.HOUSE: 1.2,
                    Genre.TECHNO: 1.2,
                    Genre.FUTURE_BASS: 1.1
                }
            ),
            requires_equipment=["Ableton Live"],
            unlocked_at_reputation=400,
            quality_bonus=20
        ),
        
        # Acoustic Treatment
        EquipmentItem(
            name="Auralex Studiofoam Panels (24-pack)",
            brand="Auralex",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentItem.__fields__['equipment_type'].default,
            tier=EquipmentTier.BUDGET,
            base_price=199,
            price=199,
            description="Classic pyramid foam panels. The bedroom producer's first acoustic treatment.",
            real_world_info="2\" thick wedge foam panels. Basic absorption for mid and high frequencies.",
            stats=EquipmentStats(
                mixing_bonus=5,
                mastering_bonus=3,
                creativity_bonus=3
            ),
            unlocked_at_reputation=0,
            quality_bonus=8
        )
    ])
    
    return catalog

class GameDate(BaseModel):
    """In-game date tracking"""
    year: int = Field(default=2024)
    month: int = Field(default=1, ge=1, le=12)
    
    def advance_month(self):
        """Move to next month"""
        self.month += 1
        if self.month > 12:
            self.month = 1
            self.year += 1
    
    def get_month_name(self) -> str:
        """Get month name"""
        months = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]
        return months[self.month - 1]
    
    def get_display_date(self) -> str:
        """Get formatted date string"""
        return f"{self.get_month_name()} {self.year}"
    
    def is_festival_season(self) -> bool:
        """Check if it's festival season (June-September)"""
        return 6 <= self.month <= 9
    
    def is_conference_month(self) -> bool:
        """Check for major conferences (March=WMC, October=ADE)"""
        return self.month in [3, 10]

class GameStats(BaseModel):
    """Track game statistics"""
    months_played: int = Field(default=0, ge=0)
    total_money_earned: int = Field(default=0, ge=0)
    total_money_spent: int = Field(default=0, ge=0)
    demos_submitted: int = Field(default=0, ge=0)
    demos_accepted: int = Field(default=0, ge=0)
    best_track_quality: int = Field(default=0, ge=0)
    festival_slots_played: int = Field(default=0, ge=0)

class GameState(BaseModel):
    """Main game state container"""
    # Core components
    player: Player = Field(default_factory=Player)
    equipment: Equipment = Field(default_factory=Equipment)
    portfolio: Portfolio = Field(default_factory=Portfolio)
    
    # Game time
    current_date: GameDate = Field(default_factory=GameDate)
    
    # Labels and submissions
    available_labels: List[Label] = Field(default_factory=list)
    active_submissions: List[LabelSubmission] = Field(default_factory=list)
    
    # Contracts
    active_contracts: List[SignedContract] = Field(default_factory=list)
    
    # NPCs
    npcs: List[NPC] = Field(default_factory=list)
    
    # Equipment catalog
    equipment_catalog: List[EquipmentItem] = Field(default_factory=list)
    
    # Game statistics
    stats: GameStats = Field(default_factory=GameStats)
    
    # Game settings
    difficulty: str = Field(default="normal")  # easy, normal, hard
    tutorial_completed: bool = Field(default=False)
    
    def initialize_new_game(self, player_name: str, genre: Genre):
        """Set up a new game"""
        # Set player details
        self.player.name = player_name
        self.player.genre = genre
        
        # Give player free DAW to start
        free_daw = next(e for e in DEFAULT_EQUIPMENT if e.name == "Free DAW (Reaper Trial)")
        self.equipment.daw = free_daw
        
        # Initialize catalogs
        self.equipment_catalog = create_comprehensive_equipment_catalog()
        self.available_labels = UNDERGROUND_LABELS + MAJOR_LABELS
        self.npcs = [npc.model_copy(deep=True) for npc in DEFAULT_NPCS]
        
        # Set initial date
        self.current_date = GameDate(year=2024, month=1)
    
    def advance_month(self):
        """Progress to next month"""
        self.current_date.advance_month()
        self.stats.months_played += 1
        
        # Apply monthly costs
        monthly_costs = self.player.get_monthly_costs()
        self.player.money -= monthly_costs
        self.stats.total_money_spent += monthly_costs
        
        # Restore some energy
        self.player.rest(30)
        
        # Check label responses
        self._process_label_responses()
    
    def _process_label_responses(self):
        """Process pending label submissions"""
        current_date_str = f"{self.current_date.year}-{self.current_date.month:02d}"
        
        for submission in self.active_submissions:
            if submission.status == "pending" and submission.response_due_date <= current_date_str:
                # Generate response (simplified for now)
                submission.status = "responded"
                # TODO: Implement full response logic
    
    def can_afford_action(self, cost: int) -> bool:
        """Check if player can afford an action"""
        return self.player.money >= cost
    
    def has_energy_for_action(self, energy_cost: int) -> bool:
        """Check if player has energy for action"""
        return self.player.energy >= energy_cost
    
    def get_available_labels_for_submission(self) -> List[Label]:
        """Get labels player can submit to"""
        return [
            label for label in self.available_labels
            if label.can_submit_to(self.player.reputation)
            and self.player.genre in label.genres
        ]
    
    def get_affordable_equipment(self) -> List[EquipmentItem]:
        """Get equipment player can afford"""
        return [
            item for item in self.equipment_catalog
            if self.player.can_afford(item.price)
        ]
    
    def purchase_equipment(self, item: EquipmentItem) -> bool:
        """Try to purchase equipment"""
        if self.player.spend_money(item.price):
            self.equipment.add_equipment(item)
            self.stats.total_money_spent += item.price
            return True
        return False
    
    def get_total_quality_bonus(self) -> int:
        """Get total equipment quality bonus"""
        return self.equipment.get_total_quality_bonus()
    
    def is_game_over(self) -> bool:
        """Check if game over conditions are met"""
        # Game over if player is broke and can't pay rent
        if self.player.money < 0 and self.player.money < -500:
            return True
        return False
    
    def has_won(self) -> bool:
        """Check if player has achieved victory"""
        # Victory conditions
        victory_conditions = [
            self.player.reputation >= 5000,  # International star status
            self.stats.festival_slots_played >= 5,  # Played major festivals
            any(sub.label_name in ["Defected Records", "Drumcode", "Anjunabeats"] 
                and sub.status == "accepted" 
                for sub in self.active_submissions)  # Signed to major label
        ]
        
        return all(victory_conditions)