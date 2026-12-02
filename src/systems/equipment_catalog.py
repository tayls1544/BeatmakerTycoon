"""
Comprehensive equipment catalog for BeatMaker Tycoon
Features real-world music production gear with authentic pricing and specifications
"""
from typing import List
from ..models.equipment import EquipmentItem, EquipmentCategory, EquipmentTier, EquipmentStats, EquipmentCondition
from ..models.enums import EquipmentType, Genre, SkillType

def create_drum_machines() -> List[EquipmentItem]:
    """Create drum machine and sampler equipment catalog"""
    return [
        # Legendary Vintage Drum Machines
        EquipmentItem(
            name="Roland TR-808",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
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
            unlocked_at_reputation=1000
        ),
        
        EquipmentItem(
            name="Roland TR-909",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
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
            unlocked_at_reputation=800
        ),
        
        EquipmentItem(
            name="Roland TR-707",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=1500,
            price=1500,
            description="Underrated 707 with sample-based sounds. Great 909-style hi-hats and cymbals.",
            real_world_info="Released 1984. Uses samples for all sounds, successor to the 909.",
            stats=EquipmentStats(
                composition_bonus=8,
                sound_design_bonus=12,
                creativity_bonus=10,
                vintage_character=True,
                genre_bonuses={
                    Genre.TECHNO: 1.2,
                    Genre.HOUSE: 1.2
                }
            ),
            is_vintage=True,
            unlocked_at_reputation=300
        ),
        
        # Modern Roland
        EquipmentItem(
            name="Roland TR-8S",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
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
            unlocked_at_reputation=200
        ),
        
        EquipmentItem(
            name="Roland TR-6S",
            brand="Roland",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROSUMER,
            base_price=399,
            price=399,
            description="Compact Roland machine with classic TR sounds and modern workflow.",
            real_world_info="Compact version of TR-8S with 6 tracks and essential TR sounds.",
            stats=EquipmentStats(
                composition_bonus=6,
                sound_design_bonus=10,
                creativity_bonus=8
            ),
            unlocked_at_reputation=50
        ),
        
        # MPC Series
        EquipmentItem(
            name="Akai MPC Live II",
            brand="Akai",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=1299,
            price=1299,
            description="Standalone MPC with built-in battery. The modern beat-making powerhouse.",
            real_world_info="Latest in the legendary MPC line. Standalone operation with CV outputs and sampling.",
            stats=EquipmentStats(
                composition_bonus=15,
                mixing_bonus=5,
                sound_design_bonus=12,
                creativity_bonus=18,
                efficiency_bonus=10,
                professional_quality=True,
                genre_bonuses={
                    Genre.FUTURE_BASS: 1.2,
                    Genre.DUBSTEP: 1.1
                }
            ),
            unlocked_at_reputation=400
        ),
        
        EquipmentItem(
            name="Akai MPC One",
            brand="Akai",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROSUMER,
            base_price=699,
            price=699,
            description="Affordable standalone MPC with classic workflow and modern features.",
            real_world_info="Entry-level standalone MPC with 4GB RAM and essential MPC features.",
            stats=EquipmentStats(
                composition_bonus=10,
                sound_design_bonus=10,
                creativity_bonus=12,
                efficiency_bonus=5
            ),
            unlocked_at_reputation=150
        ),
        
        # Elektron
        EquipmentItem(
            name="Elektron Digitakt",
            brand="Elektron",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=829,
            price=829,
            description="8-track sampling drum machine with Elektron's legendary sequencer.",
            real_world_info="Swedish engineering excellence. Sample-based with conditional triggers and p-locks.",
            stats=EquipmentStats(
                composition_bonus=12,
                sound_design_bonus=15,
                creativity_bonus=20,
                requires_experience=30,
                genre_bonuses={
                    Genre.TECHNO: 1.3,
                    Genre.EXPERIMENTAL: 1.4
                }
            ),
            unlocked_at_reputation=300
        ),
        
        EquipmentItem(
            name="Elektron Analog Rytm MKII",
            brand="Elektron",
            category=EquipmentCategory.DRUM_MACHINE,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.HIGH_END,
            base_price=1699,
            price=1699,
            description="Analog drum machine with digital sampling. The ultimate hybrid approach.",
            real_world_info="8 analog voices plus 8 digital sample tracks. Elektron's flagship drum machine.",
            stats=EquipmentStats(
                composition_bonus=15,
                mixing_bonus=8,
                sound_design_bonus=20,
                creativity_bonus=22,
                professional_quality=True,
                requires_experience=50,
                genre_bonuses={
                    Genre.TECHNO: 1.4,
                    Genre.EXPERIMENTAL: 1.5
                }
            ),
            unlocked_at_reputation=600
        )
    ]

