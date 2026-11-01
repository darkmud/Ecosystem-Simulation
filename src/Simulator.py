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
        self.WINDOW_HEIGHT = 128 * scale + 128
        self.WINDOW_WIDTH = 128 * scale + 128
        self.world_state = np.zeros((128, 128), dtype=np.int32)
        self.org_list = []
        self.food_list = []
        self.numorgs = numorgs
        self.dt = 0.1

    def spawn_orgs(self, numorgs):
        for id in range(numorgs):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos, ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            self.org_list.append(org.Organism(id, xpos, ypos, 0, 0, self.RADIUS))
            self.world_state[xpos, ypos] = self.org_list[-1].id

    def spawn_food(self, numfood):
        for id in range(1, numfood + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos, ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            id = id << 8
            self.world_state[xpos, ypos] = id

    # def spawn_orgs_testfull(self, numorgs):
    #     for x in range(numorgs):
    #         for y in range(numorgs):
    #             xpos = x
    #             ypos = y
    #             self.org_list.append(org.Organism(x, xpos, ypos, 0, 0, self.RADIUS))

    # def spawn_food(self, numfood):

    def handle_wall_collision(self, organism):
        # if x coordinate is past the screen to the left
        if organism.xpos < 0:
            organism.xpos = 0
            organism.vx = -organism.vx

        # if x cooridnate is past the screen to the right
        if organism.xpos > 128:
            organism.xpos = 128
            organism.vx = -organism.vx

        # if y coordinate is past the bottom of the screen
        if organism.ypos < 0:
            organism.ypos = 0
            organism.vy = -organism.vy

        # if y cooridnate is past the top of the screen
        if organism.ypos > 128:
            organism.ypos = 128
            organism.vy = -organism.vy

    def cycle(self):
        for orgs in self.org_list:
            orgs.move(self.dt)
            self.handle_wall_collision(orgs)
        # self.handle_collisions()
