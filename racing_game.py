"""
🚗 RACING GAME 🚗
=================
Expert Python Game Developer - Complete 2D Racing Game
Created using Python and Pygame

Hinglish Explanation:
- Ye ek complete racing game hai jisme player apni car ko control karta hai
- Obstacles se bachte hue jitna zyada distance cover karo, utna zyada score milega
- Speed gradually badhti hai aur game harder hota jata hai
"""

import pygame
import random
import sys
import os

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# ========================
# GAME CONSTANTS
# ========================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors (RGB format)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
GRAY = (50, 50, 50)
DARK_GRAY = (30, 30, 30)

# Road settings
ROAD_WIDTH = 400
ROAD_X = (SCREEN_WIDTH - ROAD_WIDTH) // 2
LANE_WIDTH = ROAD_WIDTH // 3

# Car settings
CAR_WIDTH = 50
CAR_HEIGHT = 80

# Game settings
INITIAL_SPEED = 5
MAX_SPEED = 15
SPEED_INCREMENT = 0.01
OBSTACLE_SPAWN_RATE = 60  # frames

# ========================
# PLAYER CAR CLASS
# ========================
class PlayerCar:
    """
    Player ki car class
    - Player left/right move kar sakta hai
    - Car road boundaries ke andar rehti hai
    """
    def __init__(self):
        self.width = CAR_WIDTH
        self.height = CAR_HEIGHT
        self.x = SCREEN_WIDTH // 2 - self.width // 2
        self.y = SCREEN_HEIGHT - self.height - 50
        self.speed = 7
        self.image = None
        self.load_image()
    
    def load_image(self):
        """Load player car image or create a default rectangle"""
        try:
            img = pygame.image.load('images/player_car.png')
            self.image = pygame.transform.scale(img, (self.width, self.height))
        except:
            # Agar image nahi mili toh default red rectangle banao
            self.image = pygame.Surface((self.width, self.height))
            self.image.fill(RED)
            # Add white stripe for visual appeal
            pygame.draw.rect(self.image, WHITE, (self.width//2 - 5, 0, 10, self.height))
    
    def move_left(self):
        """Car ko left move karo (road ke andar)"""
        self.x -= self.speed
        # Left boundary check
        if self.x < ROAD_X:
            self.x = ROAD_X
    
    def move_right(self):
        """Car ko right move karo (road ke andar)"""
        self.x += self.speed
        # Right boundary check
        if self.x > ROAD_X + ROAD_WIDTH - self.width:
            self.x = ROAD_X + ROAD_WIDTH - self.width
    
    def draw(self, screen):
        """Car ko screen pe draw karo"""
        screen.blit(self.image, (self.x, self.y))
    
    def get_rect(self):
        """Collision detection ke liye rectangle return karo"""
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ========================
# OBSTACLE CAR CLASS
# ========================
class ObstacleCar:
    """
    Obstacle car class
    - Ye cars upar se neeche aati hain
    - Player ko in se bachna hai
    """
    def __init__(self, speed):
        self.width = CAR_WIDTH
        self.height = CAR_HEIGHT
        # Random lane mein spawn karo
        lane = random.randint(0, 2)
        self.x = ROAD_X + lane * LANE_WIDTH + (LANE_WIDTH - self.width) // 2
        self.y = -self.height
        self.speed = speed + random.uniform(-1, 2)
        self.color = random.choice([BLUE, YELLOW, GREEN, (255, 165, 0)])  # Orange
        self.image = None
        self.load_image()
    
    def load_image(self):
        """Load obstacle car image or create a default rectangle"""
        try:
            # Try to load different obstacle images
            images = ['images/obstacle_car_blue.png', 'images/obstacle_car_yellow.png', 
                     'images/obstacle_car_green.png']
            img_path = random.choice(images)
            img = pygame.image.load(img_path)
            self.image = pygame.transform.scale(img, (self.width, self.height))
        except:
            # Default colored rectangle
            self.image = pygame.Surface((self.width, self.height))
            self.image.fill(self.color)
            # Add black outline
            pygame.draw.rect(self.image, BLACK, (0, 0, self.width, self.height), 2)
    
    def update(self):
        """Obstacle ko neeche move karo"""
        self.y += self.speed
    
    def draw(self, screen):
        """Obstacle ko screen pe draw karo"""
        screen.blit(self.image, (self.x, self.y))
    
    def is_off_screen(self):
        """Check karo ki obstacle screen se bahar chala gaya hai"""
        return self.y > SCREEN_HEIGHT
    
    def get_rect(self):
        """Collision detection ke liye rectangle return karo"""
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ========================
# ROAD CLASS
# ========================
class Road:
    """
    Scrolling road effect
    - Road neeche ki taraf scroll hoti hai
    - Lane dividers animated hain
    """
    def __init__(self):
        self.y1 = 0
        self.y2 = -SCREEN_HEIGHT
        self.line_height = 40
        self.line_gap = 20
    
    def update(self, speed):
        """Road ko scroll karo"""
        self.y1 += speed
        self.y2 += speed
        
        # Reset positions for seamless scrolling
        if self.y1 >= SCREEN_HEIGHT:
            self.y1 = -SCREEN_HEIGHT
        if self.y2 >= SCREEN_HEIGHT:
            self.y2 = -SCREEN_HEIGHT
    
    def draw(self, screen):
        """Road aur lane dividers draw karo"""
        # Draw grass on sides
        screen.fill(GREEN)
        
        # Draw road
        pygame.draw.rect(screen, GRAY, (ROAD_X, 0, ROAD_WIDTH, SCREEN_HEIGHT))
        
        # Draw lane dividers (animated white dashed lines)
        for y_pos in [self.y1, self.y2]:
            current_y = y_pos
            while current_y < SCREEN_HEIGHT:
                # Left lane divider
                pygame.draw.rect(screen, WHITE, 
                               (ROAD_X + LANE_WIDTH, current_y, 5, self.line_height))
                # Right lane divider
                pygame.draw.rect(screen, WHITE, 
                               (ROAD_X + 2 * LANE_WIDTH, current_y, 5, self.line_height))
                current_y += self.line_height + self.line_gap


# ========================
# SOUND MANAGER
# ========================
class SoundManager:
    """
    Game sounds aur voice audio manage karta hai
    - Engine sound, collision sound, etc.
    - Voice announcements
    """
    def __init__(self):
        self.sounds = {}
        self.load_sounds()
    
    def load_sounds(self):
        """Load all sound effects and voice audio"""
        sound_files = {
            'engine': 'sounds/engine.mp3',
            'collision': 'sounds/collision.mp3',
            'speed_up': 'sounds/speed_up.mp3',
            'game_over': 'sounds/game_over.mp3',
            'voice_speed_up': 'sounds/voice_speed_up.mp3',
            'voice_crash': 'sounds/voice_crash.mp3',
            'voice_game_over': 'sounds/voice_game_over.mp3'
        }
        
        for name, path in sound_files.items():
            try:
                self.sounds[name] = pygame.mixer.Sound(path)
            except:
                print(f"Warning: Could not load {path}")
                self.sounds[name] = None
    
    def play(self, sound_name):
        """Play a sound effect"""
        if sound_name in self.sounds and self.sounds[sound_name]:
            self.sounds[sound_name].play()
    
    def stop(self, sound_name):
        """Stop a sound effect"""
        if sound_name in self.sounds and self.sounds[sound_name]:
            self.sounds[sound_name].stop()


# ========================
# GAME CLASS
# ========================
class RacingGame:
    """
    Main game class - sab kuch yahan manage hota hai
    - Game state (START, PLAYING, GAME_OVER)
    - Score, speed, level tracking
    - Collision detection
    """
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🚗 Racing Game 🚗")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        
        # Game objects
        self.player = None
        self.obstacles = []
        self.road = Road()
        self.sound_manager = SoundManager()
        
        # Game state
        self.game_state = "START"  # START, PLAYING, GAME_OVER
        self.score = 0
        self.high_score = self.load_high_score()
        self.speed = INITIAL_SPEED
        self.level = 1
        self.health = 100
        self.frame_count = 0
        
        # For speed announcements
        self.last_level = 1
    
    def load_high_score(self):
        """High score file se load karo"""
        try:
            with open('high_score.txt', 'r') as f:
                return int(f.read())
        except:
            return 0
    
    def save_high_score(self):
        """High score file mein save karo"""
        try:
            with open('high_score.txt', 'w') as f:
                f.write(str(self.high_score))
        except:
            print("Could not save high score")
    
    def reset_game(self):
        """Game ko reset karo (naya game start karne ke liye)"""
        self.player = PlayerCar()
        self.obstacles = []
        self.score = 0
        self.speed = INITIAL_SPEED
        self.level = 1
        self.health = 100
        self.frame_count = 0
        self.last_level = 1
        self.game_state = "PLAYING"
    
    def spawn_obstacle(self):
        """Naya obstacle spawn karo"""
        obstacle = ObstacleCar(self.speed)
        self.obstacles.append(obstacle)
    
    def check_collision(self):
        """Player aur obstacles ke beech collision check karo"""
        player_rect = self.player.get_rect()
        for obstacle in self.obstacles:
            if player_rect.colliderect(obstacle.get_rect()):
                return True
        return False
    
    def update_speed_and_level(self):
        """
        Speed aur level ko update karo
        - Score ke saath speed badhti hai
        - Har 1000 points pe level up
        """
        # Gradually increase speed
        if self.speed < MAX_SPEED:
            self.speed += SPEED_INCREMENT
        
        # Level calculation
        new_level = (self.score // 1000) + 1
        if new_level > self.level:
            self.level = new_level
            self.sound_manager.play('speed_up')
            self.sound_manager.play('voice_speed_up')
    
    def draw_start_screen(self):
        """Start screen draw karo"""
        self.screen.fill(DARK_GRAY)
        
        # Title
        title = self.font_large.render("🚗 RACING GAME 🚗", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        # Instructions
        instructions = [
            "CONTROLS:",
            "A / LEFT ARROW - Move Left",
            "D / RIGHT ARROW - Move Right",
            "ESC - Quit Game",
            "",
            f"HIGH SCORE: {self.high_score}",
            "",
            "Press ENTER to Start"
        ]
        
        y = 250
        for line in instructions:
            if line == "CONTROLS:" or "HIGH SCORE" in line:
                text = self.font_small.render(line, True, GREEN)
            elif line == "Press ENTER to Start":
                text = self.font_medium.render(line, True, RED)
            else:
                text = self.font_small.render(line, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y))
            self.screen.blit(text, text_rect)
            y += 40
    
    def draw_game_screen(self):
        """Main game screen draw karo"""
        # Draw road and player
        self.road.draw(self.screen)
        
        # Draw obstacles
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
        
        # Draw player
        self.player.draw(self.screen)
        
        # Draw HUD (Heads-Up Display)
        self.draw_hud()
    
    def draw_hud(self):
        """
        HUD draw karo (Score, Speed, Level, Health)
        - Top pe sab information dikhti hai
        """
        # Score
        score_text = self.font_small.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Speed
        speed_text = self.font_small.render(f"Speed: {int(self.speed)}", True, YELLOW)
        self.screen.blit(speed_text, (10, 50))
        
        # Level
        level_text = self.font_small.render(f"Level: {self.level}", True, GREEN)
        self.screen.blit(level_text, (10, 90))
        
        # Health bar
        health_text = self.font_small.render("Health:", True, RED)
        self.screen.blit(health_text, (SCREEN_WIDTH - 200, 10))
        
        # Health bar background
        pygame.draw.rect(self.screen, DARK_GRAY, (SCREEN_WIDTH - 200, 50, 180, 30))
        # Health bar (green)
        health_width = int(180 * (self.health / 100))
        pygame.draw.rect(self.screen, GREEN, (SCREEN_WIDTH - 200, 50, health_width, 30))
        # Health bar border
        pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH - 200, 50, 180, 30), 2)
    
    def draw_game_over_screen(self):
        """Game over screen draw karo"""
        self.screen.fill(DARK_GRAY)
        
        # Game Over text
        game_over = self.font_large.render("GAME OVER!", True, RED)
        game_over_rect = game_over.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(game_over, game_over_rect)
        
        # Final score
        final_score = self.font_medium.render(f"Final Score: {self.score}", True, YELLOW)
        final_score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, 250))
        self.screen.blit(final_score, final_score_rect)
        
        # High score
        if self.score > self.high_score:
            new_high = self.font_small.render("🎉 NEW HIGH SCORE! 🎉", True, GREEN)
            new_high_rect = new_high.get_rect(center=(SCREEN_WIDTH // 2, 320))
            self.screen.blit(new_high, new_high_rect)
        else:
            high_score_text = self.font_small.render(f"High Score: {self.high_score}", True, WHITE)
            high_score_rect = high_score_text.get_rect(center=(SCREEN_WIDTH // 2, 320))
            self.screen.blit(high_score_text, high_score_rect)
        
        # Restart instructions
        restart = self.font_medium.render("Press R to Restart", True, GREEN)
        restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, 400))
        self.screen.blit(restart, restart_rect)
        
        quit_text = self.font_small.render("Press ESC to Quit", True, WHITE)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH // 2, 460))
        self.screen.blit(quit_text, quit_rect)
    
    def handle_input(self):
        """Keyboard input handle karo"""
        keys = pygame.key.get_pressed()
        
        if self.game_state == "PLAYING":
            # Player movement
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.player.move_left()
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.player.move_right()
    
    def update_game(self):
        """Game state update karo (main game loop logic)"""
        if self.game_state == "PLAYING":
            self.frame_count += 1
            
            # Update road animation
            self.road.update(self.speed)
            
            # Spawn obstacles
            if self.frame_count % OBSTACLE_SPAWN_RATE == 0:
                self.spawn_obstacle()
            
            # Update obstacles
            for obstacle in self.obstacles[:]:
                obstacle.update()
                
                # Remove off-screen obstacles and increase score
                if obstacle.is_off_screen():
                    self.obstacles.remove(obstacle)
                    self.score += 10
            
            # Check collision
            if self.check_collision():
                self.health -= 50  # Reduce health
                self.sound_manager.play('collision')
                self.sound_manager.play('voice_crash')
                
                # Remove the collided obstacle
                for obstacle in self.obstacles[:]:
                    if self.player.get_rect().colliderect(obstacle.get_rect()):
                        self.obstacles.remove(obstacle)
                        break
                
                # Game over if health is zero
                if self.health <= 0:
                    self.game_state = "GAME_OVER"
                    self.sound_manager.play('game_over')
                    self.sound_manager.play('voice_game_over')
                    
                    # Update high score
                    if self.score > self.high_score:
                        self.high_score = self.score
                        self.save_high_score()
            
            # Update speed and level
            self.update_speed_and_level()
            
            # Increase score with time
            if self.frame_count % 30 == 0:  # Every 0.5 seconds at 60 FPS
                self.score += 1
    
    def run(self):
        """Main game loop"""
        running = True
        
        while running:
            self.clock.tick(FPS)
            
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    
                    if event.key == pygame.K_RETURN and self.game_state == "START":
                        self.reset_game()
                    
                    if event.key == pygame.K_r and self.game_state == "GAME_OVER":
                        self.reset_game()
            
            # Handle continuous input
            self.handle_input()
            
            # Update game
            self.update_game()
            
            # Draw based on game state
            if self.game_state == "START":
                self.draw_start_screen()
            elif self.game_state == "PLAYING":
                self.draw_game_screen()
            elif self.game_state == "GAME_OVER":
                self.draw_game_over_screen()
            
            # Update display
            pygame.display.flip()
        
        pygame.quit()
        sys.exit()


# ========================
# MAIN ENTRY POINT
# ========================
if __name__ == "__main__":
    # Create directories if they don't exist
    os.makedirs('images', exist_ok=True)
    os.makedirs('sounds', exist_ok=True)
    
    # Start the game
    game = RacingGame()
    game.run()