def create_synthesizers() -> List[EquipmentItem]:
    """Create synthesizer equipment catalog"""
    return [
        # Moog Synthesizers
        EquipmentItem(
            name="Moog Minimoog Model D",
            brand="Moog",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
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
            unlocked_at_reputation=800
        ),
        
        EquipmentItem(
            name="Moog Subsequent 37",
            brand="Moog",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=1599,
            price=1599,
            description="Modern Moog with classic sound. 37 keys of analog bliss.",
            real_world_info="Paraphonic analog synth with 37 keys, duo mode, and classic Moog filter.",
            stats=EquipmentStats(
                composition_bonus=15,
                sound_design_bonus=18,
                creativity_bonus=18,
                professional_quality=True,
                requires_experience=25,
                genre_bonuses={
                    Genre.HOUSE: 1.2,
                    Genre.TECHNO: 1.3
                }
            ),
            unlocked_at_reputation=400
        ),
        
        EquipmentItem(
            name="Moog Mother-32",
            brand="Moog",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROSUMER,
            base_price=649,
            price=649,
            description="Semi-modular Moog with sequencer. Perfect entry into modular synthesis.",
            real_world_info="32-key semi-modular analog synth with 32-step sequencer and patch points.",
            stats=EquipmentStats(
                composition_bonus=8,
                sound_design_bonus=15,
                creativity_bonus=20,
                requires_experience=20,
                genre_bonuses={
                    Genre.TECHNO: 1.2,
                    Genre.EXPERIMENTAL: 1.3
                }
            ),
            unlocked_at_reputation=200
        ),
        
        # Sequential/Prophet
        EquipmentItem(
            name="Sequential Prophet-5 Rev4",
            brand="Sequential",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.HIGH_END,
            base_price=3900,
            price=3900,
            description="The legendary polyphonic synthesizer that changed everything. 5-voice analog.",
            real_world_info="2020 reissue of the 1978 classic. First programmable polyphonic synthesizer.",
            stats=EquipmentStats(
                composition_bonus=22,
                sound_design_bonus=20,
                creativity_bonus=20,
                inspiration_bonus=18,
                professional_quality=True,
                vintage_character=True,
                requires_experience=35,
                genre_bonuses={
                    Genre.PROGRESSIVE_HOUSE: 1.4,
                    Genre.TRANCE: 1.3,
                    Genre.HOUSE: 1.2
                }
            ),
            is_iconic=True,
            unlocked_at_reputation=700
        ),
        
        EquipmentItem(
            name="Sequential Prophet-10 Rev4",
            brand="Sequential",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.HIGH_END,
            base_price=4700,
            price=4700,
            description="10-voice Prophet with massive sound. The ultimate polyphonic analog synthesizer.",
            real_world_info="10-voice version of the Prophet-5 with bi-timbral capability.",
            stats=EquipmentStats(
                composition_bonus=25,
                sound_design_bonus=22,
                creativity_bonus=22,
                inspiration_bonus=20,
                professional_quality=True,
                vintage_character=True,
                requires_experience=45,
                genre_bonuses={
                    Genre.PROGRESSIVE_HOUSE: 1.5,
                    Genre.TRANCE: 1.4,
                    Genre.HOUSE: 1.3
                }
            ),
            is_iconic=True,
            unlocked_at_reputation=1000
        ),
        
        EquipmentItem(
            name="Sequential Pro-3",
            brand="Sequential",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=2199,
            price=2199,
            description="Hybrid analog/digital mono synth with wavetables and analog filters.",
            real_world_info="Modern Sequential design combining analog filters with digital oscillators.",
            stats=EquipmentStats(
                composition_bonus=15,
                sound_design_bonus=25,
                creativity_bonus=20,
                professional_quality=True,
                requires_experience=30,
                genre_bonuses={
                    Genre.TECHNO: 1.3,
                    Genre.EXPERIMENTAL: 1.4
                }
            ),
            unlocked_at_reputation=500
        ),
        
        # Korg
        EquipmentItem(
            name="Korg Minilogue XD",
            brand="Korg",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROSUMER,
            base_price=649,
            price=649,
            description="4-voice analog poly with digital multi-engine. Great value for polyphonic analog.",
            real_world_info="Hybrid analog/digital poly with user-programmable digital oscillator.",
            stats=EquipmentStats(
                composition_bonus=12,
                sound_design_bonus=15,
                creativity_bonus=15,
                genre_bonuses={
                    Genre.HOUSE: 1.1,
                    Genre.PROGRESSIVE_HOUSE: 1.2
                }
            ),
            unlocked_at_reputation=150
        ),
        
        EquipmentItem(
            name="Korg Prologue 16",
            brand="Korg",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=1799,
            price=1799,
            description="16-voice analog poly with digital multi-engine. Professional polyphonic workhorse.",
            real_world_info="Flagship Korg poly with analog VCOs and multi-engine digital oscillator.",
            stats=EquipmentStats(
                composition_bonus=18,
                sound_design_bonus=18,
                creativity_bonus=18,
                professional_quality=True,
                requires_experience=25,
                genre_bonuses={
                    Genre.PROGRESSIVE_HOUSE: 1.3,
                    Genre.TRANCE: 1.2,
                    Genre.HOUSE: 1.2
                }
            ),
            unlocked_at_reputation=400
        ),
        
        # Arturia
        EquipmentItem(
            name="Arturia MatrixBrute",
            brand="Arturia",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=1999,
            price=1999,
            description="Massive analog mono synth with modular-style patching matrix.",
            real_world_info="256 patch points, 3 oscillators, Steiner-Parker filter, and ladder filter.",
            stats=EquipmentStats(
                composition_bonus=12,
                sound_design_bonus=25,
                creativity_bonus=25,
                requires_experience=35,
                genre_bonuses={
                    Genre.TECHNO: 1.4,
                    Genre.EXPERIMENTAL: 1.5
                }
            ),
            unlocked_at_reputation=500
        ),
        
        EquipmentItem(
            name="Arturia MicroFreak",
            brand="Arturia",
            category=EquipmentCategory.SYNTHESIZER,
            equipment_type=EquipmentType.SYNTHESIZER,
            tier=EquipmentTier.BUDGET,
            base_price=349,
            price=349,
            description="Hybrid digital oscillator synth with analog filter. Weird and wonderful.",
            real_world_info="Digital oscillators with analog Moog filter and touch-sensitive keyboard.",
            stats=EquipmentStats(
                composition_bonus=5,
                sound_design_bonus=12,
                creativity_bonus=18,
                genre_bonuses={
                    Genre.EXPERIMENTAL: 1.3,
                    Genre.FUTURE_BASS: 1.1
                }
            ),
            unlocked_at_reputation=25
        )
    ]

