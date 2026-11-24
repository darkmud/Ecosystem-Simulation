import numpy as np
# import matplotlib.pyplot as plt
import pygame
from pygame_gridcalculator import GridCalculator
import Simulator as simulator

def worldToScreen(orgs):
    # Due to the line width in the grid calculation, x-y coordinates are converted to screen coordinates as follows:
    # (x position * SCALE) + radius offset + number of lines expected (x position + 1 more due to 0 indexing)
    # There is an additional radius addition compared to coordWorldToScreen as circles are defined by pygame in the center
    x = orgs.xpos * 2 * orgs.radius + orgs.radius + orgs.xpos + 1
    y = orgs.ypos * 2 * orgs.radius + orgs.radius + orgs.ypos + 1

    return (x, y)

def coordWorldToScreen(xpos, ypos):
    x = xpos * 2 * 3 + xpos + 1
    y = ypos * 2 * 3 + ypos + 1

    return (x, y)

def main():
    sim = simulator.Simulator(scale=6, numorgs=128, numfood=1000)

    pygame.init()
    screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)
    grid = GridCalculator(sim.WINDOW_WIDTH, sim.WINDOW_HEIGHT, 128, 128)
    grid_bool = False
    clock = pygame.time.Clock()
    food_square = pygame.Surface((sim.SCALE + 1, sim.SCALE + 1))
    food_square.fill((0, 128, 0)) # Food color green

    while sim.running:
        # fill the screen with a color to wipe away anything from last frame
        screen.fill("white")
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sim.running = False
            elif event.type == pygame.VIDEORESIZE:
                sim.WINDOW_WIDTH, sim.WINDOW_HEIGHT= event.w, event.h
                screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    grid_bool = not grid_bool
        
        # RENDER YOUR GAME HERE
        if grid_bool:
            grid.draw_grid_to_surface(screen, (0, 0, 0))
            grid_bool = True

        sim.cycle()

        for food in sim.food_list:
            screen.blits([(food_square, coordWorldToScreen(food.xpos, food.ypos))], doreturn=False)

        for orgs in sim.org_list:
            pygame.draw.circle(screen, pygame.Color(orgs.color), center=worldToScreen(orgs), radius=orgs.radius)
       
        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()

if __name__ == "__main__":
    main()
