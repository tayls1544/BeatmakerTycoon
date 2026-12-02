"""
Save/Load system for BeatMaker Tycoon

This system handles:
- Saving game state to JSON files
- Loading game state from saved files
- Multiple save slots
- Save file validation and corruption detection
- Automatic backups
- Save file metadata (creation date, playtime, etc.)
"""
import json
import os
import shutil
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path
from dataclasses import asdict
import hashlib

from ..models import Player, Track, Equipment, Portfolio, NPC, LabelSubmission
from ..game.game_state import GameState

class SaveFileError(Exception):
    """Exception raised for save file related errors"""
    pass

class SaveSlot:
    """Represents a save slot with metadata"""
    
    def __init__(self, slot_id: int, file_path: str):
        self.slot_id = slot_id
        self.file_path = file_path
        self.exists = os.path.exists(file_path)
        self.metadata = {}
        
        if self.exists:
            self._load_metadata()
    
    def _load_metadata(self):
        """Load save file metadata"""
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                self.metadata = data.get('metadata', {})
        except (json.JSONDecodeError, FileNotFoundError):
            self.metadata = {}
    
    def get_save_info(self) -> Dict[str, Any]:
        """Get displayable save information"""
        if not self.exists:
            return {
                'slot_id': self.slot_id,
                'exists': False,
                'empty': True
            }
        
        return {
            'slot_id': self.slot_id,
            'exists': True,
            'empty': False,
            'player_name': self.metadata.get('player_name', 'Unknown'),
            'producer_alias': self.metadata.get('producer_alias', 'Unknown'),
            'genre': self.metadata.get('genre', 'Unknown'),
            'reputation': self.metadata.get('reputation', 0),
            'money': self.metadata.get('money', 0),
            'total_tracks': self.metadata.get('total_tracks', 0),
            'playtime_hours': self.metadata.get('playtime_hours', 0),
            'last_saved': self.metadata.get('last_saved', 'Unknown'),
            'game_version': self.metadata.get('game_version', '1.0.0')
        }