def create_audio_interfaces() -> List[EquipmentItem]:
    """Create audio interface equipment catalog"""
    return [
        # Universal Audio
        EquipmentItem(
            name="Universal Audio Apollo Twin X Duo",
            brand="Universal Audio",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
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
            unlocked_at_reputation=300
        ),
        
        EquipmentItem(
            name="Universal Audio Apollo Twin X Quad",
            brand="Universal Audio",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.HIGH_END,
            base_price=1499,
            price=1499,
            description="Quad-core UAD processing with professional converters. Elite interface.",
            real_world_info="4x UAD DSP cores for running more plugins in real-time.",
            stats=EquipmentStats(
                mixing_bonus=20,
                mastering_bonus=18,
                sound_design_bonus=12,
                professional_quality=True,
                requires_experience=30
            ),
            unlocked_at_reputation=500
        ),
        
        # Focusrite
        EquipmentItem(
            name="Focusrite Scarlett 2i2 (3rd Gen)",
            brand="Focusrite",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.PROSUMER,
            base_price=170,
            price=170,
            description="The world's best-selling audio interface. Reliable and affordable.",
            real_world_info="USB interface with 2 inputs, 2 outputs. Includes Ableton Live Lite.",
            stats=EquipmentStats(
                mixing_bonus=5,
                mastering_bonus=3,
                sound_design_bonus=2
            ),
            unlocked_at_reputation=0
        ),
        
        EquipmentItem(
            name="Focusrite Clarett 4Pre USB",
            brand="Focusrite",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=499,
            price=499,
            description="Professional interface with Clarett preamps and 118dB dynamic range.",
            real_world_info="4 mic preamps with Air mode, ADAT expandability, and monitor control.",
            stats=EquipmentStats(
                mixing_bonus=10,
                mastering_bonus=8,
                sound_design_bonus=5,
                professional_quality=True
            ),
            unlocked_at_reputation=200
        ),
        
        # RME
        EquipmentItem(
            name="RME Babyface Pro FS",
            brand="RME",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=749,
            price=749,
            description="German engineering excellence in a compact interface. Incredible converters.",
            real_world_info="USB bus-powered with RME's legendary driver stability and TotalMix FX.",
            stats=EquipmentStats(
                mixing_bonus=12,
                mastering_bonus=15,
                sound_design_bonus=8,
                professional_quality=True,
                requires_experience=15
            ),
            unlocked_at_reputation=300
        ),
        
        EquipmentItem(
            name="RME UFX+",
            brand="RME",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.HIGH_END,
            base_price=2299,
            price=2299,
            description="Professional studio centerpiece. 30 channels of pristine conversion.",
            real_world_info="USB 3.0/Thunderbolt with 188 channels, DURec recording, and TotalMix FX.",
            stats=EquipmentStats(
                mixing_bonus=20,
                mastering_bonus=25,
                sound_design_bonus=15,
                professional_quality=True,
                requires_experience=40
            ),
            unlocked_at_reputation=800
        ),
        
        # Apogee
        EquipmentItem(
            name="Apogee Element 24",
            brand="Apogee",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=595,
            price=595,
            description="Apogee's legendary converters in an affordable package. Mac-optimized.",
            real_world_info="Thunderbolt interface with Apogee's signature sound and macOS integration.",
            stats=EquipmentStats(
                mixing_bonus=8,
                mastering_bonus=12,
                sound_design_bonus=6,
                professional_quality=True
            ),
            unlocked_at_reputation=250
        ),
        
        # Budget Options
        EquipmentItem(
            name="Behringer U-Phoria UMC202HD",
            brand="Behringer",
            category=EquipmentCategory.AUDIO_INTERFACE,
            equipment_type=EquipmentType.INTERFACE,
            tier=EquipmentTier.BUDGET,
            base_price=79,
            price=79,
            description="Ultra-budget interface. Gets the job done but don't expect miracles.",
            real_world_info="USB 2.0 interface with MIDAS preamps. Basic but functional.",
            stats=EquipmentStats(
                mixing_bonus=2,
                mastering_bonus=1
            ),
            unlocked_at_reputation=0
        )
    ]

