# Importing libraries and modules
import pygame
import sys
import random

# Variables
WIDTH, HEIGHT = 800, 600  # Width and height of window
BALL_RADIUS = 20          # Radius of ball
PLATFORM_WIDTH, PLATFORM_HEIGHT = 100, 10  # Width and height of platform
FSP = 60                  # Frames per second - controls how fast the game will be

# Colour variables
BLACK      = (0,   0,   0)
WHITE      = (255, 255, 255)
RED        = (255, 0,   0)
YELLOW     = (255, 255, 0)
ORANGE     = (255, 165, 0)
LIGHT_BLUE = (173, 216, 230)

# More variables
ball_pos       = [WIDTH // 2, HEIGHT // 2] # Ball position is centre of window
ball_speed     = [random.uniform(2, 4), random.uniform(2, 4)] # Randomized ball speed
platform_pos   = [WIDTH // 2 - PLATFORM_WIDTH // 2, HEIGHT - PLATFORM_HEIGHT - 10] # Platform position
platform_speed = 10 # Platform speed
current_level  = 1 # Current level
score          = 0 # Score
lives          = 3 # Lives
platform_colour = ORANGE # Orange platform colour

# Initialises pygame
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))  # Sets window dimensions
pygame.display.set_caption("Ball bounce")          # Sets title
font = pygame.font.Font(None, 36)                  # Sets font type and size
clock = pygame.time.Clock()                        # Clock to control frame rate

def start_screen():
    screen.fill(BLACK) # Black window colour
    show_text_on_screen("Bouncing Ball Game", 50, HEIGHT // 4) # Text and position
    show_text_on_screen("Press any key to start...", 30, HEIGHT // 3) # Text and position
    show_text_on_screen("Move the platform with arrow keys...", 30, HEIGHT // 2) # Text and position
    pygame.display.flip() # Updates window
    wait_for_key() # Waits for an event key before updating

def game_over_screen():
    screen.fill(BLACK) # Black window colour
    show_text_on_screen("Game Over", 50, HEIGHT // 3) # Text and position
    show_text_on_screen(f"Your final score: {score}", 30, HEIGHT // 2) # Text and position
    show_text_on_screen("Press any key to restart...", 30, HEIGHT * 2 // 3) # Text and position
    pygame.display.flip() # Updates window
    wait_for_key() # Waits for an event key before updating

def victory_screen():
    screen.fill(BLACK) # Black window colour
    show_text_on_screen("Congratulations!", 50, HEIGHT // 3) # Text and position
    show_text_on_screen(f"You've won with a score of {score}", 30, HEIGHT // 2) # Text and position
    show_text_on_screen("Press any key to exit...", 20, HEIGHT * 2 // 3) # Text and position
    pygame.display.flip() # Updates window
    wait_for_key() # Waits for an event key before updating

def wait_for_key():
    waiting = True  # Keep looping until a key is pressed
    while waiting:
        for event in pygame.event.get():
            # If the window close button (X) is clicked, exit window
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit() # Stops pygame from running while window is closed
            # If any key is pressed, stop waiting and continue
            elif event.type == pygame.KEYDOWN:
                waiting = False

def show_text_on_screen(text, font_size, y_position):
    text_font = pygame.font.Font(None, font_size) # Create a Font object (None = default font, font_size = size in pixels)
    text_render = text_font.render(text, True, WHITE) # Render the text into a new Surface (True = anti-aliasing(smoother text), WHITE = text color)
    text_rect = text_render.get_rect(center=(WIDTH // 2, y_position)) # Get a rectangle for positioning the text
    screen.blit(text_render, text_rect) # Draw (blit) the text surface onto the main screen at the rect’s position

def change_platform_color():
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


start_screen()
game_running = True

while game_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False

    keys = pygame.key.get_pressed()

    # Moves the platform
    platform_pos[0] += (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * platform_speed 
    platform_pos[1] += (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * platform_speed

    # Ensure the platform stays within the screen boundaries
    platform_pos[0] = max(0, min(platform_pos[0], WIDTH - PLATFORM_WIDTH))
    platform_pos[1] = max(0, min(platform_pos[1], HEIGHT - PLATFORM_HEIGHT))

    # Move the ball
    ball_pos[0] += ball_speed[0]
    ball_pos[1] += ball_speed[1]

    # Bounce off the walls
    if ball_pos[0] - BALL_RADIUS <= 0 or ball_pos[0] + BALL_RADIUS >= WIDTH:
        ball_speed[0] = -ball_speed[0]
    if ball_pos[1] - BALL_RADIUS <= 0:
        ball_speed[1] = -ball_speed[1]

    # Check if the ball hits the platform
    px, py = platform_pos
    if (px <= ball_pos[0] <= px + PLATFORM_WIDTH
        and py <= ball_pos[1] + BALL_RADIUS <= py + PLATFORM_HEIGHT):
        ball_speed[1] = -ball_speed[1]
        score += 1

    # Check if the player advances to the next level
    if score >= current_level * 5:
        current_level += 1
        ball_pos = [WIDTH // 2, HEIGHT // 2]
        ball_speed = [random.uniform(2, 4), random.uniform(2, 4)]
        platform_colour = change_platform_color()

    # Check if the ball falls off the screen
    if ball_pos[1] - BALL_RADIUS >= HEIGHT:
        lives -= 1
        if lives == 0:
            game_over_screen()
            start_screen()
            score = 0
            lives = 3
            current_level = 1
        ball_pos = [WIDTH // 2, HEIGHT // 2]
        ball_speed = [random.uniform(2, 4), random.uniform(2, 4)]

    # Clear the screen
    screen.fill(BLACK)

    # Draw the ball
    pygame.draw.circle(screen, WHITE, (int(ball_pos[0]), int(ball_pos[1])), BALL_RADIUS)

    # Draw the platform
    pygame.draw.rect(
        screen,
        platform_colour,
        (int(platform_pos[0]), int(platform_pos[1]), PLATFORM_WIDTH, PLATFORM_HEIGHT)
    )

    # Display HUD
    info_y = 10
    spacing = 150

    score_text = font.render(f"Score: {score}", True, WHITE)
    score_rect = score_text.get_rect(topleft=(10, info_y))
    pygame.draw.rect(screen, ORANGE, score_rect.inflate(10, 5))
    screen.blit(score_text, score_rect)

    level_text = font.render(f"Level: {current_level}", True, WHITE)
    level_rect = level_text.get_rect(topleft=(score_rect.topright[0] + spacing, info_y))
    pygame.draw.rect(screen, LIGHT_BLUE, level_rect.inflate(10, 5))
    screen.blit(level_text, level_rect)

    lives_text = font.render(f"Lives: {lives}", True, WHITE)
    lives_rect = lives_text.get_rect(topleft=(level_rect.topright[0] + spacing, info_y))
    pygame.draw.rect(screen, RED, lives_rect.inflate(10, 5))
    screen.blit(lives_text, lives_rect)

    pygame.display.flip()
    clock.tick(FSP)

pygame.quit()
sys.exit()
