"""
AI-powered dialogue system for BeatMaker Tycoon NPCs
"""
import os
import json
from typing import Optional, Dict, List, Any
from dataclasses import dataclass
from openai import OpenAI
from dotenv import load_dotenv

from ..models import NPC, Player, Genre
from ..game.game_state import GameState

# Load environment variables
load_dotenv()

@dataclass
class ConversationContext:
    """Context for generating AI responses"""
    player_name: str
    producer_alias: str
    genre: Genre
    reputation: int
    money: int
    recent_events: List[str]
    relationship_level: int
    meetings_count: int
    
class AIDialogueSystem:
    """AI-powered NPC dialogue generation"""
    
    def __init__(self):
        self.client = None
        self.cache = {}  # Simple response cache
        self.initialize_client()
    
    def initialize_client(self):
        """Initialize OpenAI client if API key is available"""
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            try:
                self.client = OpenAI(api_key=api_key)
            except Exception as e:
                print(f"Warning: OpenAI initialization failed: {e}")
                self.client = None
    
    def is_available(self) -> bool:
        """Check if AI system is available"""
        return self.client is not None
    
    def generate_response(
        self, 
        npc: NPC, 
        context: ConversationContext, 
        player_message: Optional[str] = None
    ) -> str:
        """Generate AI response for NPC"""
        if not self.is_available():
            return self._get_fallback_response(npc, context)
        
        # Create cache key
        cache_key = self._create_cache_key(npc, context, player_message)
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        try:
            prompt = self._build_prompt(npc, context, player_message)
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self._get_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.8
            )
            
            ai_response = response.choices[0].message.content.strip()
            
            # Cache the response
            self.cache[cache_key] = ai_response
            return ai_response
            
        except Exception as e:
            print(f"AI dialogue error: {e}")
            return self._get_fallback_response(npc, context)
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for AI"""
        return """You are an NPC in a music industry simulation game called BeatMaker Tycoon. 
        Generate realistic, humorous, and engaging dialogue that fits the character's personality and role.
        
        Key guidelines:
        - Stay in character based on personality traits
        - Reference the music industry context appropriately
        - Keep responses under 2 sentences
        - Use humor when appropriate to personality
        - Be realistic about industry challenges and politics
        - React to player's career progress and reputation
        
        The tone should be entertaining but authentic to the music industry experience."""
    
    def _build_prompt(
        self, 
        npc: NPC, 
        context: ConversationContext, 
        player_message: Optional[str] = None
    ) -> str:
        """Build prompt for AI response generation"""
        # Character description
        personality_desc = self._describe_personality(npc.personality)
        
        # Relationship context
        relationship_desc = self._describe_relationship(context.relationship_level, context.meetings_count)
        
        # Player career context
        career_desc = self._describe_career_status(context)
        
        # Recent events
        events_desc = ""
        if context.recent_events:
            events_desc = f"Recent events: {', '.join(context.recent_events[-3:])}"
        
        prompt = f"""Character: {npc.name}, {npc.role}
Personality: {personality_desc}
Preferred genres: {', '.join([g.value for g in npc.favorite_genres]) if npc.favorite_genres else 'None'}

Player: {context.producer_alias} ({context.player_name})
Genre: {context.genre.value}
{career_desc}
{relationship_desc}
{events_desc}

{f"Player says: '{player_message}'" if player_message else "Generate a greeting or conversation starter."}

