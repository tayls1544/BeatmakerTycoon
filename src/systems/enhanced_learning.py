"""
Enhanced learning system for BeatMaker Tycoon
Allows players to choose specific skills and learning methods
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import random

from ..models import Player, SkillType

class LearningMethod(Enum):
    """Different ways to learn skills"""
    YOUTUBE_TUTORIAL = ("YouTube Tutorial", "Free but basic", 0, 1.0)
    PAID_COURSE = ("Online Course", "Structured learning", 100, 1.5)
    MENTORSHIP = ("One-on-One Mentorship", "Personalized guidance", 300, 2.0)
    WORKSHOP = ("Live Workshop", "Hands-on experience", 150, 1.8)
    BOOKS = ("Production Books", "Deep theory", 50, 1.2)
    PRACTICE = ("Solo Practice", "Learning by doing", 0, 0.8)

class DAWChoice(Enum):
    """Different DAWs to learn"""
    ABLETON = ("Ableton Live", "Loop-based, great for electronic music")
    FL_STUDIO = ("FL Studio", "Pattern-based, lifetime free updates")
    LOGIC = ("Logic Pro", "Mac only, great stock sounds")
    CUBASE = ("Cubase", "Professional, advanced MIDI")
    REASON = ("Reason", "Rack-based, unique workflow")
    REAPER = ("Reaper", "Affordable, highly customizable")
    BITWIG = ("Bitwig", "Modern, modular approach")

@dataclass
class LearningSession:
    """Result of a learning session"""
    skill: SkillType
    method: LearningMethod
    skill_gain: int
    cost: int
    energy_cost: int
    description: str
    additional_effects: List[str]

class EnhancedLearningSystem:
    """System for focused skill learning"""
    
    def __init__(self):
        # Skill descriptions and learning paths
        self.skill_info = {
            SkillType.COMPOSITION: {
                "name": "Music Composition",
                "description": "Melody, harmony, and song structure",
                "tutorials": [
                    "Music Theory Basics: Scales and Chords",
                    "Melody Writing Fundamentals",
                    "Song Structure and Arrangement",
                    "Advanced Harmonic Progressions",
                    "Genre-Specific Composition Techniques"
                ]
            },
            SkillType.MIXING: {
                "name": "Mixing & Audio Engineering",
                "description": "EQ, compression, effects, and balance",
                "tutorials": [
                    "EQ Fundamentals: Frequency Spectrum",
                    "Compression: Controlling Dynamics",
                    "Reverb and Delay: Creating Space",
                    "Bus Processing and Group Mixing",
                    "Advanced Automation Techniques"
                ]
            },
            SkillType.MASTERING: {
                "name": "Mastering",
                "description": "Final polish and loudness optimization",
                "tutorials": [
                    "Mastering Chain Basics",
                    "EQ and Multiband Compression",
                    "Stereo Enhancement and Width",
                    "Loudness Standards (LUFS)",
                    "Genre-Specific Mastering Approaches"
                ]
            },
            SkillType.SOUND_DESIGN: {
                "name": "Sound Design & Synthesis",
                "description": "Creating unique sounds and textures",
                "tutorials": [
                    "Subtractive Synthesis Basics",
                    "FM and Wavetable Synthesis",
                    "Sampling and Granular Synthesis",
                    "Advanced Modulation Techniques",
                    "Foley and Field Recording"
                ]
            },
            SkillType.BUSINESS: {
                "name": "Music Business",
                "description": "Industry knowledge and promotion",
                "tutorials": [
                    "Music Industry Overview",
                    "Publishing and Copyright",
                    "Social Media Marketing",
                    "Live Performance Booking",
                    "Contract Negotiation"
                ]
            },
            SkillType.NETWORKING: {
                "name": "Networking & Collaboration",
                "description": "Building industry relationships",
                "tutorials": [
                    "Industry Event Navigation",
                    "Effective Communication",
                    "Collaboration Etiquette",
                    "Building Your Brand",
                    "Maintaining Professional Relationships"
                ]
            }
        }
        
        # DAW-specific learning bonuses
        self.daw_skill_bonus = {
            DAWChoice.ABLETON: {SkillType.COMPOSITION: 2, SkillType.SOUND_DESIGN: 1},
            DAWChoice.FL_STUDIO: {SkillType.COMPOSITION: 2, SkillType.MIXING: 1},
            DAWChoice.LOGIC: {SkillType.COMPOSITION: 1, SkillType.MIXING: 2},
            DAWChoice.CUBASE: {SkillType.MIXING: 2, SkillType.MASTERING: 1},
            DAWChoice.REASON: {SkillType.SOUND_DESIGN: 3},
            DAWChoice.REAPER: {SkillType.MIXING: 1, SkillType.MASTERING: 2},
            DAWChoice.BITWIG: {SkillType.SOUND_DESIGN: 2, SkillType.COMPOSITION: 1}
        }
    
    def get_skill_tutorials(self, skill: SkillType, player_level: int) -> List[str]:
        """Get available tutorials for a skill based on player level"""
        skill_data = self.skill_info.get(skill, {})
        tutorials = skill_data.get("tutorials", [])
        
        # Unlock tutorials based on skill level
        available_count = min(len(tutorials), (player_level // 20) + 1)
        return tutorials[:available_count]
    
    def calculate_learning_effectiveness(self, skill: SkillType, method: LearningMethod, 
                                       player: Player, chosen_tutorial: str = None) -> LearningSession:
        """Calculate the effectiveness of a learning session"""
        # Base values from method
        cost = method.value[2]
        effectiveness_multiplier = method.value[3]
        
        # Base skill gain
        base_gain = random.randint(3, 8)
        
        # Apply method multiplier
        adjusted_gain = int(base_gain * effectiveness_multiplier)
        
        # Player's current skill level affects learning (diminishing returns)
        current_level = getattr(player.skills, skill.value)
        if current_level > 80:
            adjusted_gain = int(adjusted_gain * 0.7)  # Harder to improve at high levels
        elif current_level > 60:
            adjusted_gain = int(adjusted_gain * 0.85)
        
        # Energy cost based on method
        energy_costs = {
            LearningMethod.YOUTUBE_TUTORIAL: 15,
            LearningMethod.PAID_COURSE: 20,
            LearningMethod.MENTORSHIP: 25,
            LearningMethod.WORKSHOP: 30,
            LearningMethod.BOOKS: 10,
            LearningMethod.PRACTICE: 20
        }
        energy_cost = energy_costs.get(method, 20)
        
        # Generate description
        description = self._generate_learning_description(skill, method, chosen_tutorial)
        
        # Additional effects based on method
        additional_effects = self._generate_additional_effects(method, skill, player)
        
        return LearningSession(
            skill=skill,
            method=method,
            skill_gain=adjusted_gain,
            cost=cost,
            energy_cost=energy_cost,
            description=description,
            additional_effects=additional_effects
        )
    
    def learn_daw(self, daw: DAWChoice, player: Player) -> Dict[SkillType, int]:
        """Learn a specific DAW, providing skill bonuses"""
        bonuses = self.daw_skill_bonus.get(daw, {})
        
        # Apply bonuses
        total_gains = {}
        for skill, bonus in bonuses.items():
            total_gains[skill] = bonus
        
        return total_gains
    
    def _generate_learning_description(self, skill: SkillType, method: LearningMethod, 
                                     tutorial: str = None) -> str:
        """Generate a description of the learning session"""
        skill_name = self.skill_info.get(skill, {}).get("name", skill.value)
        method_name = method.value[0]
        
        descriptions = {
            LearningMethod.YOUTUBE_TUTORIAL: [
                f"Watched '{tutorial or 'Advanced ' + skill_name}' tutorial",
                f"Followed along with a {skill_name.lower()} video guide",
                f"Learned {skill_name.lower()} techniques from an online tutorial"
            ],
            LearningMethod.PAID_COURSE: [
                f"Completed a module in '{skill_name} Masterclass'",
                f"Studied structured lessons in {skill_name.lower()}",
                f"Worked through professional {skill_name.lower()} curriculum"
            ],
            LearningMethod.MENTORSHIP: [
                f"Had a one-on-one session focused on {skill_name.lower()}",
                f"Received personalized feedback on your {skill_name.lower()} technique",
                f"Your mentor guided you through advanced {skill_name.lower()} concepts"
            ],
            LearningMethod.WORKSHOP: [
                f"Attended a hands-on {skill_name} workshop",
                f"Practiced {skill_name.lower()} techniques with other producers",
                f"Participated in interactive {skill_name.lower()} exercises"
            ],
            LearningMethod.BOOKS: [
                f"Read detailed theory about {skill_name.lower()}",
                f"Studied the fundamentals of {skill_name.lower()} from textbooks",
                f"Absorbed deep knowledge about {skill_name.lower()} concepts"
            ],
            LearningMethod.PRACTICE: [
                f"Spent time experimenting with {skill_name.lower()} techniques",
                f"Practiced {skill_name.lower()} through trial and error",
                f"Learned {skill_name.lower()} by doing and experimenting"
            ]
        }
        
        return random.choice(descriptions.get(method, [f"Learned about {skill_name}"]))
    
    def _generate_additional_effects(self, method: LearningMethod, skill: SkillType, 
                                   player: Player) -> List[str]:
        """Generate additional effects from learning"""
        effects = []
        
        if method == LearningMethod.MENTORSHIP:
            effects.append("💡 Your mentor shares industry insider tips")
            if random.random() < 0.3:
                effects.append("🤝 Your mentor introduces you to industry contacts")
        
        elif method == LearningMethod.WORKSHOP:
            effects.append("👥 Met other aspiring producers")
            if random.random() < 0.4:
                effects.append("📱 Exchanged contacts with fellow participants")
        
        elif method == LearningMethod.PAID_COURSE:
            if random.random() < 0.2:
                effects.append("🎁 Received bonus sample packs with the course")
        
        elif method == LearningMethod.PRACTICE:
            if skill == SkillType.SOUND_DESIGN:
                effects.append("🔊 Discovered some interesting sounds through experimentation")
            elif skill == SkillType.COMPOSITION:
                effects.append("🎵 Came up with a catchy melody idea for future use")
        
        return effects
    
    def get_learning_recommendations(self, player: Player) -> Dict[SkillType, str]:
        """Get personalized learning recommendations"""
        recommendations = {}
        
        # Find lowest skills
        skills = {
            SkillType.COMPOSITION: player.skills.composition,
            SkillType.MIXING: player.skills.mixing,
            SkillType.MASTERING: player.skills.mastering,
            SkillType.SOUND_DESIGN: player.skills.sound_design,
            SkillType.BUSINESS: player.skills.business,
            SkillType.NETWORKING: player.skills.networking
        }
        
        # Sort by skill level
        sorted_skills = sorted(skills.items(), key=lambda x: x[1])
        
        # Generate recommendations for lowest 3 skills
        for skill, level in sorted_skills[:3]:
            if level < 20:
                recommendations[skill] = "Focus on fundamentals - try YouTube tutorials"
            elif level < 50:
                recommendations[skill] = "Consider a structured online course"
            elif level < 80:
                recommendations[skill] = "Ready for advanced workshops or mentorship"
            else:
                recommendations[skill] = "Master level - practice and teach others"
        
        return recommendations