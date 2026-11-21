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

    # TODO: need to resolve cardinal direction movement, and update world state per cycle movement rather than elastic movement

    def isOverlap(self, org1, org2):
        return self.world_state[org1.xpos, org1.ypos] and self.world_state[org2.xpos, org2.ypos]

    def cycle(self):
        for orgs in self.org_list:
            if orgs.energy <= 0:
                self.org_list.remove(orgs)
            else:
                xpos, ypos = orgs.r

                orgs.move()

                if self.world_state[orgs.xpos, orgs.ypos] < 0: # food here
                    orgs.energy += 30

                self.world_state[orgs.xpos, orgs.ypos] = orgs.id
                self.world_state[xpos, ypos] = 0
        
        self.cycles -= 1
        if self.cycles == 0:
            self.running = False