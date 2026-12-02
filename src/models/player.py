"""
Player character model for BeatMaker Tycoon
"""
from typing import Dict, Optional
from pydantic import BaseModel, Field
from .enums import Genre, SkillType, StudioType

class Skills(BaseModel):
    """Player's skill levels"""
    composition: int = Field(default=10, ge=0, le=100)
    mixing: int = Field(default=10, ge=0, le=100)
    mastering: int = Field(default=5, ge=0, le=100)
    sound_design: int = Field(default=10, ge=0, le=100)
    networking: int = Field(default=15, ge=0, le=100)
    marketing: int = Field(default=10, ge=0, le=100)
    business: int = Field(default=5, ge=0, le=100)
    
    def get_skill(self, skill_type: SkillType) -> int:
        """Get skill value by type"""
        skill_map = {
            SkillType.COMPOSITION: self.composition,
            SkillType.MIXING: self.mixing,
            SkillType.MASTERING: self.mastering,
            SkillType.SOUND_DESIGN: self.sound_design,
            SkillType.NETWORKING: self.networking,
            SkillType.MARKETING: self.marketing,
            SkillType.BUSINESS: self.business
        }
        return skill_map.get(skill_type, 0)
    
    def improve_skill(self, skill_type: SkillType, amount: int):
        """Improve a skill by given amount"""
        current = self.get_skill(skill_type)
        new_value = min(100, current + amount)
        
        if skill_type == SkillType.COMPOSITION:
            self.composition = new_value
        elif skill_type == SkillType.MIXING:
            self.mixing = new_value
        elif skill_type == SkillType.MASTERING:
            self.mastering = new_value
        elif skill_type == SkillType.SOUND_DESIGN:
            self.sound_design = new_value
        elif skill_type == SkillType.NETWORKING:
            self.networking = new_value
        elif skill_type == SkillType.MARKETING:
            self.marketing = new_value
        elif skill_type == SkillType.BUSINESS:
            self.business = new_value

class Player(BaseModel):
    """Main player character"""
    name: str = Field(default="Aspiring Producer")
    producer_alias: str = Field(default="Unknown Producer")
    genre: Optional[Genre] = None
    
    # Resources
    money: int = Field(default=2000, ge=0)
    energy: int = Field(default=100, ge=0, le=100)
    reputation: int = Field(default=0, ge=0)
    sobriety_level: int = Field(default=100, ge=0, le=100)  # 0=hammered, 100=sober
    
    # Location
    studio_type: StudioType = Field(default=StudioType.BEDROOM)
    living_with_parents: bool = Field(default=True)
    
    # Skills
    skills: Skills = Field(default_factory=Skills)
    
    # Stats
    tracks_produced: int = Field(default=0, ge=0)
    labels_signed_to: int = Field(default=0, ge=0)
    gigs_played: int = Field(default=0, ge=0)
    
    # Party & Sobriety tracking
    last_night_activities: str = Field(default="stayed home")
    hangover_level: int = Field(default=0, ge=0, le=100)  # 0=fine, 100=death
    neighbor_complaints: int = Field(default=0, ge=0)
    drunk_tracks_made: int = Field(default=0, ge=0)
    
    # Monthly costs
    rent: int = Field(default=0, ge=0)
    living_expenses: int = Field(default=200, ge=0)
    
    def get_monthly_costs(self) -> int:
        """Calculate total monthly costs"""
        return self.rent + self.living_expenses
    
    def can_afford(self, amount: int) -> bool:
        """Check if player can afford a purchase"""
        return self.money >= amount
    
    def spend_money(self, amount: int) -> bool:
        """Spend money if possible"""
        if self.can_afford(amount):
            self.money -= amount
            return True
        return False
    
    def earn_money(self, amount: int):
        """Add money to player's account"""
        self.money += amount
    
    def use_energy(self, amount: int) -> bool:
        """Use energy if available"""
        if self.energy >= amount:
            self.energy -= amount
            return True
        return False
    
    def rest(self, amount: int = 50):
        """Restore energy"""
        self.energy = min(100, self.energy + amount)
    
    def gain_reputation(self, amount: int):
        """Increase reputation"""
        self.reputation += amount
    
    def get_reputation_level(self) -> str:
        """Get descriptive reputation level"""
        if self.reputation < 100:
            return "Unknown"
        elif self.reputation < 500:
            return "Local Scene"
        elif self.reputation < 1500:
            return "Regional Recognition"
        elif self.reputation < 5000:
            return "National Presence"
        else:
            return "International Star"
    
    def get_sobriety_description(self) -> str:
        """Get descriptive sobriety level"""
        if self.sobriety_level >= 90:
            return "Stone Cold Sober"
        elif self.sobriety_level >= 70:
            return "Mostly Sober"
        elif self.sobriety_level >= 50:
            return "Tipsy"
        elif self.sobriety_level >= 30:
            return "Drunk"
        elif self.sobriety_level >= 10:
            return "Hammered"
        else:
            return "Obliterated"
    
    def get_hangover_description(self) -> str:
        """Get descriptive hangover level"""
        if self.hangover_level == 0:
            return "Fresh as a daisy"
        elif self.hangover_level < 30:
            return "Slight headache"
        elif self.hangover_level < 60:
            return "Proper hangover"
        elif self.hangover_level < 90:
            return "Death warmed up"
        else:
            return "Regretting life choices"
    
    def drink_alcohol(self, amount: int):
        """Decrease sobriety (increase intoxication)"""
        self.sobriety_level = max(0, self.sobriety_level - amount)
    
    def sober_up(self, amount: int):
        """Increase sobriety (decrease intoxication)"""
        self.sobriety_level = min(100, self.sobriety_level + amount)
    
    def add_hangover(self, amount: int):
        """Add hangover severity"""
        self.hangover_level = min(100, self.hangover_level + amount)
    
    def recover_from_hangover(self, amount: int):
        """Recover from hangover"""
        self.hangover_level = max(0, self.hangover_level - amount)
    
    def is_drunk(self) -> bool:
        """Check if player is drunk"""
        return self.sobriety_level < 50
    
    def is_very_drunk(self) -> bool:
        """Check if player is very drunk"""
        return self.sobriety_level < 30