import pygame
import sys
from pygame.math import Vector2
from settings import cell_size, number_of_cells, offset, blue, purple, title_font, score_font
from game import Game

# Initialize screen and clock
screen = pygame.display.set_mode((2 * offset + cell_size * number_of_cells, 2 * offset + cell_size * number_of_cells))
pygame.display.set_caption("Retro Snake")
clock = pygame.time.Clock()

# Assets and Core Instance
game = Game()
food_surface = pygame.image.load("food.png")

# Custom Event Timer
snake_update = pygame.USEREVENT
pygame.time.set_timer(snake_update, 200)

# Main Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == snake_update:
            game.update()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if game.state == "STOPPED":
                game.state = "RUNNING"
            if event.key == pygame.K_UP and game.snake.direction != Vector2(0, 1):
                game.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_DOWN and game.snake.direction != Vector2(0, -1):
                game.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_LEFT and game.snake.direction != Vector2(1, 0):
                game.snake.direction = Vector2(-1, 0)
            if event.key == pygame.K_RIGHT and game.snake.direction != Vector2(-1, 0):
                game.snake.direction = Vector2(1, 0)

    # Drawing Sequence
    screen.fill(blue)
    pygame.draw.rect(
        screen,
        purple,
        (offset - 5, offset - 5, cell_size * number_of_cells + 10, cell_size * number_of_cells + 10),
        5
    )

    game.draw(screen, food_surface)

    title_surface = title_font.render("Retro Snake", True, purple)
    score_surface = score_font.render(str(game.score), True, purple)
    screen.blit(title_surface, (offset - 5, 20))
    screen.blit(score_surface, (offset - 5, offset + cell_size * number_of_cells + 10))

    pygame.display.update()
    clock.tick(60)