import numpy as np
import matplotlib.pyplot as plt
import pygame

import Simulator as simulator

# def worldToScreen(width, height):


def main():
    sim = simulator.Simulator(scale=7, numorgs=1000)
    sim.spawn_orgs(100) # MAX 896 x 896 spots = 114688 circles
    running = True

    pygame.init()
    screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)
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
        sim.draw_grid(screen)
        sim.cycle()
        for orgs in sim.org_list:
            pygame.draw.circle(screen, orgs.color, center=(orgs.xpos, orgs.ypos), radius=orgs.radius)
        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(120)  # limits FPS to 60

    pygame.quit()

if __name__ == "__main__":
    main()