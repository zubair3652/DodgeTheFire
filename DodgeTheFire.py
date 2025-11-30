# Dodge the Fire Ball

import os
import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Get the base path whether running as script or bundled executable
base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))

# Constants
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
PLAYER_WIDTH = 25
PLAYER_HEIGHT = 50
FIREBALL_WIDTH = 20
FIREBALL_HEIGHT = 45
NUM_COLUMNS = 10
FIREBALL_DELAY = 10
FIREBALL_GAP = 2 * FIREBALL_HEIGHT  # Ensures there is atleast 1x fireball space

# Colors
WHITE = (255, 255, 255)

# Set up display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Dodge the Fire!")

# Clock to control the frame rate
clock = pygame.time.Clock()

# Load player image
player_path = os.path.join(base_path, "images", "Player.png")
player_image = pygame.image.load(player_path)
player_rect = player_image.get_rect()
player_rect.topleft = (SCREEN_WIDTH // 2 - PLAYER_WIDTH // 2, SCREEN_HEIGHT - PLAYER_HEIGHT)

# Load fireball image
fireball_path = os.path.join(base_path, "images", "FireBall.jpg")
fireball_image = pygame.image.load(fireball_path)

# Create a list to store fireball rectangles
fireballs = []

# Create a list to track fireball rectangles
last_fireballs = {}

# Initialize score
score = 0

# Player lives
lives = 3

font = pygame.font.Font(None, 36)

def spawn_fireball():
    column_width = (SCREEN_WIDTH - FIREBALL_WIDTH) // (NUM_COLUMNS - 1)
    column = random.randint(0, NUM_COLUMNS - 1) * column_width

    # Add a space between fireballs in the same column
    if column in last_fireballs and last_fireballs[column].top <= FIREBALL_GAP:
        last_fireball = last_fireballs[column]
        fireball_rect = pygame.Rect(column, last_fireball.top - FIREBALL_GAP, FIREBALL_WIDTH, FIREBALL_HEIGHT)
    else:
        fireball_rect = pygame.Rect(column, 0, FIREBALL_WIDTH, FIREBALL_HEIGHT)

    fireballs.append(fireball_rect)
    last_fireballs[column] = fireball_rect
    
def draw_text(text, color, x, y):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

# Variable to track the game's pause state
paused = False

# Main game loop
while lives > 0:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused

    if not paused:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_rect.left > 0:
            player_rect.move_ip(-5, 0)
        if keys[pygame.K_RIGHT] and player_rect.right < SCREEN_WIDTH:
            player_rect.move_ip(5, 0)
        if keys[pygame.K_UP] and player_rect.top > 0:
            player_rect.move_ip(0, -5)
        if keys[pygame.K_DOWN] and player_rect.bottom < SCREEN_HEIGHT:
            player_rect.move_ip(0, 5)

        # Spawn new fireball at a random column with delay
        if random.randint(1, FIREBALL_DELAY) == 1:
            spawn_fireball()

        # Move fireballs down
        for fireball_rect in fireballs:
            fireball_rect.move_ip(0, 5)

            # Check for collisions with the player
            if fireball_rect.colliderect(player_rect):
                lives -= 1
                print(f"Lives remaining: {lives}")

                # Remove the hit fireball
                fireballs.remove(fireball_rect)

                # Reset player position
                player_rect.topleft = (SCREEN_WIDTH // 2 - PLAYER_WIDTH // 2, SCREEN_HEIGHT - PLAYER_HEIGHT)
                
            # Check if fireball reaches the bottom
            if fireball_rect.top > SCREEN_HEIGHT:
                # Increment the score
                score += 1

            # Remove fireballs that go off the screen
            fireballs = [fireball_rect for fireball_rect in fireballs if fireball_rect.top <= SCREEN_HEIGHT]

    # Clear the screen
    screen.fill((0, 0, 0))

    # Draw player
    screen.blit(player_image, player_rect.topleft)

    # Draw fireballs
    for fireball_rect in fireballs:
        screen.blit(fireball_image, fireball_rect.topleft)

    # Draw the score
    draw_text(f"Score: {score}", WHITE, SCREEN_WIDTH - 150, 10)

    # Draw lives remaining
    draw_text(f"Lives: {lives}", WHITE, 10, 10)

    # Draw pause message if the game is paused
    if paused:
        draw_text("Paused", WHITE, SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2 - 25)

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(30)

# Game Over screen
screen.fill((0, 0, 0))
draw_text("Game Over!", WHITE, SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 50)
pygame.display.flip()

# Wait for a few seconds before exiting
pygame.time.delay(3000)

pygame.quit()
sys.exit()
