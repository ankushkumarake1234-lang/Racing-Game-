"""
Image Generator Script
======================
Agar generated images nahi hain, toh ye script simple colored car images banata hai
Run this if you don't have the obstacle car images
"""

import pygame
import sys

# Initialize Pygame
pygame.init()

# Car dimensions
CAR_WIDTH = 50
CAR_HEIGHT = 80

def create_car_image(color, filename, add_stripe=True):
    """
    Simple car image banata hai
    color: RGB tuple
    filename: Save karne ka path
    add_stripe: White stripe add karna hai ya nahi
    """
    # Create surface with transparency
    surface = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
    
    # Main car body
    pygame.draw.rect(surface, color, (0, 0, CAR_WIDTH, CAR_HEIGHT), border_radius=10)
    
    # Add details
    if add_stripe:
        # White stripe in middle
        pygame.draw.rect(surface, (255, 255, 255), 
                        (CAR_WIDTH//2 - 5, 0, 10, CAR_HEIGHT))
    
    # Black windows
    window_color = (50, 50, 50)
    # Front window
    pygame.draw.rect(surface, window_color, 
                    (10, 15, CAR_WIDTH-20, 15), border_radius=3)
    # Rear window
    pygame.draw.rect(surface, window_color, 
                    (10, CAR_HEIGHT-30, CAR_WIDTH-20, 15), border_radius=3)
    
    # Lights (yellow dots)
    pygame.draw.circle(surface, (255, 255, 100), (15, 5), 3)
    pygame.draw.circle(surface, (255, 255, 100), (CAR_WIDTH-15, 5), 3)
    
    # Red tail lights
    pygame.draw.circle(surface, (255, 0, 0), (15, CAR_HEIGHT-5), 3)
    pygame.draw.circle(surface, (255, 0, 0), (CAR_WIDTH-15, CAR_HEIGHT-5), 3)
    
    # Black outline
    pygame.draw.rect(surface, (0, 0, 0), (0, 0, CAR_WIDTH, CAR_HEIGHT), 2, border_radius=10)
    
    # Save image
    pygame.image.save(surface, filename)
    print(f"✅ Created: {filename}")

def main():
    print("🎨 Creating car images...\n")
    
    # Create obstacle cars if they don't exist
    import os
    
    cars_to_create = [
        ((255, 255, 0), 'images/obstacle_car_yellow.png', False),  # Yellow
        ((0, 200, 0), 'images/obstacle_car_green.png', False),     # Green
        ((255, 165, 0), 'images/obstacle_car_orange.png', True),   # Orange (bonus)
    ]
    
    for color, filename, stripe in cars_to_create:
        if not os.path.exists(filename):
            create_car_image(color, filename, stripe)
        else:
            print(f"⏭️  Skipped: {filename} (already exists)")
    
    print("\n✨ All images created successfully!")
    print("🎮 You can now run racing_game.py")
    
    pygame.quit()

if __name__ == "__main__":
    main()