class SaveSystem:
    """System for saving and loading game state"""
    
    def __init__(self, save_directory: str = "saves"):
        self.save_directory = Path(save_directory)
        self.save_directory.mkdir(exist_ok=True)
        self.backup_directory = self.save_directory / "backups"
        self.backup_directory.mkdir(exist_ok=True)
        self.game_version = "1.0.0"
        
        # Create save slot files
        self.max_slots = 5
        self.save_slots = {}
        self._initialize_save_slots()
    
    def _initialize_save_slots(self):
        """Initialize save slot objects"""
        for i in range(1, self.max_slots + 1):
            file_path = self.save_directory / f"save_slot_{i}.json"
            self.save_slots[i] = SaveSlot(i, str(file_path))
    
    def get_save_slots(self) -> List[Dict[str, Any]]:
        """Get information about all save slots"""
        return [slot.get_save_info() for slot in self.save_slots.values()]
    
    def save_game(self, game_state: GameState, slot_id: int, 
                  description: str = "") -> bool:
        """Save game state to specified slot"""
        if slot_id not in self.save_slots:
            raise SaveFileError(f"Invalid save slot: {slot_id}")
        
        slot = self.save_slots[slot_id]
        
        try:
            # Create backup if save exists
            if slot.exists:
                self._create_backup(slot.file_path)
            
            # Prepare save data
            save_data = self._serialize_game_state(game_state, description)
            
            # Write to temporary file first
            temp_file = slot.file_path + ".tmp"
            with open(temp_file, 'w') as f:
                json.dump(save_data, f, indent=2)
            
            # Verify the save file
            if self._verify_save_file(temp_file):
                # Move temp file to actual save file
                shutil.move(temp_file, slot.file_path)
                
                # Update slot metadata
                slot.exists = True
                slot._load_metadata()
                
                return True
            else:
                os.remove(temp_file)
                raise SaveFileError("Save file verification failed")
                
        except Exception as e:
            raise SaveFileError(f"Failed to save game: {str(e)}")
    
    def load_game(self, slot_id: int) -> GameState:
        """Load game state from specified slot"""
        if slot_id not in self.save_slots:
            raise SaveFileError(f"Invalid save slot: {slot_id}")
        
        slot = self.save_slots[slot_id]
        
        if not slot.exists:
            raise SaveFileError(f"Save slot {slot_id} is empty")
        
        try:
            # Verify save file integrity
            if not self._verify_save_file(slot.file_path):
                raise SaveFileError("Save file is corrupted")
            
            with open(slot.file_path, 'r') as f:
                save_data = json.load(f)
            
            # Deserialize game state
            game_state = self._deserialize_game_state(save_data)
            
            return game_state
            
        except json.JSONDecodeError:
            raise SaveFileError("Save file is corrupted (invalid JSON)")
        except Exception as e:
            raise SaveFileError(f"Failed to load game: {str(e)}")
    
    def delete_save(self, slot_id: int) -> bool:
        """Delete save file from specified slot"""
        if slot_id not in self.save_slots:
            raise SaveFileError(f"Invalid save slot: {slot_id}")
        
        slot = self.save_slots[slot_id]
        
        if not slot.exists:
            return True  # Already deleted
        
        try:
            # Create backup before deletion
            self._create_backup(slot.file_path)
            
            # Delete save file
            os.remove(slot.file_path)
            
            # Update slot
            slot.exists = False
            slot.metadata = {}
            
            return True
            
        except Exception as e:
            raise SaveFileError(f"Failed to delete save: {str(e)}")
    
    def _serialize_game_state(self, game_state: GameState, description: str) -> Dict[str, Any]:
        """Convert game state to serializable dictionary"""
        
        # Serialize player
        player_data = {
            'name': game_state.player.name,
            'producer_alias': game_state.player.producer_alias,
            'genre': game_state.player.genre.value,
            'reputation': game_state.player.reputation,
            'money': game_state.player.money,
            'energy': game_state.player.energy,
            'sobriety_level': game_state.player.sobriety_level,
            'hangover_level': game_state.player.hangover_level,
            'neighbor_complaints': game_state.player.neighbor_complaints,
            'drunk_tracks_made': game_state.player.drunk_tracks_made,
            'last_night_activities': game_state.player.last_night_activities,
            'skills': {
                'composition': game_state.player.skills.composition,
                'mixing': game_state.player.skills.mixing,
                'mastering': game_state.player.skills.mastering,
                'sound_design': game_state.player.skills.sound_design,
                'business': game_state.player.skills.business,
                'networking': game_state.player.skills.networking,
                'marketing': game_state.player.skills.marketing
            }
        }
        
        # Serialize tracks
        tracks_data = []
        for track in game_state.portfolio.tracks:
            track_data = {
                'title': track.title,
                'genre': track.genre.value,
                'quality': track.quality,
                'production_time': track.production_time,
                'composition_quality': track.composition_quality,
                'mix_quality': track.mix_quality,
                'master_quality': track.master_quality,
                'originality': track.originality,
                'made_while_drunk': track.made_while_drunk,
                'morning_after_rating': track.morning_after_rating,
                'is_released': track.is_released,
                'release_date': track.release_date.isoformat() if track.release_date else None,
                'streams': track.streams,
                'downloads': track.downloads,
                'created_date': track.created_date.isoformat(),
                'signed_to_label': track.signed_to_label,
                'drunk_level_when_made': track.drunk_level_when_made
            }
            tracks_data.append(track_data)
        
        # Serialize equipment
        equipment_data = {}
        
        # Individual equipment slots
        if game_state.equipment.daw:
            equipment_data['daw'] = {
                'name': game_state.equipment.daw.name,
                'equipment_type': game_state.equipment.daw.equipment_type.value,
                'quality_bonus': game_state.equipment.daw.quality_bonus,
                'price': game_state.equipment.daw.price,
                'description': game_state.equipment.daw.description,
                'tier': game_state.equipment.daw.tier
            }
        
        if game_state.equipment.monitors:
            equipment_data['monitors'] = {
                'name': game_state.equipment.monitors.name,
                'equipment_type': game_state.equipment.monitors.equipment_type.value,
                'quality_bonus': game_state.equipment.monitors.quality_bonus,
                'price': game_state.equipment.monitors.price,
                'description': game_state.equipment.monitors.description,
                'tier': game_state.equipment.monitors.tier
            }
        
        if game_state.equipment.interface:
            equipment_data['interface'] = {
                'name': game_state.equipment.interface.name,
                'equipment_type': game_state.equipment.interface.equipment_type.value,
                'quality_bonus': game_state.equipment.interface.quality_bonus,
                'price': game_state.equipment.interface.price,
                'description': game_state.equipment.interface.description,
                'tier': game_state.equipment.interface.tier
            }
        
        if game_state.equipment.acoustic_treatment:
            equipment_data['acoustic_treatment'] = {
                'name': game_state.equipment.acoustic_treatment.name,
                'equipment_type': game_state.equipment.acoustic_treatment.equipment_type.value,
                'quality_bonus': game_state.equipment.acoustic_treatment.quality_bonus,
                'price': game_state.equipment.acoustic_treatment.price,
                'description': game_state.equipment.acoustic_treatment.description,
                'tier': game_state.equipment.acoustic_treatment.tier
            }
        
        # Equipment lists
        equipment_data['synthesizers'] = []
        for item in game_state.equipment.synthesizers:
            equipment_data['synthesizers'].append({
                'name': item.name,
                'equipment_type': item.equipment_type.value,
                'quality_bonus': item.quality_bonus,
                'price': item.price,
                'description': item.description,
                'tier': item.tier
            })
        
        equipment_data['controllers'] = []
        for item in game_state.equipment.controllers:
            equipment_data['controllers'].append({
                'name': item.name,
                'equipment_type': item.equipment_type.value,
                'quality_bonus': item.quality_bonus,
                'price': item.price,
                'description': item.description,
                'tier': item.tier
            })
        
        equipment_data['plugins'] = []
        for item in game_state.equipment.plugins:
            equipment_data['plugins'].append({
                'name': item.name,
                'equipment_type': item.equipment_type.value,
                'quality_bonus': item.quality_bonus,
                'price': item.price,
                'description': item.description,
                'tier': item.tier
            })
        
        # Serialize NPCs
        npcs_data = []
        for npc in game_state.npcs:
            npcs_data.append({
                'name': npc.name,
                'role': npc.role,
                'personality': {
                    'friendliness': npc.personality.friendliness,
                    'professionalism': npc.personality.professionalism,
                    'ego': npc.personality.ego,
                    'helpfulness': npc.personality.helpfulness,
                    'humor': npc.personality.humor
                },
                'relationship_level': npc.relationship_level,
                'meetings_count': npc.meetings_count,
                'last_conversation_topics': npc.last_conversation_topics,
                'memorable_moments': npc.memorable_moments,
                'favorite_genres': [genre.value for genre in npc.favorite_genres],
                'intro_dialogue': npc.intro_dialogue,
                'positive_dialogues': npc.positive_dialogues,
                'negative_dialogues': npc.negative_dialogues,
                'advice_dialogues': npc.advice_dialogues
            })
        
        # Serialize label submissions
        submissions_data = []
        for submission in game_state.active_submissions:
            submissions_data.append({
                'label_name': submission.label_name,
                'track_title': submission.track_title,
                'submission_date': submission.submission_date,
                'response_due_date': submission.response_due_date,
                'status': submission.status,
                'response': submission.response.value if submission.response else None,
                'feedback': submission.feedback,
                'advance_offered': submission.advance_offered,
                'contract_terms': submission.contract_terms
            })
        
        # Create metadata
        metadata = {
            'player_name': game_state.player.name,
            'producer_alias': game_state.player.producer_alias,
            'genre': game_state.player.genre.value,
            'reputation': game_state.player.reputation,
            'money': game_state.player.money,
            'total_tracks': len(game_state.portfolio.tracks),
            'playtime_hours': game_state.stats.months_played,  # Use months played as rough playtime
            'last_saved': datetime.now().isoformat(),
            'game_version': self.game_version,
            'description': description
        }
        
        return {
            'metadata': metadata,
            'game_version': self.game_version,
            'save_date': datetime.now().isoformat(),
            'player': player_data,
            'tracks': tracks_data,
            'equipment': equipment_data,
            'npcs': npcs_data,
            'submissions': submissions_data,
            'game_state': {
                'current_date': {
                    'year': game_state.current_date.year,
                    'month': game_state.current_date.month
                },
                'stats': {
                    'months_played': game_state.stats.months_played,
                    'total_money_earned': game_state.stats.total_money_earned,
                    'total_money_spent': game_state.stats.total_money_spent,
                    'demos_submitted': game_state.stats.demos_submitted,
                    'demos_accepted': game_state.stats.demos_accepted,
                    'best_track_quality': game_state.stats.best_track_quality,
                    'festival_slots_played': game_state.stats.festival_slots_played
                },
                'difficulty': game_state.difficulty,
                'tutorial_completed': game_state.tutorial_completed
            }
        }
    
    def _deserialize_game_state(self, save_data: Dict[str, Any]) -> GameState:
        """Convert serialized data back to game state"""
        from ..models import Genre, SkillType, EquipmentType, DemoResponse
        
        # Create new game state
        game_state = GameState()
        
        # Restore player
        player_data = save_data['player']
        game_state.player.name = player_data['name']
        game_state.player.producer_alias = player_data['producer_alias']
        game_state.player.genre = Genre(player_data['genre'])
        game_state.player.reputation = player_data['reputation']
        game_state.player.money = player_data['money']
        game_state.player.energy = player_data['energy']
        game_state.player.sobriety_level = player_data['sobriety_level']
        game_state.player.hangover_level = player_data['hangover_level']
        game_state.player.neighbor_complaints = player_data['neighbor_complaints']
        game_state.player.drunk_tracks_made = player_data['drunk_tracks_made']
        game_state.player.last_night_activities = player_data['last_night_activities']
        
        # Restore skills
        skills_data = player_data['skills']
        game_state.player.skills.composition = skills_data['composition']
        game_state.player.skills.mixing = skills_data['mixing']
        game_state.player.skills.mastering = skills_data['mastering']
        game_state.player.skills.sound_design = skills_data['sound_design']
        game_state.player.skills.business = skills_data['business']
        game_state.player.skills.networking = skills_data['networking']
        game_state.player.skills.marketing = skills_data['marketing']
        
        # Restore tracks
        game_state.portfolio.tracks = []
        for track_data in save_data['tracks']:
            track = Track(
                title=track_data['title'],
                genre=Genre(track_data['genre']),
                quality=track_data['quality'],
                production_time=track_data['production_time'],
                composition_quality=track_data['composition_quality'],
                mix_quality=track_data['mix_quality'],
                master_quality=track_data['master_quality'],
                originality=track_data['originality']
            )
            track.made_while_drunk = track_data['made_while_drunk']
            track.morning_after_rating = track_data['morning_after_rating']
            track.is_released = track_data['is_released']
            track.release_date = datetime.fromisoformat(track_data['release_date']) if track_data['release_date'] else None
            track.streams = track_data['streams']
            track.downloads = track_data['downloads']
            track.created_date = datetime.fromisoformat(track_data['created_date'])
            track.signed_to_label = track_data['signed_to_label']
            track.drunk_level_when_made = track_data['drunk_level_when_made']
            
            game_state.portfolio.tracks.append(track)
        
        # Restore equipment
        from ..models import EquipmentItem, EquipmentType
        
        eq_data = save_data['equipment']
        
        # Restore individual equipment slots
        if 'daw' in eq_data:
            daw_data = eq_data['daw']
            game_state.equipment.daw = EquipmentItem(
                name=daw_data['name'],
                equipment_type=EquipmentType(daw_data['equipment_type']),
                quality_bonus=daw_data['quality_bonus'],
                price=daw_data['price'],
                description=daw_data['description'],
                tier=daw_data['tier']
            )
        
        if 'monitors' in eq_data:
            monitors_data = eq_data['monitors']
            game_state.equipment.monitors = EquipmentItem(
                name=monitors_data['name'],
                equipment_type=EquipmentType(monitors_data['equipment_type']),
                quality_bonus=monitors_data['quality_bonus'],
                price=monitors_data['price'],
                description=monitors_data['description'],
                tier=monitors_data['tier']
            )
        
        if 'interface' in eq_data:
            interface_data = eq_data['interface']
            game_state.equipment.interface = EquipmentItem(
                name=interface_data['name'],
                equipment_type=EquipmentType(interface_data['equipment_type']),
                quality_bonus=interface_data['quality_bonus'],
                price=interface_data['price'],
                description=interface_data['description'],
                tier=interface_data['tier']
            )
        
        if 'acoustic_treatment' in eq_data:
            treatment_data = eq_data['acoustic_treatment']
            game_state.equipment.acoustic_treatment = EquipmentItem(
                name=treatment_data['name'],
                equipment_type=EquipmentType(treatment_data['equipment_type']),
                quality_bonus=treatment_data['quality_bonus'],
                price=treatment_data['price'],
                description=treatment_data['description'],
                tier=treatment_data['tier']
            )
        
        # Restore equipment lists
        game_state.equipment.synthesizers = []
        for synth_data in eq_data.get('synthesizers', []):
            game_state.equipment.synthesizers.append(EquipmentItem(
                name=synth_data['name'],
                equipment_type=EquipmentType(synth_data['equipment_type']),
                quality_bonus=synth_data['quality_bonus'],
                price=synth_data['price'],
                description=synth_data['description'],
                tier=synth_data['tier']
            ))
        
        game_state.equipment.controllers = []
        for controller_data in eq_data.get('controllers', []):
            game_state.equipment.controllers.append(EquipmentItem(
                name=controller_data['name'],
                equipment_type=EquipmentType(controller_data['equipment_type']),
                quality_bonus=controller_data['quality_bonus'],
                price=controller_data['price'],
                description=controller_data['description'],
                tier=controller_data['tier']
            ))
        
        game_state.equipment.plugins = []
        for plugin_data in eq_data.get('plugins', []):
            game_state.equipment.plugins.append(EquipmentItem(
                name=plugin_data['name'],
                equipment_type=EquipmentType(plugin_data['equipment_type']),
                quality_bonus=plugin_data['quality_bonus'],
                price=plugin_data['price'],
                description=plugin_data['description'],
                tier=plugin_data['tier']
            ))
        
        # Restore NPCs
        from ..models import NPC, NPCPersonality
        game_state.npcs = []
        for npc_data in save_data['npcs']:
            # Restore personality
            personality_data = npc_data['personality']
            personality = NPCPersonality(
                friendliness=personality_data['friendliness'],
                professionalism=personality_data['professionalism'],
                ego=personality_data['ego'],
                helpfulness=personality_data['helpfulness'],
                humor=personality_data['humor']
            )
            
            # Restore favorite genres
            favorite_genres = [Genre(genre) for genre in npc_data['favorite_genres']]
            
            npc = NPC(
                name=npc_data['name'],
                role=npc_data['role'],
                personality=personality,
                relationship_level=npc_data['relationship_level'],
                meetings_count=npc_data['meetings_count'],
                last_conversation_topics=npc_data['last_conversation_topics'],
                memorable_moments=npc_data['memorable_moments'],
                favorite_genres=favorite_genres,
                intro_dialogue=npc_data['intro_dialogue'],
                positive_dialogues=npc_data['positive_dialogues'],
                negative_dialogues=npc_data['negative_dialogues'],
                advice_dialogues=npc_data['advice_dialogues']
            )
            
            game_state.npcs.append(npc)
        
        # Restore submissions
        game_state.active_submissions = []
        for sub_data in save_data['submissions']:
            submission = LabelSubmission(
                label_name=sub_data['label_name'],
                track_title=sub_data['track_title'],
                submission_date=sub_data['submission_date'],
                response_due_date=sub_data['response_due_date']
            )
            submission.status = sub_data['status']
            submission.response = DemoResponse(sub_data['response']) if sub_data['response'] else None
            submission.feedback = sub_data['feedback']
            submission.advance_offered = sub_data['advance_offered']
            submission.contract_terms = sub_data['contract_terms']
            
            game_state.active_submissions.append(submission)
        
        # Restore game state
        from ..game.game_state import GameDate, GameStats
        
        gs_data = save_data['game_state']
        
        # Restore date
        date_data = gs_data['current_date']
        game_state.current_date = GameDate(
            year=date_data['year'],
            month=date_data['month']
        )
        
        # Restore stats
        stats_data = gs_data['stats']
        game_state.stats = GameStats(
            months_played=stats_data['months_played'],
            total_money_earned=stats_data['total_money_earned'],
            total_money_spent=stats_data['total_money_spent'],
            demos_submitted=stats_data['demos_submitted'],
            demos_accepted=stats_data['demos_accepted'],
            best_track_quality=stats_data['best_track_quality'],
            festival_slots_played=stats_data['festival_slots_played']
        )
        
        # Restore settings
        game_state.difficulty = gs_data['difficulty']
        game_state.tutorial_completed = gs_data['tutorial_completed']
        
        return game_state
    
    def _verify_save_file(self, file_path: str) -> bool:
        """Verify save file integrity"""
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            # Check required fields
            required_fields = ['metadata', 'game_version', 'player', 'tracks']
            for field in required_fields:
                if field not in data:
                    return False
            
            # Check player data
            player_data = data['player']
            player_required = ['name', 'genre', 'reputation', 'money', 'skills']
            for field in player_required:
                if field not in player_data:
                    return False
            
            # Basic validation passed
            return True
            
        except (json.JSONDecodeError, FileNotFoundError, KeyError):
            return False
    
    def _create_backup(self, file_path: str):
        """Create backup of save file"""
        if not os.path.exists(file_path):
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"backup_{timestamp}_{os.path.basename(file_path)}"
        backup_path = self.backup_directory / backup_name
        
        shutil.copy2(file_path, backup_path)
        
        # Clean old backups (keep last 10)
        self._clean_old_backups()
    
    def _clean_old_backups(self):
        """Remove old backup files"""
        backup_files = list(self.backup_directory.glob("backup_*.json"))
        backup_files.sort(key=os.path.getmtime)
        
        # Keep last 10 backups
        while len(backup_files) > 10:
            oldest = backup_files.pop(0)
            os.remove(oldest)
    
    def get_backup_files(self) -> List[Dict[str, Any]]:
        """Get list of available backup files"""
        backup_files = []
        
        for backup_file in self.backup_directory.glob("backup_*.json"):
            stat = backup_file.stat()
            backup_files.append({
                'filename': backup_file.name,
                'path': str(backup_file),
                'size': stat.st_size,
                'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified': datetime.fromtimestamp(stat.st_mtime).isoformat()
            })
        
        return sorted(backup_files, key=lambda x: x['modified'], reverse=True)
    
    def restore_from_backup(self, backup_filename: str, target_slot: int) -> bool:
        """Restore save from backup file"""
        backup_path = self.backup_directory / backup_filename
        
        if not backup_path.exists():
            raise SaveFileError(f"Backup file not found: {backup_filename}")
        
        if target_slot not in self.save_slots:
            raise SaveFileError(f"Invalid save slot: {target_slot}")
        
        try:
            # Verify backup file
            if not self._verify_save_file(str(backup_path)):
                raise SaveFileError("Backup file is corrupted")
            
            # Copy backup to save slot
            slot = self.save_slots[target_slot]
            shutil.copy2(backup_path, slot.file_path)
            
            # Update slot metadata
            slot.exists = True
            slot._load_metadata()
            
            return True
            
        except Exception as e:
            raise SaveFileError(f"Failed to restore from backup: {str(e)}")
    
    def export_save(self, slot_id: int, export_path: str) -> bool:
        """Export save file to external location"""
        if slot_id not in self.save_slots:
            raise SaveFileError(f"Invalid save slot: {slot_id}")
        
        slot = self.save_slots[slot_id]
        
        if not slot.exists:
            raise SaveFileError(f"Save slot {slot_id} is empty")
        
        try:
            shutil.copy2(slot.file_path, export_path)
            return True
            
        except Exception as e:
            raise SaveFileError(f"Failed to export save: {str(e)}")
    
    def import_save(self, import_path: str, target_slot: int) -> bool:
        """Import save file from external location"""
        if not os.path.exists(import_path):
            raise SaveFileError(f"Import file not found: {import_path}")
        
        if target_slot not in self.save_slots:
            raise SaveFileError(f"Invalid save slot: {target_slot}")
        
        try:
            # Verify import file
            if not self._verify_save_file(import_path):
                raise SaveFileError("Import file is corrupted or invalid")
            
            # Copy to save slot
            slot = self.save_slots[target_slot]
            
            # Create backup if slot exists
            if slot.exists:
                self._create_backup(slot.file_path)
            
            shutil.copy2(import_path, slot.file_path)
            
            # Update slot metadata
            slot.exists = True
            slot._load_metadata()
            
            return True
            
        except Exception as e:
            raise SaveFileError(f"Failed to import save: {str(e)}")