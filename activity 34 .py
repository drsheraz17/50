import pygame
import sys

# Initialize Pygame
pygame.init()

# Window size
screen = pygame.display.set_mode((640, 480))

# Set caption
pygame.display.set_caption("My first game screen")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Font for text
font = pygame.font.Font(None, 48)  # None = default font, 48 = size
text = font.render("Hello, Pygame!", True, BLACK)

# Rectangle (centered on the screen)
rect_width, rect_height = 200, 100
rect_x = (640 - rect_width) // 2
rect_y = (480 - rect_height) // 2
rect = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill(WHITE)

    # Draw rectangle
    pygame.draw.rect(screen, RED, rect)

    # Draw text
    screen.blit(text, (200, 50))

    # Update display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()
