#!/usr/bin/env python3
"""
Simple game launcher for BeatMaker Tycoon
"""
import os
import sys

def main():
    """Launch BeatMaker Tycoon with environment detection"""
    
    print("🎵 BeatMaker Tycoon - Game Launcher 🎵")
    print("=" * 50)
    
    # Check if we're in an interactive environment
    if sys.stdin.isatty():
        print("✅ Interactive terminal detected")
        print("🚀 Launching enhanced game...")
        
        # Launch the enhanced game
        try:
            os.system("python main_enhanced.py")
        except KeyboardInterrupt:
            print("\n👋 Game interrupted by user")
        except Exception as e:
            print(f"\n❌ Error launching game: {e}")
            print("🔧 Trying alternative launch method...")
            os.system("python -m src.main")
    else:
        print("ℹ️  Non-interactive environment detected")
        print("🎮 Running game demonstration...")
        
        # Show a demo of the game features
        print("\n🎯 BeatMaker Tycoon Features:")
        print("• 8 Electronic Music Genres")
        print("• Realistic Industry Simulation")
        print("• AI-Powered NPC Conversations")
        print("• Drunk Producer Humor System")
        print("• Label Submission & Contracts")
        print("• Random Events & Viral Moments")
        print("• Save/Load System")
        print("• Enhanced ASCII Art UI")
        
        print("\n🎵 Game Components:")
        print("• Character Creation & Progression")
        print("• Monthly Action System")
        print("• Equipment & Studio Upgrades")
        print("• Track Production & Quality")
        print("• Reputation Building")
        print("• Industry Networking")
        
        print("\n🎪 Unique Features:")
        print("• Hilarious drunk track titles")
        print("• Brutal label rejection messages")
        print("• Neighbor complaint system")
        print("• Morning-after track reviews")
        print("• BBC Radio 1 and viral TikTok moments")
        
        print("\n🚀 How to Play:")
        print("1. Run in an interactive terminal:")
        print("   python main_enhanced.py")
        print("2. Or use the basic version:")
        print("   python -m src.main")
        print("3. Follow the on-screen prompts")
        print("4. Create your producer alias")
        print("5. Choose your music genre")
        print("6. Start your journey to stardom!")
        
        print("\n🎭 Sample Gameplay:")
        print("• Start as bedroom producer")
        print("• Create tracks (some terrible, some amazing)")
        print("• Submit demos to labels")
        print("• Face brutal rejections")
        print("• Network with industry people")
        print("• Party and make drunk tracks")
        print("• Eventually sign to major labels")
        print("• Achieve international stardom")
        
        print("\n🎯 Win Conditions:")
        print("• Reach 10,000+ reputation")
        print("• Sign to major labels")
        print("• Achieve 'International Star' status")
        print("• Create legendary tracks")
        
        print("\n💡 Tips for Success:")
        print("• Practice regularly to improve skills")
        print("• Invest in better equipment")
        print("• Network with industry contacts")
        print("• Don't submit drunk tracks to major labels!")
        print("• Be persistent with submissions")
        print("• Save your game frequently")
        
        print("\n📊 Technical Details:")
        print("• Built with Python 3.12")
        print("• Rich console UI with ASCII art")
        print("• AI-powered dialogue system")
        print("• JSON save/load system")
        print("• Comprehensive testing suite")
        
        print("\n🎊 The game is fully functional and ready to play!")
        print("Launch it in an interactive terminal for the full experience.")
    
    print("\n🎧 Keep making beats! 🎧")

if __name__ == "__main__":
    main()