def create_studio_monitors() -> List[EquipmentItem]:
    """Create studio monitor equipment catalog"""
    return [
        # KRK
        EquipmentItem(
            name="KRK Rokit 5 G4",
            brand="KRK",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=149,
            price=149,
            description="The yellow cone classics. Trusted by bedroom producers worldwide.",
            real_world_info="5\" bi-amp powered monitors with DSP-driven room tuning and voicing modes.",
            stats=EquipmentStats(
                mixing_bonus=8,
                mastering_bonus=5,
                genre_bonuses={
                    Genre.HOUSE: 1.1,
                    Genre.FUTURE_BASS: 1.1
                }
            ),
            unlocked_at_reputation=50
        ),
        
        EquipmentItem(
            name="KRK Rokit 8 G4",
            brand="KRK",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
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
            unlocked_at_reputation=100
        ),
        
        # Yamaha
        EquipmentItem(
            name="Yamaha HS5",
            brand="Yamaha",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=199,
            price=199,
            description="Honest and accurate. The white cone monitors that tell the truth.",
            real_world_info="5\" bi-amp monitors with flat response. Successor to the legendary NS-10M.",
            stats=EquipmentStats(
                mixing_bonus=10,
                mastering_bonus=8,
                professional_quality=True
            ),
            unlocked_at_reputation=75
        ),
        
        EquipmentItem(
            name="Yamaha HS8",
            brand="Yamaha",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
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
            unlocked_at_reputation=200
        ),
        
        # Genelec
        EquipmentItem(
            name="Genelec 8030C",
            brand="Genelec",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.HIGH_END,
            base_price=899,
            price=899,
            description="Finnish precision engineering. The most accurate monitors money can buy.",
            real_world_info="Professional active nearfield monitors with SAM (Smart Active Monitoring).",
            stats=EquipmentStats(
                mixing_bonus=20,
                mastering_bonus=18,
                professional_quality=True,
                requires_experience=25
            ),
            unlocked_at_reputation=400
        ),
        
        EquipmentItem(
            name="Genelec 8050B",
            brand="Genelec",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.HIGH_END,
            base_price=2199,
            price=2199,
            description="Reference-grade midfield monitors. Used in the world's best mastering suites.",
            real_world_info="8\" + 1\" bi-amp active monitors with Genelec's legendary accuracy.",
            stats=EquipmentStats(
                mixing_bonus=25,
                mastering_bonus=30,
                professional_quality=True,
                requires_experience=40
            ),
            unlocked_at_reputation=800
        ),
        
        # Adam Audio
        EquipmentItem(
            name="Adam Audio A7V",
            brand="Adam Audio",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=699,
            price=699,
            description="German engineering with ribbon tweeters. Exceptional high-frequency detail.",
            real_world_info="7\" woofer with X-ART ribbon tweeter and DSP voicing adjustments.",
            stats=EquipmentStats(
                mixing_bonus=18,
                mastering_bonus=15,
                sound_design_bonus=5,
                professional_quality=True,
                requires_experience=20
            ),
            unlocked_at_reputation=300
        ),
        
        EquipmentItem(
            name="Adam Audio S3V",
            brand="Adam Audio",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.HIGH_END,
            base_price=1999,
            price=1999,
            description="3-way reference monitors with midrange driver. Studio-grade accuracy.",
            real_world_info="3-way active monitors with dedicated midrange driver and X-ART tweeter.",
            stats=EquipmentStats(
                mixing_bonus=22,
                mastering_bonus=25,
                sound_design_bonus=8,
                professional_quality=True,
                requires_experience=35
            ),
            unlocked_at_reputation=600
        ),
        
        # Budget Options
        EquipmentItem(
            name="PreSonus Eris E3.5",
            brand="PreSonus",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.BUDGET,
            base_price=99,
            price=99,
            description="Entry-level studio monitors. Better than laptop speakers, barely.",
            real_world_info="3.5\" active monitors for desktop setups. Basic but honest sound.",
            stats=EquipmentStats(
                mixing_bonus=4,
                mastering_bonus=2
            ),
            unlocked_at_reputation=0
        ),
        
        EquipmentItem(
            name="JBL 305P MKII",
            brand="JBL",
            category=EquipmentCategory.STUDIO_MONITORS,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=149,
            price=149,
            description="Excellent value monitors with JBL's pro audio heritage.",
            real_world_info="5\" bi-amp monitors with Image Control Waveguide technology.",
            stats=EquipmentStats(
                mixing_bonus=9,
                mastering_bonus=6
            ),
            unlocked_at_reputation=25
        )
    ]

