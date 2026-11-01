import numpy as np
import matplotlib.pyplot as plt
import pygame
from pygame_gridcalculator import GridCalculator

import Simulator as simulator

def worldToScreen(orgs):
    # Due to the line width in the grid calculation, x-y coordinates are converted to screen coordinates as follows:
    # (x position * SCALE) + radius offset + number of lines expected (x position + 1 more due to 0 indexing)
    x = orgs.xpos * 2 * orgs.radius + orgs.radius + orgs.xpos + 1
    y = orgs.ypos * 2 * orgs.radius + orgs.radius + orgs.ypos + 1

    return (x, y)


def main():
    sim = simulator.Simulator(scale=6, numorgs=128)
    sim.spawn_orgs(sim.numorgs) # MAX 896 x 896 spots = 114688 circles
    running = True

    pygame.init()
    screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)
    grid = GridCalculator(sim.WINDOW_WIDTH, sim.WINDOW_HEIGHT, 128, 128)
    clock = pygame.time.Clock()

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                sim.WINDOW_WIDTH, sim.WINDOW_HEIGHT= event.w, event.h
                screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("white")
        # RENDER YOUR GAME HERE
        #grid.draw_grid_to_surface(screen)
        sim.cycle()
        for orgs in sim.org_list:
            pygame.draw.circle(screen, orgs.color, center=worldToScreen(orgs), radius=orgs.radius)

        # for item in world_state:
        #   if it is a food:
        #       draw food item with center=worldToScreen(item)
        #   if it is a org:
        #       draw org item

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(120)  # limits FPS to 60

    pygame.quit()

if __name__ == "__main__":
    main()