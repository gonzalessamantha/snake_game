import pygame, sys
from pygame.math import Vector2

pygame.init()

white = (255,255,255)
black = (0,0,0)

cell_size = 30
number_of_cells = 25

class Food:
    def __init__(self):
        self.position = Vector2(5, 6)

    def draw(self):
        food_rect = pygame.rect.Rect(self.position.x * number_of_cells, self.position.y * cell_size, cell_size, cell_size)
        pygame.draw.rect(screen, black, food_rect)

screen = pygame.display.set_mode((cell_size * number_of_cells, cell_size * number_of_cells))

pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

food = Food()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(white)
    food.draw()

    pygame.display.update()
    clock.tick(60)