def create_midi_controllers() -> List[EquipmentItem]:
    """Create MIDI controller equipment catalog"""
    return [
        # Ableton Push
        EquipmentItem(
            name="Ableton Push 3",
            brand="Ableton",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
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
            unlocked_at_reputation=400
        ),
        
        EquipmentItem(
            name="Ableton Push 2",
            brand="Ableton",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=599,
            price=599,
            description="The original Push magic. Deep Live integration with color display.",
            real_world_info="64 RGB pads with aftertouch, ribbon controllers, and color display.",
            stats=EquipmentStats(
                composition_bonus=15,
                creativity_bonus=18,
                efficiency_bonus=12,
                professional_quality=True,
                requires_experience=20,
                genre_bonuses={
                    Genre.HOUSE: 1.1,
                    Genre.TECHNO: 1.1
                }
            ),
            requires_equipment=["Ableton Live"],
            unlocked_at_reputation=300
        ),
        
        # Native Instruments Maschine
        EquipmentItem(
            name="Native Instruments Maschine MK3",
            brand="Native Instruments",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=599,
            price=599,
            description="The beat-making machine. Hardware/software integration perfected.",
            real_world_info="16 velocity-sensitive pads with color displays and Maschine software.",
            stats=EquipmentStats(
                composition_bonus=15,
                sound_design_bonus=8,
                creativity_bonus=20,
                efficiency_bonus=10,
                professional_quality=True,
                genre_bonuses={
                    Genre.FUTURE_BASS: 1.3,
                    Genre.DUBSTEP: 1.2,
                    Genre.DRUM_AND_BASS: 1.1
                }
            ),
            unlocked_at_reputation=200
        ),
        
        EquipmentItem(
            name="Native Instruments Maschine Mikro MK3",
            brand="Native Instruments",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROSUMER,
            base_price=279,
            price=279,
            description="Compact Maschine with essential controls. Portable beat making.",
            real_world_info="16 pads in compact form factor with Maschine Essentials software.",
            stats=EquipmentStats(
                composition_bonus=8,
                creativity_bonus=12,
                efficiency_bonus=5,
                genre_bonuses={
                    Genre.FUTURE_BASS: 1.1,
                    Genre.DUBSTEP: 1.1
                }
            ),
            unlocked_at_reputation=100
        ),
        
        # Novation
        EquipmentItem(
            name="Novation Launchpad X",
            brand="Novation",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROSUMER,
            base_price=199,
            price=199,
            description="64-pad grid controller for Ableton Live. The classic loop launcher.",
            real_world_info="64 RGB velocity-sensitive pads with perfect Ableton Live integration.",
            stats=EquipmentStats(
                composition_bonus=8,
                creativity_bonus=15,
                efficiency_bonus=10,
                genre_bonuses={
                    Genre.HOUSE: 1.2,
                    Genre.TECHNO: 1.1
                }
            ),
            requires_equipment=["Ableton Live"],
            unlocked_at_reputation=50
        ),
        
        EquipmentItem(
            name="Novation Launch Control XL",
            brand="Novation",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROSUMER,
            base_price=199,
            price=199,
            description="24 knobs and 8 faders for hands-on mixing control.",
            real_world_info="Dedicated Ableton Live mixer controller with User and Factory templates.",
            stats=EquipmentStats(
                mixing_bonus=8,
                creativity_bonus=5,
                efficiency_bonus=12
            ),
            unlocked_at_reputation=75
        ),
        
        # Arturia
        EquipmentItem(
            name="Arturia KeyLab Essential 88",
            brand="Arturia",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROSUMER,
            base_price=279,
            price=279,
            description="88-key weighted controller with Analog Lab software. Great piano feel.",
            real_world_info="Full-size weighted keys with aftertouch and comprehensive software bundle.",
            stats=EquipmentStats(
                composition_bonus=12,
                creativity_bonus=8,
                genre_bonuses={
                    Genre.PROGRESSIVE_HOUSE: 1.2,
                    Genre.TRANCE: 1.1
                }
            ),
            unlocked_at_reputation=100
        ),
        
        EquipmentItem(
            name="Arturia BeatStep Pro",
            brand="Arturia",
            category=EquipmentCategory.MIDI_CONTROLLER,
            equipment_type=EquipmentType.CONTROLLER,
            tier=EquipmentTier.PROSUMER,
            base_price=249,
            price=249,
            description="Hardware sequencer and drum machine controller. Perfect for live jams.",
            real_world_info="2 melodic and 1 drum sequencer with CV outputs for modular integration.",
            stats=EquipmentStats(
                composition_bonus=10,
                creativity_bonus=18,
                efficiency_bonus=8,
                genre_bonuses={
                    Genre.TECHNO: 1.3,
                    Genre.EXPERIMENTAL: 1.2
                }
            ),
            unlocked_at_reputation=150
        )
    ]

