import os

import pygame

# Settings
base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
images_dir = os.path.join(base_path, "images")
player_path = os.path.join(images_dir, "Player.png")
backup_path = os.path.join(images_dir, "Player.png.bak")

# Ensure images directory exists
os.makedirs(images_dir, exist_ok=True)

# Backup existing player image if present and not already backed up
if os.path.exists(player_path) and not os.path.exists(backup_path):
    os.replace(player_path, backup_path)
    print("Backed up existing Player.png -> Player.png.bak")

# Initialize pygame
pygame.init()

# Create a larger surface and draw a clean 3-circle cartoon snowman
W, H = 240, 240
surf = pygame.Surface((W, H), pygame.SRCALPHA)
surf.fill((0, 0, 0, 0))  # transparent

# Colors
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
ORANGE = (255, 140, 0)
RED = (200, 20, 30)
BROWN = (100, 60, 40)

# Radii for the three circles (proportionally stacked)
bottom_r = 75
middle_r = 52
top_r = 34

center_x = W // 2
bottom_y = H - bottom_r - 10
middle_y = bottom_y - bottom_r - middle_r + 18
top_y = middle_y - middle_r - top_r + 12

# Draw bottom, middle, top
pygame.draw.circle(surf, WHITE, (center_x, bottom_y), bottom_r)
pygame.draw.circle(surf, WHITE, (center_x, middle_y), middle_r)
pygame.draw.circle(surf, WHITE, (center_x, top_y), top_r)

# Subtle outline for readability
pygame.draw.circle(surf, (220, 220, 220), (center_x, bottom_y), bottom_r, 2)
pygame.draw.circle(surf, (220, 220, 220), (center_x, middle_y), middle_r, 2)
pygame.draw.circle(surf, (220, 220, 220), (center_x, top_y), top_r, 2)

# Eyes
eye_offset_x = 8
eye_y = top_y - 4
pygame.draw.circle(surf, BLACK, (center_x - eye_offset_x, eye_y), 4)
pygame.draw.circle(surf, BLACK, (center_x + eye_offset_x, eye_y), 4)

# Smile (dots)
for i, dx in enumerate([-12, -6, 0, 6, 12]):
    pygame.draw.circle(surf, BLACK, (center_x + dx, top_y + 8 + (i % 2)), 2)

# Carrot nose
nose = [
    (center_x + 2, top_y + 2),
    (center_x + 24, top_y + 6),
    (center_x + 2, top_y + 10),
]
pygame.draw.polygon(surf, ORANGE, nose)

# Buttons on middle and bottom
pygame.draw.circle(surf, BLACK, (center_x, middle_y), 5)
pygame.draw.circle(surf, BLACK, (center_x, middle_y + 18), 5)
pygame.draw.circle(surf, BLACK, (center_x, bottom_y - 10), 6)

# Scarf wrapped around the neck (middle/top junction)
scarf_y = int(middle_y - middle_r / 2) + 6
pygame.draw.rect(surf, RED, (center_x - middle_r - 6, scarf_y, middle_r * 2 + 12, 14))
# scarf tail
pygame.draw.rect(surf, RED, (center_x + 8, scarf_y + 10, 18, 28))

# Simple top hat
hat_w = 70
hat_h = 14
hat_brim_h = 8
pygame.draw.rect(
    surf, BLACK, (center_x - hat_w // 2, top_y - top_r - hat_h, hat_w, hat_h)
)
pygame.draw.rect(
    surf,
    BLACK,
    (center_x - hat_w // 2 - 10, top_y - top_r - hat_h + hat_h, hat_w + 20, hat_brim_h),
)

# Arms (twig-like)
pygame.draw.line(
    surf,
    BROWN,
    (center_x - middle_r + 6, middle_y - 6),
    (center_x - middle_r - 40, middle_y - 40),
    4,
)
pygame.draw.line(
    surf,
    BROWN,
    (center_x + middle_r - 6, middle_y - 6),
    (center_x + middle_r + 40, middle_y - 34),
    4,
)

# Slight shadow under base
pygame.draw.ellipse(
    surf,
    (0, 0, 0, 40),
    (center_x - bottom_r, bottom_y + bottom_r - 10, bottom_r * 2, 20),
)

# Scale down to player size used in game
PLAYER_WIDTH = 25
PLAYER_HEIGHT = 50
small = pygame.transform.smoothscale(surf, (PLAYER_WIDTH, PLAYER_HEIGHT))

# Save as PNG
pygame.image.save(small, player_path)
print(f"Generated improved snowman player image at {player_path}")

pygame.quit()
