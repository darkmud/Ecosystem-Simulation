import numpy as np
import matplotlib.pyplot as plt
import pygame
import random

import Organism as org

SCALE = 8
RADIUS = int(SCALE / 2)
SIZE = WINDOW_WIDTH, WINDOW_HEIGHT = 128, 128
BLOCK_SIZE = 1 * SCALE
GRID_COLOR = pygame.Color(0, 0, 0)

world_state = np.zeros((128, 128), dtype=np.int16)
org_list = []

def draw_grid():
    # Draw vertical lines
    for x in range(0, WINDOW_WIDTH * SCALE, BLOCK_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x + SCALE / 2, 0), (x + SCALE / 2, WINDOW_HEIGHT * SCALE))
    # Draw horizontal lines
    for y in range(0, WINDOW_HEIGHT * SCALE, BLOCK_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y + SCALE / 2), (WINDOW_WIDTH * SCALE, y + SCALE / 2))

def spawn_orgs(numorgs):
    for id in range(numorgs):
        xpos = random.randrange(0 + RADIUS, 128 - RADIUS)
        ypos = random.randrange(0 + RADIUS, 128 - RADIUS)

        while world_state[xpos, ypos] == 1:
            xpos = random.randrange(0 + RADIUS, 128 - RADIUS)
            ypos = random.randrange(0 + RADIUS, 128 - RADIUS)

        org_list.append(org.Organism(id, xpos * SCALE, ypos * SCALE))

def main():
    spawn_orgs(2000) # MAX 896 x 896 spots = 114688 circles
    running = True

    pygame.init()
    screen = pygame.display.set_mode((128*SCALE,128*SCALE))
    clock = pygame.time.Clock()

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("white")
        # RENDER YOUR GAME HERE
        #draw_grid()
        for orgs in org_list:
            orgs.move()
            pygame.draw.circle(screen, orgs.color, center=(orgs.xpos, orgs.ypos), radius=RADIUS)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(120)  # limits FPS to 60

    pygame.quit()

if __name__ == "__main__":
    main()