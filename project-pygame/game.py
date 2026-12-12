
import pygame
import random
import math
import sys

pygame.init()

# Screen settings
WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Unicorn Dreamland")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("comicsansms", 28, bold=True)
big_font = pygame.font.SysFont("comicsansms", 48, bold=True)

# Colors
PINK = (255, 150, 210)
PURPLE = (180, 120, 255)
BLUE = (130, 200, 255)
WHITE = (255, 255, 255)
YELLOW = (255, 230, 80)
GREEN = (100, 220, 130)
DARK = (80, 50, 100)

GROUND = 470
WORLD_END = 3200

def make_text(text, font, color):
    return font.render(text, True, color)


def reset_game():
    global player, velocity, jumping
    global score, camera, world_distance
    global stars, obstacles, game_state

    player = pygame.Rect(110, GROUND - 65, 55, 65)
    velocity = 0
    jumping = False

    score = 0
    camera = 0
    world_distance = 0

    stars = [
        pygame.Rect(x, random.randint(300, 390), 22, 22)
        for x in range(350, WORLD_END - 250, 250)
    ]

    obstacles = [
        pygame.Rect(x, GROUND - 35, 40, 35)
        for x in range(550, WORLD_END - 200, 450)
    ]

    game_state = "PLAY"


def draw_unicorn(x, y):
    # Body
    pygame.draw.ellipse(
        screen, WHITE, (x, y + 25, 50, 28)
    )

    # Legs
    for leg_x in [x + 8, x + 35]:
        pygame.draw.line(
            screen, WHITE,
            (leg_x, y + 48),
            (leg_x, y + 62), 6
        )

    # Head
    pygame.draw.circle(
        screen, WHITE, (x + 48, y + 18), 18
    )

    # Ear
    pygame.draw.polygon(
        screen, PINK,
        [(x + 43, y + 3),
         (x + 48, y - 10),
         (x + 53, y + 5)]
    )

    # Magical horn
    pygame.draw.polygon(
        screen, YELLOW,
        [(x + 48, y + 3),
         (x + 59, y - 20),
         (x + 58, y + 9)]
    )

    # Mane
    pygame.draw.circle(
        screen, PURPLE, (x + 31, y + 12), 12
    )
    pygame.draw.circle(
        screen, PINK, (x + 25, y + 25), 9
    )

    # Eye
    pygame.draw.circle(
        screen, DARK, (x + 54, y + 16), 3
    )

    # Tail
    pygame.draw.circle(
        screen, PINK, (x - 2, y + 31), 10
    )


def draw_cloud(x, y):
    pygame.draw.circle(screen, WHITE, (x, y), 22)
    pygame.draw.circle(screen, WHITE, (x + 25, y - 8), 25)
    pygame.draw.circle(screen, WHITE, (x + 50, y), 20)


def draw_castle(x):
    pygame.draw.rect(
        screen, PURPLE, (x, GROUND - 120, 110, 120)
    )

    # Towers
    for tx in [x - 15, x + 75]:
        pygame.draw.rect(
            screen, PINK, (tx, GROUND - 150, 40, 150)
        )

        pygame.draw.polygon(
            screen, YELLOW,
            [(tx - 5, GROUND - 150),
             (tx + 20, GROUND - 190),
             (tx + 45, GROUND - 150)]
        )

    # Door
    pygame.draw.rect(
        screen, DARK, (x + 38, GROUND - 65, 35, 65)
    )


def draw_background():
    screen.fill((190, 220, 255))

    # Rainbow
    rainbow_colors = [
        (255, 100, 130),
        (255, 170, 90),
        (255, 240, 100),
        (100, 230, 150),
        (100, 190, 255),
        (170, 120, 255)
    ]

    for i, color in enumerate(rainbow_colors):
        pygame.draw.arc(
            screen, color,
            (280, 90 + i * 8, 350, 300 - i * 8),
            math.pi, 2 * math.pi, 10
        )

    # Clouds
    draw_cloud(100, 120)
    draw_cloud(500, 100)
    draw_cloud(760, 170)

    # Hills
    pygame.draw.ellipse(
        screen, (150, 230, 170),
        (-100, 400, 550, 180)
    )
    pygame.draw.ellipse(
        screen, (120, 210, 150),
        (400, 410, 650, 180)
    )

    # Ground
    pygame.draw.rect(
        screen, GREEN, (0, GROUND, WIDTH, HEIGHT - GROUND)
    )


reset_game()

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                if game_state == "PLAY" and not jumping:
                    velocity = -16
                    jumping = True

            if event.key == pygame.K_r:
                if game_state in ["WIN", "LOSE"]:
                    reset_game()

    if game_state == "PLAY":

        keys = pygame.key.get_pressed()

        # Move forward
        if keys[pygame.K_RIGHT]:
            world_distance += 4

        if keys[pygame.K_LEFT]:
            world_distance = max(0, world_distance - 3)

        world_distance = min(world_distance, WORLD_END - 100)

        camera = max(0, world_distance - 250)

        # Jump physics
        velocity += 0.7
        player.y += velocity

        if player.bottom >= GROUND:
            player.bottom = GROUND
            velocity = 0
            jumping = False

        # Draw background
        draw_background()

        # Draw unicorn
        draw_unicorn(player.x, player.y)

        # Draw stars
        for star in stars[:]:

            screen_x = star.x - camera

            pygame.draw.circle(
                screen, YELLOW,
                (screen_x + 11, star.y + 11), 13
            )

            pygame.draw.circle(
                screen, WHITE,
                (screen_x + 8, star.y + 7), 4
            )

            star_screen = pygame.Rect(
                screen_x, star.y, 22, 22
            )

            if player.colliderect(star_screen):
                stars.remove(star)
                score += 1

        # Draw obstacles
        for obstacle in obstacles:

            screen_x = obstacle.x - camera

            pygame.draw.polygon(
                screen, PURPLE,
                [(screen_x, GROUND),
                 (screen_x + 20, GROUND - 40),
                 (screen_x + 40, GROUND)]
            )

            obstacle_screen = pygame.Rect(
                screen_x, obstacle.y, 40, 40
            )

            if player.colliderect(obstacle_screen):
                game_state = "LOSE"

        # Draw castle
        castle_x = WORLD_END - camera
        if -150 < castle_x < WIDTH + 150:
            draw_castle(castle_x)

        # Score display
        screen.blit(
            make_text(f"Rainbow Stars: {score}/10",
                      font, DARK),
            (20, 20)
        )

        screen.blit(
            make_text("SPACE = JUMP | RIGHT = MOVE",
                      font, DARK),
            (20, 55)
        )

        # Win condition
        if world_distance >= WORLD_END - 100:
            if score >= 10:
                game_state = "WIN"
            else:
                world_distance = WORLD_END - 100

    # Game over screen
    if game_state == "LOSE":
        screen.fill((60, 40, 90))

        screen.blit(
            big_font.render("OH NO! UNICORN LOST!",
                            True, PINK),
            (150, 200)
        )

        screen.blit(
            font.render("Press R to play again",
                        True, WHITE),
            (300, 290)
        )

    # Winning screen
    if game_state == "WIN":
        screen.fill((180, 130, 255))

        screen.blit(
            big_font.render("MAGICAL WIN!",
                            True, YELLOW),
            (260, 200)
        )

        screen.blit(
            font.render("You saved the Rainbow Kingdom!",
                        True, WHITE),
            (220, 280)
        )

        screen.blit(
            font.render("Press R to play again",
                        True, WHITE),
            (300, 340)
        )

    pygame.display.update()

pygame.quit()
sys.exit()

