import numpy as np
import pygame
import random
import Organism as org
from itertools import combinations

GRID_COLOR = pygame.Color(0, 0, 0)

class Simulator:
    def __init__(self, scale, numorgs):
        self.SCALE = scale
        self.RADIUS = int(self.SCALE / 2)
        self.WINDOW_HEIGHT = 128 * scale
        self.WINDOW_WIDTH = 128 * scale
        self.world_state = np.zeros((128, 128), dtype=np.int16)
        self.org_list = []
        self.numorgs = numorgs
        self.dt = 1
        
    def draw_grid(self, screen):
        # Draw vertical lines
        for x in range(self.RADIUS, self.WINDOW_WIDTH - self.RADIUS, self.SCALE):
            pygame.draw.line(screen, GRID_COLOR, (x + self.SCALE / 2, 0), (x + self.SCALE / 2, self.WINDOW_HEIGHT))
        # Draw horizontal lines
        for y in range(self.RADIUS, self.WINDOW_HEIGHT - self.RADIUS, self.SCALE):
            pygame.draw.line(screen, GRID_COLOR, (0, y + self.SCALE / 2), (self.WINDOW_WIDTH, y + self.SCALE / 2))

    def spawn_orgs(self, numorgs):
        for id in range(numorgs):
            xpos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)
            ypos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)

            while self.world_state[xpos, ypos] != 0:
                xpos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)
                ypos = random.randrange(0 + self.RADIUS, 128 - self.RADIUS)

            self.org_list.append(org.Organism(id, xpos * self.SCALE, ypos * self.SCALE, random.uniform(-2.0, 2.0), random.uniform(-2.0, 2.0), self.RADIUS))
            self.world_state[xpos, ypos] = self.org_list[-1].id

    # def spawn_food(self, numfood):

    def handle_wall_collision(self, organism):
        # if x coordinate is past the screen to the left
        if organism.xpos - organism.radius < 0:
            organism.xpos = organism.radius
            organism.vx = -organism.vx

        # if x cooridnate is past the screen to the right
        if organism.xpos + organism.radius > self.WINDOW_WIDTH:
            organism.xpos = self.WINDOW_WIDTH - organism.radius
            organism.vx = -organism.vx

        # if y coordinate is past the bottom of the screen
        if organism.ypos - organism.radius < 0:
            organism.ypos = organism.radius
            organism.vy = -organism.vy

        # if y cooridnate is past the top of the screen
        if organism.ypos + organism.radius > self.WINDOW_HEIGHT:
            organism.ypos = self.WINDOW_HEIGHT - organism.radius
            organism.vy = -organism.vy

    def elastic_vel(self, org1, org2):
        m1, m2 = org1.mass, org2.mass
        M = m1 + m2
        v1, v2 = org1.v, org2.v
        r1, r2 = org1.r, org2.r

        u1 = v1 - (2 * m2 / M) * (np.dot(v1-v2, r1-r2) / np.linalg.norm(r1-r2)**2) * (r1 - r2)
        u2 = v2 - (2 * m1 / M) * (np.dot(v2-v1, r2-r1) / np.linalg.norm(r2-r1)**2) * (r2 - r1)

        org1.v = u1
        org2.v = u2

    def handle_collisions(self):
        pairs = combinations(self.org_list, 2)
        for org1, org2 in pairs:
            if org1.isOverlap(org2):
                self.elastic_vel(org1, org2)

    def cycle(self):
        for orgs in self.org_list:
            orgs.move(self.dt)
            self.handle_wall_collision(orgs)
        self.handle_collisions()
