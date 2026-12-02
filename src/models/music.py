"""
Music and track models for BeatMaker Tycoon
"""
from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
from .enums import Genre

class Track(BaseModel):
    """Individual music track"""
    title: str
    genre: Genre
    quality: int = Field(ge=0, le=100)  # Overall quality score
    production_time: int = Field(ge=1)  # Hours spent producing
    
    # Quality components
    composition_quality: int = Field(ge=0, le=100)
    mix_quality: int = Field(ge=0, le=100)
    master_quality: int = Field(ge=0, le=100)
    originality: int = Field(ge=0, le=100)
    
    # Track metadata
    created_date: datetime = Field(default_factory=datetime.now)
    is_remix: bool = Field(default=False)
    collaborator: Optional[str] = None
    
    # Performance metrics
    streams: int = Field(default=0, ge=0)
    downloads: int = Field(default=0, ge=0)
    label_interest: int = Field(default=0, ge=0)  # Number of labels interested
    
    # Status
    is_released: bool = Field(default=False)
    signed_to_label: Optional[str] = None
    release_date: Optional[datetime] = None
    
    # Drunk production tracking
    made_while_drunk: bool = Field(default=False)
    drunk_level_when_made: int = Field(default=0, ge=0, le=100)  # Sobriety level
    morning_after_rating: Optional[int] = None  # How it sounds when sober
    
    # Interactive production metadata
    metadata: Optional[Dict[str, Any]] = Field(default=None)  # Production choices and details
    
    def calculate_overall_quality(self) -> int:
        """Calculate overall quality from components"""
        weights = {
            'composition': 0.3,
            'mix': 0.25,
            'master': 0.25,
            'originality': 0.2
        }
        
        quality = (
            self.composition_quality * weights['composition'] +
            self.mix_quality * weights['mix'] +
            self.master_quality * weights['master'] +
            self.originality * weights['originality']
        )
        
        return int(quality)
    
    def get_quality_description(self) -> str:
        """Get descriptive quality level"""
        if self.quality < 20:
            return "Amateur bedroom production"
        elif self.quality < 40:
            return "Decent bedroom production"
        elif self.quality < 60:
            return "Semi-professional quality"
        elif self.quality < 80:
            return "Professional quality"
        else:
            return "World-class production"

class Portfolio(BaseModel):
    """Player's music portfolio"""
    tracks: List[Track] = Field(default_factory=list)
    total_tracks_produced: int = Field(default=0, ge=0)
    best_track_quality: int = Field(default=0, ge=0)
    
    def add_track(self, track: Track):
        """Add a new track to portfolio"""
        self.tracks.append(track)
        self.total_tracks_produced += 1
        self.best_track_quality = max(self.best_track_quality, track.quality)
    
    def get_unreleased_tracks(self) -> List[Track]:
        """Get all unreleased tracks"""
        return [t for t in self.tracks if not t.is_released]
    
    def get_released_tracks(self) -> List[Track]:
        """Get all released tracks"""
        return [t for t in self.tracks if t.is_released]
    
    def get_best_tracks(self, count: int = 5) -> List[Track]:
        """Get best tracks by quality"""
        sorted_tracks = sorted(self.tracks, key=lambda t: t.quality, reverse=True)
        return sorted_tracks[:count]
    
    def get_genre_tracks(self, genre: Genre) -> List[Track]:
        """Get all tracks of a specific genre"""
        return [t for t in self.tracks if t.genre == genre]