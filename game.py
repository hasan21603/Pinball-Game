import pygame
import random
# Initialize Pygame
pygame.init()

# Game window dimensions
WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Ball Game")

# Colors (in case images are not used)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# Circle (ball) properties
circle_radius = 20
circle_x = random.randint(circle_radius, WIDTH - circle_radius)
circle_y = 0
circle_speed = 5

# Rectangle (paddle) properties
rect_width = 70
rect_height = 20
rect_x = WIDTH // 2 - rect_width // 2
rect_y = HEIGHT - rect_height - 10
rect_speed = 7

# Score and missed counter
score = 0
missed = 0

# Font for displaying text
font = pygame.font.SysFont(None, 30)

# Game loop flag
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)  # 60 FPS

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and rect_x > 0:
        rect_x -= rect_speed
    if keys[pygame.K_RIGHT] and rect_x < WIDTH - rect_width:
        rect_x += rect_speed

    # Move the ball down
    circle_y += circle_speed

    # Check collision with paddle
    if (rect_y <= circle_y + circle_radius <= rect_y + rect_height) and (rect_x <= circle_x <= rect_x + rect_width):
        score += 1
        # Reset ball to top
        circle_x = random.randint(circle_radius, WIDTH - circle_radius)
        circle_y = 0

    # Check if ball missed
    elif circle_y > HEIGHT:
        missed += 1
        # Reset ball to top
        circle_x = random.randint(circle_radius, WIDTH - circle_radius)
        circle_y = 0

    # Draw everything
    screen.fill(BLACK)  # Background
    pygame.draw.circle(screen, RED, (circle_x, circle_y), circle_radius)  # Ball
    pygame.draw.rect(screen, BLUE, (rect_x, rect_y, rect_width, rect_height))  # Paddle

    # Display score and missed
    score_text = font.render(f"Score: {score}", True, WHITE)
    missed_text = font.render(f"Missed: {missed}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(missed_text, (10, 40))

    pygame.display.update()

# Game Over
print("Your score:", score)
print("Missed:", missed)
pygame.quit()
