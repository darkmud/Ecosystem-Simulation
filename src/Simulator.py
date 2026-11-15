import numpy as np
import pygame
import random
import Organism as org

class Simulator:
    def __init__(self, scale, numorgs, numfood):
        self.SCALE = scale
        self.RADIUS = int(self.SCALE / 2)
        # additional 128 needed for grid lines as they are 1 px wide
        self.WINDOW_HEIGHT = 128 * scale + 128
        self.WINDOW_WIDTH = 128 * scale + 128
        self.world_state = np.zeros((128, 128), dtype=np.int32)
        self.org_list = []
        self.dt = 1
        self.cycles = 1000
        self.running = True

        self.spawn_orgs(numorgs)
        self.spawn_food(numfood)

    def spawn_orgs(self, numorgs):
        for id in range(1, numorgs + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos, ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            self.org_list.append(org.Organism(id, xpos, ypos, random.randrange(-1, 2), random.randrange(-1, 2), self.RADIUS))
            self.world_state[xpos, ypos] = self.org_list[-1].id

    def spawn_food(self, numfood):
        for id in range(1, numfood + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos, ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            self.world_state[xpos, ypos] = -id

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
        if organism.xpos > 127:
            organism.xpos = 127
            organism.vx = -organism.vx

        # if y coordinate is past the bottom of the screen
        if organism.ypos < 0:
            organism.ypos = 0
            organism.vy = -organism.vy

        # if y cooridnate is past the top of the screen
        if organism.ypos > 127:
            organism.ypos = 127
            organism.vy = -organism.vy

    # TODO: need to resolve cardinal direction movement, and update world state per cycle movement rather than elastic movement

    def isOverlap(self, org1, org2):
        return self.world_state[org1.xpos, org1.ypos] and self.world_state[org2.xpos, org2.ypos]

    def move(self, org):
        org.energy -= 1 * np.linalg.norm(org.v) + 0.2
        if org.energy <= 0:
            self.org_list.remove(org)
        else:
            xpos, ypos = org.r
            org.r = org.r + org.v * self.dt
            self.world_state[xpos, ypos] = 0

    def cycle(self):
        for orgs in self.org_list:
            self.move(orgs)
            self.handle_wall_collision(orgs)
            self.world_state[orgs.xpos, orgs.ypos] = orgs.id
        
        self.cycles -= 1
        if self.cycles == 0:
            self.running = False