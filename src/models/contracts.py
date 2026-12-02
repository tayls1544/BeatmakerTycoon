"""
Contract models for BeatMaker Tycoon
"""
from typing import Optional, List, Any
from datetime import datetime
from pydantic import BaseModel, Field
from .enums import LabelTier

class ContractTerms(BaseModel):
    """Terms of a record label contract"""
    label_name: str
    label_tier: LabelTier
    
    # Financial terms
    advance: int = Field(ge=0)
    royalty_split: int = Field(ge=0, le=100)  # Artist's percentage
    
    # Release obligations
    tracks_required: int = Field(ge=1, default=1)
    albums_required: int = Field(ge=0, default=0)
    exclusivity_months: int = Field(ge=0, default=12)
    
    # Rights
    owns_masters: bool = Field(default=False)  # Does artist own masters?
    remix_rights: bool = Field(default=True)  # Can label commission remixes?
    
    # Additional clauses
    tour_support: int = Field(ge=0, default=0)
    marketing_budget: int = Field(ge=0, default=0)
    
    # Hidden gotchas
    recoupable_costs: List[str] = Field(default_factory=list)  # What label can recoup
    territory: str = Field(default="Worldwide")
    
    def calculate_actual_advance(self) -> int:
        """Calculate advance after recoupable costs"""
        # Some costs might be deducted from advance
        recoupable_amount = len(self.recoupable_costs) * 500  # Simplified
        return max(0, self.advance - recoupable_amount)
    
    def is_fair_deal(self) -> bool:
        """Check if contract terms are fair"""
        fair_conditions = [
            self.royalty_split >= 40,
            self.advance > 0,
            self.exclusivity_months <= 24,
            not self.owns_masters or self.royalty_split >= 70
        ]
        return sum(fair_conditions) >= 3
    
    def get_contract_rating(self) -> str:
        """Rate the contract terms"""
        score = 0
        
        # Positive factors
        if self.royalty_split >= 50:
            score += 2
        elif self.royalty_split >= 40:
            score += 1
            
        if self.advance >= 10000:
            score += 2
        elif self.advance >= 5000:
            score += 1
            
        if self.owns_masters:
            score += 3
            
        if self.tour_support > 0:
            score += 1
            
        # Negative factors
        if self.exclusivity_months > 24:
            score -= 2
        elif self.exclusivity_months > 12:
            score -= 1
            
        if len(self.recoupable_costs) > 3:
            score -= 2
            
        if self.albums_required > 2:
            score -= 1
        
        # Return rating
        if score >= 5:
            return "Excellent Deal"
        elif score >= 3:
            return "Good Deal"
        elif score >= 1:
            return "Fair Deal"
        elif score >= -1:
            return "Poor Deal"
        else:
            return "Terrible Deal - Run!"

class SignedContract(BaseModel):
    """An active signed contract"""
    contract_id: str
    terms: ContractTerms
    signed_date: datetime
    expiry_date: datetime
    
    # Fulfillment tracking
    tracks_delivered: int = Field(default=0, ge=0)
    albums_delivered: int = Field(default=0, ge=0)
    
    # Financial tracking
    advance_paid: bool = Field(default=False)
    advance_recouped: int = Field(default=0, ge=0)
    total_royalties_earned: int = Field(default=0, ge=0)
    
    # Status
    is_active: bool = Field(default=True)
    breach_warnings: int = Field(default=0, ge=0)
    
    def is_fulfilled(self) -> bool:
        """Check if contract obligations are met"""
        return (
            self.tracks_delivered >= self.terms.tracks_required and
            self.albums_delivered >= self.terms.albums_required
        )
    
    def months_remaining(self, current_date: datetime) -> int:
        """Calculate months until contract expires"""
        delta = self.expiry_date - current_date
        return max(0, delta.days // 30)
    
    def can_sign_new_contract(self, current_date: datetime) -> bool:
        """Check if artist can sign with another label"""
        return not self.is_active or current_date >= self.expiry_date

# Sample contract templates
CONTRACT_TEMPLATES = {
    "indie_standard": ContractTerms(
        label_name="Indie Label",
        label_tier=LabelTier.INDEPENDENT,
        advance=500,
        royalty_split=70,
        tracks_required=3,
        albums_required=0,
        exclusivity_months=6,
        owns_masters=True,
        recoupable_costs=["Marketing"],
        marketing_budget=500
    ),
    
    "major_exploitative": ContractTerms(
        label_name="Major Label",
        label_tier=LabelTier.INDUSTRY_GIANT,
        advance=50000,
        royalty_split=15,
        tracks_required=12,
        albums_required=3,
        exclusivity_months=60,
        owns_masters=False,
        recoupable_costs=[
            "Recording Costs", "Marketing", "Tour Support", 
            "Music Videos", "Radio Promotion", "Spotify Playlist Bribes"
        ],
        tour_support=10000,
        marketing_budget=50000
    ),
    
    "fair_established": ContractTerms(
        label_name="Established Label",
        label_tier=LabelTier.ESTABLISHED,
        advance=10000,
        royalty_split=50,
        tracks_required=6,
        albums_required=1,
        exclusivity_months=12,
        owns_masters=False,
        recoupable_costs=["Marketing", "Music Videos"],
        tour_support=5000,
        marketing_budget=10000
    )
}