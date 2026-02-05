#!/usr/bin/env python3
"""
Game Launcher & System Check
Ye script game ko launch karta hai aur pehle system check karta hai
"""

import sys
import os

def print_banner():
    """Game banner print karo"""
    banner = """
    ╔══════════════════════════════════════╗
    ║      🚗 RACING GAME 🚗              ║
    ║                                      ║
    ║   Professional 2D Racing Game        ║
    ║   Made with Python & Pygame          ║
    ╚══════════════════════════════════════╝
    """
    print(banner)

def check_python_version():
    """Python version check karo"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.7+)")
        return False

def check_pygame():
    """Pygame installation check karo"""
    print("🔍 Checking Pygame...")
    try:
        import pygame
        print(f"   ✅ Pygame {pygame.version.ver}")
        return True
    except ImportError:
        print("   ❌ Pygame not installed")
        print("\n   Install with: pip3 install pygame")
        return False

def check_files():
    """Required files check karo"""
    print("🔍 Checking game files...")
    
    required_files = ['racing_game.py', 'README.md']
    required_dirs = ['images', 'sounds']
    
    all_good = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} not found")
            all_good = False
    
    for dir in required_dirs:
        if os.path.exists(dir):
            files_count = len([f for f in os.listdir(dir) if os.path.isfile(os.path.join(dir, f))])
            print(f"   ✅ {dir}/ ({files_count} files)")
        else:
            print(f"   ❌ {dir}/ not found")
            all_good = False
    
    return all_good

def check_images():
    """Image files check karo"""
    print("🔍 Checking images...")
    
    images = [
        'images/player_car.png',
        'images/obstacle_car_blue.png',
        'images/obstacle_car_yellow.png',
        'images/obstacle_car_green.png'
    ]
    
    found = 0
    for img in images:
        if os.path.exists(img):
            found += 1
    
    print(f"   ✅ {found}/{len(images)} car images found")
    if found < len(images):
        print("   💡 Run create_images.py to generate missing images")
    
    return found > 0

def check_sounds():
    """Sound files check karo (optional)"""
    print("🔍 Checking sounds (optional)...")
    
    if not os.path.exists('sounds'):
        print("   ⚠️  sounds/ folder not found")
        return
    
    sound_files = [f for f in os.listdir('sounds') if f.endswith('.mp3') or f.endswith('.wav')]
    
    if len(sound_files) > 0:
        print(f"   ✅ {len(sound_files)} sound files found")
    else:
        print("   ⚠️  No sound files (game will work without them)")
        print("   💡 See SOUND_SETUP.md for adding sounds")

def show_controls():
    """Game controls dikhao"""
    print("\n" + "="*50)
    print("🎮 CONTROLS:")
    print("="*50)
    print("   A / ←        Move Left")
    print("   D / →        Move Right")
    print("   ENTER        Start Game")
    print("   R            Restart")
    print("   ESC          Quit")
    print("="*50)

def main():
    """Main function"""
    print_banner()
    print()
    
    # System checks
    checks_passed = True
    
    if not check_python_version():
        checks_passed = False
    print()
    
    if not check_pygame():
        checks_passed = False
        print("\n❌ Cannot start game without Pygame!")
        print("   Install: pip3 install pygame")
        return
    print()
    
    if not check_files():
        checks_passed = False
    print()
    
    if not check_images():
        print("   ⚠️  Warning: Few images missing, but game will still work!")
    print()
    
    check_sounds()
    print()
    
    # Show controls
    show_controls()
    print()
    
    # Launch game
    if checks_passed:
        print("✨ All checks passed! Starting game...\n")
        print("="*50)
        print()
        
        # Import and run game
        try:
            import racing_game
            # Game will run automatically when imported
        except KeyboardInterrupt:
            print("\n\n👋 Game closed by user")
        except Exception as e:
            print(f"\n❌ Error running game: {e}")
            print("\nCheck the error message above and try again.")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("\n💡 Quick fixes:")
        print("   - Install pygame: pip3 install pygame")
        print("   - Run create_images.py if images missing")

if __name__ == "__main__":
    main()