def create_headphones() -> List[EquipmentItem]:
    """Create headphone equipment catalog"""
    return [
        # Sennheiser
        EquipmentItem(
            name="Sennheiser HD600",
            brand="Sennheiser",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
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
            unlocked_at_reputation=250
        ),
        
        EquipmentItem(
            name="Sennheiser HD650",
            brand="Sennheiser",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=499,
            price=499,
            description="Warmer than HD600 with extended bass. Perfect for long listening sessions.",
            real_world_info="Open-back with slightly warmer tuning than HD600. Beloved by audiophiles.",
            stats=EquipmentStats(
                mixing_bonus=18,
                mastering_bonus=15,
                creativity_bonus=5,
                professional_quality=True,
                requires_experience=25
            ),
            unlocked_at_reputation=300
        ),
        
        EquipmentItem(
            name="Sennheiser HD800S",
            brand="Sennheiser",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.HIGH_END,
            base_price=1699,
            price=1699,
            description="Flagship reference headphones. Unparalleled soundstage and detail.",
            real_world_info="56mm drivers with massive soundstage. Used in mastering suites worldwide.",
            stats=EquipmentStats(
                mixing_bonus=25,
                mastering_bonus=30,
                sound_design_bonus=10,
                professional_quality=True,
                requires_experience=40
            ),
            unlocked_at_reputation=800
        ),
        
        # Beyerdynamic
        EquipmentItem(
            name="Beyerdynamic DT 770 Pro",
            brand="Beyerdynamic",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=159,
            price=159,
            description="Closed-back studio standard. Excellent isolation and built like tanks.",
            real_world_info="250 ohm version requires audio interface. German build quality since 1985.",
            stats=EquipmentStats(
                mixing_bonus=10,
                mastering_bonus=8,
                sound_design_bonus=5
            ),
            unlocked_at_reputation=100
        ),
        
        EquipmentItem(
            name="Beyerdynamic DT 990 Pro",
            brand="Beyerdynamic",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=159,
            price=159,
            description="Open-back with bright, detailed sound. Great for mixing and mastering.",
            real_world_info="Semi-open design with pronounced treble. Excellent for detail work.",
            stats=EquipmentStats(
                mixing_bonus=12,
                mastering_bonus=10,
                sound_design_bonus=8
            ),
            unlocked_at_reputation=75
        ),
        
        EquipmentItem(
            name="Beyerdynamic DT 1990 Pro",
            brand="Beyerdynamic",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=599,
            price=599,
            description="Professional reference with Tesla drivers. Comes with two different earpads.",
            real_world_info="Tesla driver technology with analytical and balanced earpads included.",
            stats=EquipmentStats(
                mixing_bonus=18,
                mastering_bonus=20,
                sound_design_bonus=12,
                professional_quality=True,
                requires_experience=15
            ),
            unlocked_at_reputation=400
        ),
        
        # Audio-Technica
        EquipmentItem(
            name="Audio-Technica ATH-M50x",
            brand="Audio-Technica",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=149,
            price=149,
            description="The studio workhorse. Reliable closed-back monitoring for tracking.",
            real_world_info="Collapsible with detachable cables. Studio standard for tracking and DJing.",
            stats=EquipmentStats(
                mixing_bonus=8,
                mastering_bonus=6,
                sound_design_bonus=4
            ),
            unlocked_at_reputation=50
        ),
        
        EquipmentItem(
            name="Audio-Technica ATH-R70x",
            brand="Audio-Technica",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=349,
            price=349,
            description="Open-back reference monitors. Exceptional detail and comfort.",
            real_world_info="Professional open-back reference design with flat response.",
            stats=EquipmentStats(
                mixing_bonus=15,
                mastering_bonus=12,
                sound_design_bonus=8,
                professional_quality=True
            ),
            unlocked_at_reputation=200
        ),
        
        # Budget Options
        EquipmentItem(
            name="Sony MDR-7506",
            brand="Sony",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.PROSUMER,
            base_price=99,
            price=99,
            description="Industry standard closed-back monitors. Found in every studio worldwide.",
            real_world_info="Professional monitoring headphones since 1991. Legendary reliability.",
            stats=EquipmentStats(
                mixing_bonus=6,
                mastering_bonus=5,
                professional_quality=True
            ),
            unlocked_at_reputation=25
        ),
        
        EquipmentItem(
            name="AKG K240 Studio",
            brand="AKG",
            category=EquipmentCategory.HEADPHONES,
            equipment_type=EquipmentType.MONITORS,
            tier=EquipmentTier.BUDGET,
            base_price=69,
            price=69,
            description="Semi-open budget monitors. Decent starting point for bedroom producers.",
            real_world_info="Semi-open design with 55 ohm impedance. Easy to drive from any source.",
            stats=EquipmentStats(
                mixing_bonus=4,
                mastering_bonus=3
            ),
            unlocked_at_reputation=0
        )
    ]