Generate a response that fits this character's personality and the current situation:"""
        
        return prompt
    
    def _describe_personality(self, personality) -> str:
        """Convert personality traits to descriptive text"""
        traits = []
        
        if personality.ego > 70:
            traits.append("very egotistical")
        elif personality.ego > 40:
            traits.append("somewhat egotistical")
        
        if personality.friendliness > 70:
            traits.append("very friendly")
        elif personality.friendliness < 30:
            traits.append("unfriendly")
        
        if personality.professionalism > 70:
            traits.append("highly professional")
        elif personality.professionalism < 30:
            traits.append("unprofessional")
        
        if personality.helpfulness > 70:
            traits.append("very helpful")
        elif personality.helpfulness < 30:
            traits.append("unhelpful")
        
        if personality.humor > 70:
            traits.append("humorous")
        elif personality.humor < 30:
            traits.append("serious")
        
        return ", ".join(traits) if traits else "balanced personality"
    
    def _describe_relationship(self, level: int, meetings: int) -> str:
        """Describe relationship status"""
        if meetings == 0:
            return "First meeting with player"
        elif level > 50:
            return f"Good relationship (level {level}), met {meetings} times"
        elif level < -50:
            return f"Poor relationship (level {level}), met {meetings} times"
        else:
            return f"Neutral relationship (level {level}), met {meetings} times"
    
    def _describe_career_status(self, context: ConversationContext) -> str:
        """Describe player's career status"""
        rep_level = "unknown"
        if context.reputation < 100:
            rep_level = "bedroom producer"
        elif context.reputation < 500:
            rep_level = "local scene member"
        elif context.reputation < 1500:
            rep_level = "regional artist"
        elif context.reputation < 5000:
            rep_level = "national presence"
        else:
            rep_level = "international star"
        
        return f"Career status: {rep_level} (reputation: {context.reputation}, money: ${context.money:,})"
    
    def _create_cache_key(
        self, 
        npc: NPC, 
        context: ConversationContext, 
        player_message: Optional[str]
    ) -> str:
        """Create cache key for response"""
        key_parts = [
            npc.name,
            str(context.reputation // 100),  # Group by reputation ranges
            str(context.relationship_level // 25),  # Group by relationship ranges
            str(context.meetings_count),
            player_message or "greeting"
        ]
        return "|".join(key_parts)
    
    def _get_fallback_response(self, npc: NPC, context: ConversationContext) -> str:
        """Get enhanced fallback response when AI is unavailable"""
        import random
        from .producer_horror_stories import ProducerHorrorStories
        
        # Base dialogue from NPC
        base_dialogue = npc.get_dialogue()
        
        # Sometimes reference recent horror stories
        if random.random() < 0.3:  # 30% chance
            horror_stories = ProducerHorrorStories()
            story = horror_stories.get_random_story()
            if story and story.dialogues:
                # Pick a relevant dialogue from the story
                story_reference = random.choice(story.dialogues)
                return f"{base_dialogue} {story_reference}"
        
        # Add contextual responses based on player state
        contextual_responses = []
        
        if context.money < 100:
            contextual_responses.extend([
                "Looking a bit broke there. Ramen diet?",
                "Maybe focus on free plugins for now...",
                "I heard the food bank has good hours."
            ])
        
        if context.reputation < 0:
            contextual_responses.extend([
                "Your reputation precedes you. Unfortunately.",
                "Still making 'music', I see.",
                "Have you considered ghost producing?"
            ])
        
        if context.reputation > 1000:
            contextual_responses.extend([
                "Look who's getting famous!",
                "I knew you before you were cool.",
                "Remember us little people when you're huge."
            ])
        
        # Mix base dialogue with contextual
        if contextual_responses and random.random() < 0.4:
            return f"{base_dialogue} {random.choice(contextual_responses)}"
        
        return base_dialogue

class NPCConversationManager:
    """Manages NPC conversations with AI integration"""
    
    def __init__(self, use_ai: bool = True):
        self.ai_system = AIDialogueSystem() if use_ai else None
        self.conversation_history = {}
    
    def start_conversation(self, npc: NPC, game_state: GameState) -> str:
        """Start a conversation with an NPC"""
        context = self._build_context(game_state)
        
        if self.ai_system and self.ai_system.is_available():
            response = self.ai_system.generate_response(npc, context)
        else:
            response = npc.get_dialogue()
        
        # Track conversation
        self._record_interaction(npc, game_state.player, response)
        
        return response
    
    def respond_to_player(
        self, 
        npc: NPC, 
        game_state: GameState, 
        player_message: str
    ) -> str:
        """Generate NPC response to player message"""
        context = self._build_context(game_state)
        
        if self.ai_system and self.ai_system.is_available():
            response = self.ai_system.generate_response(npc, context, player_message)
        else:
            response = npc.get_dialogue()
        
        # Track conversation
        self._record_interaction(npc, game_state.player, response, player_message)
        
        return response
    
    def _build_context(self, game_state: GameState) -> ConversationContext:
        """Build conversation context from game state"""
        # Get recent events (simplified for now)
        recent_events = [
            f"Produced {game_state.portfolio.total_tracks_produced} tracks",
            f"Current reputation: {game_state.player.reputation}"
        ]
        
        return ConversationContext(
            player_name=game_state.player.name,
            producer_alias=game_state.player.producer_alias,
            genre=game_state.player.genre,
            reputation=game_state.player.reputation,
            money=game_state.player.money,
            recent_events=recent_events,
            relationship_level=0,  # Will be updated based on NPC
            meetings_count=0  # Will be updated based on NPC
        )
    
    def _record_interaction(
        self, 
        npc: NPC, 
        player: Player, 
        response: str, 
        player_message: Optional[str] = None
    ):
        """Record interaction in conversation history"""
        npc_id = npc.name
        if npc_id not in self.conversation_history:
            self.conversation_history[npc_id] = []
        
        interaction = {
            "timestamp": len(self.conversation_history[npc_id]),
            "npc_response": response,
            "player_message": player_message,
            "relationship_level": npc.relationship_level
        }
        
        self.conversation_history[npc_id].append(interaction)
    
    def get_conversation_history(self, npc_name: str) -> List[Dict[str, Any]]:
        """Get conversation history with an NPC"""
        return self.conversation_history.get(npc_name, [])