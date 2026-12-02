"""
Record label models for BeatMaker Tycoon
"""
from typing import List, Optional
from pydantic import BaseModel, Field
from .enums import Genre, LabelTier, DemoResponse

class Label(BaseModel):
    """Record label entity"""
    name: str
    tier: LabelTier
    genres: List[Genre]  # Genres this label accepts
    
    # Requirements
    min_reputation: int = Field(ge=0)
    min_track_quality: int = Field(ge=0, le=100)
    
    # Contract terms
    advance_range: tuple[int, int]  # Min and max advance
    royalty_split: int = Field(ge=0, le=100)  # Artist's percentage
    
    # Characteristics
    rejection_rate: int = Field(ge=0, le=100)  # Percentage chance of rejection
    response_time_weeks: int = Field(ge=1, le=12)
    
    # A&R preferences
    prefers_vocals: bool = Field(default=False)
    prefers_originality: bool = Field(default=True)
    commercial_focus: bool = Field(default=False)
    
    # Label personality
    description: str
    rejection_messages: List[str] = Field(default_factory=list)
    acceptance_message: str = ""
    
    def can_submit_to(self, reputation: int) -> bool:
        """Check if player has enough reputation to submit"""
        return reputation >= self.min_reputation
    
    def calculate_advance(self, track_quality: int, reputation: int) -> int:
        """Calculate advance offer based on track and artist"""
        min_advance, max_advance = self.advance_range
        
        # Base calculation on quality and reputation
        quality_factor = track_quality / 100
        reputation_factor = min(1.0, reputation / 5000)
        
        advance = min_advance + (max_advance - min_advance) * (
            (quality_factor * 0.6) + (reputation_factor * 0.4)
        )
        
        return int(advance)

class LabelSubmission(BaseModel):
    """Demo submission to a label"""
    label_name: str
    track_title: str
    submission_date: str
    response_due_date: str
    status: str = "pending"  # pending, responded
    response: Optional[DemoResponse] = None
    feedback: Optional[str] = None
    advance_offered: Optional[int] = None
    contract_terms: Optional[dict] = None

# Major label definitions
MAJOR_LABELS = [
    # House Labels
    Label(
        name="Defected Records",
        tier=LabelTier.INDUSTRY_GIANT,
        genres=[Genre.HOUSE],
        min_reputation=3000,
        min_track_quality=70,
        advance_range=(10000, 100000),
        royalty_split=50,
        rejection_rate=95,
        response_time_weeks=8,
        prefers_vocals=True,
        prefers_originality=True,
        commercial_focus=True,
        description="The house music powerhouse - very selective about vocal house",
        rejection_messages=[
            "Your track lacks the soulful energy we're looking for.",
            "Not quite the Defected sound. Keep working on those vocals.",
            "Good production, but missing that special something."
        ],
        acceptance_message="Welcome to the Defected family!"
    ),
    
    # Tech House Labels
    Label(
        name="Toolroom Records",
        tier=LabelTier.MAJOR_INDIE,
        genres=[Genre.HOUSE, Genre.TECH_HOUSE],
        min_reputation=2000,
        min_track_quality=65,
        advance_range=(5000, 50000),
        royalty_split=50,
        rejection_rate=90,
        response_time_weeks=6,
        prefers_vocals=False,
        prefers_originality=True,
        commercial_focus=True,
        description="Mark Knight's label - looking for peak-time club weapons",
        rejection_messages=[
            "Not quite ready for the Toolroom sound.",
            "Needs more energy for our dancefloors.",
            "Production quality isn't quite there yet."
        ],
        acceptance_message="Welcome to the Toolroom family!"
    ),
    
    # Techno Labels
    Label(
        name="Drumcode",
        tier=LabelTier.INDUSTRY_GIANT,
        genres=[Genre.TECHNO],
        min_reputation=4000,
        min_track_quality=75,
        advance_range=(15000, 150000),
        royalty_split=45,
        rejection_rate=92,
        response_time_weeks=10,
        prefers_vocals=False,
        prefers_originality=False,
        commercial_focus=False,
        description="Adam Beyer's techno empire - only the best need apply",
        rejection_messages=[
            "Doesn't meet Drumcode's exacting standards.",
            "Not the driving techno sound we're after.",
            "Adam Beyer personally rejected this."
        ],
        acceptance_message="You've made it to Drumcode!"
    ),
    
    # Trance Labels
    Label(
        name="Anjunabeats",
        tier=LabelTier.INDUSTRY_GIANT,
        genres=[Genre.TRANCE, Genre.PROGRESSIVE_HOUSE],
        min_reputation=3500,
        min_track_quality=70,
        advance_range=(10000, 80000),
        royalty_split=50,
        rejection_rate=90,
        response_time_weeks=6,
        prefers_vocals=True,
        prefers_originality=True,
        commercial_focus=False,
        description="Above & Beyond's label - emotional, uplifting trance",
        rejection_messages=[
            "Missing the Anjuna magic.",
            "Not quite the emotional journey we're looking for.",
            "Good effort, but doesn't fit the Anjuna sound."
        ],
        acceptance_message="Welcome to the Anjuna family!"
    ),
]

# Emerging/Underground labels
UNDERGROUND_LABELS = [
    Label(
        name="Local Underground Collective",
        tier=LabelTier.INDEPENDENT,
        genres=[Genre.HOUSE, Genre.TECH_HOUSE, Genre.TECHNO],
        min_reputation=0,
        min_track_quality=30,
        advance_range=(0, 500),
        royalty_split=70,
        rejection_rate=50,
        response_time_weeks=2,
        prefers_vocals=False,
        prefers_originality=True,
        commercial_focus=False,
        description="Your local scene's DIY label",
        rejection_messages=[
            "Not quite what we're looking for.",
            "Try again with something more underground.",
            "Decent, but we're full this month."
        ],
        acceptance_message="Stoked to have you on the label!"
    ),
]