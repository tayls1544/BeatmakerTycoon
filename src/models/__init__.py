"""
Models package for BeatMaker Tycoon
"""
from .enums import (
    Genre, LabelTier, VenueType, SkillType, 
    EquipmentType, StudioType, DemoResponse
)
from .player import Player, Skills
from .equipment import Equipment, EquipmentItem, DEFAULT_EQUIPMENT
from .music import Track, Portfolio
from .labels import Label, LabelSubmission, MAJOR_LABELS, UNDERGROUND_LABELS
from .npcs import NPC, NPCPersonality, DEFAULT_NPCS
from .contracts import ContractTerms, SignedContract, CONTRACT_TEMPLATES

__all__ = [
    # Enums
    'Genre', 'LabelTier', 'VenueType', 'SkillType',
    'EquipmentType', 'StudioType', 'DemoResponse',
    
    # Player
    'Player', 'Skills',
    
    # Equipment
    'Equipment', 'EquipmentItem', 'DEFAULT_EQUIPMENT',
    
    # Music
    'Track', 'Portfolio',
    
    # Labels
    'Label', 'LabelSubmission', 'MAJOR_LABELS', 'UNDERGROUND_LABELS',
    
    # NPCs
    'NPC', 'NPCPersonality', 'DEFAULT_NPCS',
    
    # Contracts
    'ContractTerms', 'SignedContract', 'CONTRACT_TEMPLATES'
]