def create_acoustic_treatment() -> List[EquipmentItem]:
    """Create acoustic treatment equipment catalog"""
    return [
        # Auralex
        EquipmentItem(
            name="Auralex Studiofoam Panels (24-pack)",
            brand="Auralex",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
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
            unlocked_at_reputation=0
        ),
        
        EquipmentItem(
            name="Auralex LENRD Bass Traps (8-pack)",
            brand="Auralex",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROSUMER,
            base_price=149,
            price=149,
            description="Corner bass traps for low-end control. LENRD = Low End Node Reduction Device.",
            real_world_info="Corner-mounted bass traps. Essential for controlling room modes.",
            stats=EquipmentStats(
                mixing_bonus=8,
                mastering_bonus=10,
                genre_bonuses={
                    Genre.DUBSTEP: 1.2,
                    Genre.DRUM_AND_BASS: 1.2,
                    Genre.FUTURE_BASS: 1.1
                }
            ),
            unlocked_at_reputation=50
        ),
        
        # Primacoustic
        EquipmentItem(
            name="Primacoustic London 8 Room Kit",
            brand="Primacoustic",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROSUMER,
            base_price=399,
            price=399,
            description="Professional room treatment kit with panels and corner traps.",
            real_world_info="Complete room kit for spaces up to 100 sq ft. Mineral wool construction.",
            stats=EquipmentStats(
                mixing_bonus=12,
                mastering_bonus=15,
                creativity_bonus=5,
                professional_quality=True
            ),
            unlocked_at_reputation=150
        ),
        
        EquipmentItem(
            name="Primacoustic Broadway Panels (12-pack)",
            brand="Primacoustic",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=299,
            price=299,
            description="High-performance absorption panels with clean, professional look.",
            real_world_info="1\" thick mineral wool panels with wider frequency absorption than foam.",
            stats=EquipmentStats(
                mixing_bonus=10,
                mastering_bonus=12,
                professional_quality=True
            ),
            unlocked_at_reputation=100
        ),
        
        # GIK Acoustics
        EquipmentItem(
            name="GIK 244 Bass Trap (each)",
            brand="GIK Acoustics",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=69,
            price=69,
            description="Professional bass trap with excellent low-frequency absorption.",
            real_world_info="2'x4'x4\" thick bass trap. Effective down to very low frequencies.",
            stats=EquipmentStats(
                mixing_bonus=6,
                mastering_bonus=8,
                genre_bonuses={
                    Genre.DUBSTEP: 1.1,
                    Genre.DRUM_AND_BASS: 1.1
                }
            ),
            unlocked_at_reputation=75
        ),
        
        EquipmentItem(
            name="GIK Impression Series Panel (each)",
            brand="GIK Acoustics",
            category=EquipmentCategory.ACOUSTIC_TREATMENT,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=89,
            price=89,
            description="Attractive fabric-wrapped absorption panel with custom printing options.",
            real_world_info="2'x4'x2\" panel with custom fabric printing. Professional and aesthetic.",
            stats=EquipmentStats(
                mixing_bonus=5,
                mastering_bonus=6,
                creativity_bonus=2
            ),
            unlocked_at_reputation=100
        )
    ]

