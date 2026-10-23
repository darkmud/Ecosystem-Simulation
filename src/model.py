import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
import pygame

import Organism as org

SCALE = 5
SIZE = WINDOW_WIDTH, WINDOW_HEIGHT = 128, 128
BLOCK_SIZE = 1 * SCALE
GRID_COLOR = pygame.Color(0, 0, 0)
world_state = np.zeros((128, 128), dtype=np.int16)

org1 = org.Organism(1, 500, 500)
org2 = org.Organism(2, 432, 92)

pygame.init()
screen = pygame.display.set_mode((128*SCALE,128*SCALE))
clock = pygame.time.Clock()
running = True

def draw_grid():
    # Draw vertical lines
    for x in range(0, WINDOW_WIDTH * 5, BLOCK_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, WINDOW_HEIGHT * 5))
    # Draw horizontal lines
    for y in range(0, WINDOW_HEIGHT * 5, BLOCK_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WINDOW_WIDTH * 5, y))

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")
    # RENDER YOUR GAME HERE
    pygame.draw.circle(surface=screen, color=pygame.Color(0,0,0), center=(org1.xpos, org1.ypos), radius=2.5)
    #draw_grid()

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()