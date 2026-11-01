import numpy as np
import pygame
import random
import Organism as org

SIZE = WINDOW_WIDTH, WINDOW_HEIGHT = 128, 128
GRID_COLOR = pygame.Color(0, 0, 0)

class Simulator:
    def __init__(self, scale, numorgs):
        self.SCALE = scale
        self.RADIUS = int(self.SCALE / 2)
        self.world_state = np.zeros((128, 128), dtype=np.int16)
        self.org_list = []
        self.numorgs = numorgs
        
    def draw_grid(self, screen):
        # Draw vertical lines
        for x in range(0, WINDOW_WIDTH * self.SCALE, self.SCALE):
            pygame.draw.line(screen, GRID_COLOR, (x + self.SCALE / 2, 0), (x + self.SCALE / 2, WINDOW_HEIGHT * self.SCALE))
        # Draw horizontal lines
        for y in range(0, WINDOW_HEIGHT * self.SCALE, self.SCALE):
            pygame.draw.line(screen, GRID_COLOR, (0, y + self.SCALE / 2), (WINDOW_WIDTH * self.SCALE, y + self.SCALE / 2))

    def spawn_orgs(self, numorgs):
        for id in range(numorgs):
            xpos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)
            ypos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)

            while self.world_state[xpos, ypos] != 0:
                xpos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)
                ypos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)

            self.org_list.append(org.Organism(id, xpos * self.SCALE, ypos * self.SCALE, random.randrange(-2,2), random.randrange(-2,2), self.SCALE))
            self.world_state[xpos, ypos] = self.org_list[-1].id