def create_studio_furniture() -> List[EquipmentItem]:
    """Create studio furniture equipment catalog"""
    return [
        # Zaor
        EquipmentItem(
            name="Zaor Miza 88 XL",
            brand="Zaor",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.HIGH_END,
            base_price=2199,
            price=2199,
            description="Premium studio desk with 88-key tray and 12 rack spaces. The ultimate workspace.",
            real_world_info="German-engineered studio furniture with height-adjustable keyboard tray.",
            stats=EquipmentStats(
                creativity_bonus=15,
                efficiency_bonus=20,
                inspiration_bonus=10,
                professional_quality=True
            ),
            unlocked_at_reputation=600
        ),
        
        EquipmentItem(
            name="Zaor Maestro 36+18",
            brand="Zaor",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.HIGH_END,
            base_price=3499,
            price=3499,
            description="Massive studio desk with 36+18 rack units. For serious producers with lots of gear.",
            real_world_info="54 total rack units in ergonomic layout. The flagship Zaor desk.",
            stats=EquipmentStats(
                creativity_bonus=20,
                efficiency_bonus=25,
                inspiration_bonus=15,
                professional_quality=True
            ),
            unlocked_at_reputation=1000
        ),
        
        # Omnirax
        EquipmentItem(
            name="Omnirax Force 24",
            brand="Omnirax",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=759,
            price=759,
            description="24-rack space studio desk with pull-out keyboard tray. Solid and reliable.",
            real_world_info="American-made studio furniture with 40+ years of experience.",
            stats=EquipmentStats(
                creativity_bonus=8,
                efficiency_bonus=12,
                inspiration_bonus=5
            ),
            unlocked_at_reputation=200
        ),
        
        EquipmentItem(
            name="Omnirax Presto 4",
            brand="Omnirax",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROSUMER,
            base_price=449,
            price=449,
            description="Compact 4-rack space desk for smaller setups. Great value proposition.",
            real_world_info="Space-efficient design for home studios with limited space.",
            stats=EquipmentStats(
                creativity_bonus=5,
                efficiency_bonus=8,
                inspiration_bonus=3
            ),
            unlocked_at_reputation=100
        ),
        
        # Studio RTA
        EquipmentItem(
            name="Studio RTA Producer Station",
            brand="Studio RTA",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROFESSIONAL,
            base_price=899,
            price=899,
            description="Producer-focused desk with angled rack section and pull-out mixer shelf.",
            real_world_info="Designed specifically for modern DAW-based production workflows.",
            stats=EquipmentStats(
                creativity_bonus=10,
                efficiency_bonus=15,
                inspiration_bonus=8
            ),
            unlocked_at_reputation=250
        ),
        
        EquipmentItem(
            name="Studio RTA Creation Station",
            brand="Studio RTA",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.PROSUMER,
            base_price=599,
            price=599,
            description="Versatile studio desk with keyboard shelf and monitor platform.",
            real_world_info="Modular design allows customization for different studio setups.",
            stats=EquipmentStats(
                creativity_bonus=8,
                efficiency_bonus=10,
                inspiration_bonus=5
            ),
            unlocked_at_reputation=150
        ),
        
        # Budget Options
        EquipmentItem(
            name="IKEA Karlby Desk Setup",
            brand="IKEA",
            category=EquipmentCategory.STUDIO_FURNITURE,
            equipment_type=EquipmentType.ACOUSTIC_TREATMENT,
            tier=EquipmentTier.BUDGET,
            base_price=199,
            price=199,
            description="DIY studio desk using IKEA parts. Popular with bedroom producers on a budget.",
            real_world_info="Karlby countertop on Alex drawers. The classic bedroom producer setup.",
            stats=EquipmentStats(
                creativity_bonus=3,
                efficiency_bonus=5,
                inspiration_bonus=2
            ),
            unlocked_at_reputation=0
        )
    ]

# Combine all equipment catalogs
def get_full_equipment_catalog() -> List[EquipmentItem]:
    """Get the complete equipment catalog"""
    catalog = []
    catalog.extend(create_drum_machines())
    catalog.extend(create_synthesizers())
    catalog.extend(create_audio_interfaces())
    catalog.extend(create_studio_monitors())
    catalog.extend(create_midi_controllers())
    catalog.extend(create_headphones())
    catalog.extend(create_acoustic_treatment())
    catalog.extend(create_studio_furniture())
    return catalog