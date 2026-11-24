import numpy as np
import random
import Organism as org
import Food as food

class Simulator:
    def __init__(self, scale, numorgs, numfood):
        self.SCALE = scale
        self.RADIUS = int(self.SCALE / 2)
        # additional 128 needed for grid lines as they are 1 px wide
        self.WINDOW_HEIGHT = 128 * scale + 128
        self.WINDOW_WIDTH = 128 * scale + 128
        self.cycles = 1000
        self.running = True

        # Simulator Containers
        self.world_state = [[0 for _ in range(128)] for _ in range(128)]
        self.org_list = []
        self.food_list = []

        self.spawn_orgs(numorgs)
        self.spawn_food(numfood)

    def spawn_orgs(self, numorgs):
        for id in range(1, numorgs + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos][ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            orgs = org.Organism(id, xpos, ypos, random.randrange(-2, 3), random.randrange(-2, 3), self.RADIUS)
            self.org_list.append(orgs)
            self.world_state[xpos][ypos] = orgs

    def spawn_food(self, numfood):
        for id in range(1, numfood + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos][ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            foods = food.Food(-id, xpos, ypos)
            self.food_list.append(foods)
            self.world_state[xpos][ypos] = foods

    def isOverlap(self, org1, org2):
        return self.world_state[org1.xpos, org1.ypos] and self.world_state[org2.xpos, org2.ypos]

    def cycle(self):
        # For all organisms:
        #   If there is no energy left, clear it from the world state
        #   
        #   If there is energy to move:
        #       increase age by 1 cycle
        #       move it by the vector within the organism
        #       CHECK collision for other organisms
        #       if collide:
        #           find nearest unoccupied cell
        #       if food:
        #           eat it and update energy
        #   Remove dead organisms
        #   Increment Cycles
        # remove_list = []
        # for orgs in self.org_list:
        #     if orgs.energy <= 0:
        #         self.world_state[orgs.xpos, orgs.ypos] = 0
        #         remove_list.append(self.org_list.index(orgs))
        #     else:
        #         xpos, ypos = orgs.r
        #         orgs.age += 1

        #         orgs.move()

        #         if self.world_state[orgs.xpos, orgs.ypos] < 0: # food here
        #             orgs.energy += 30

        #         self.world_state[xpos, ypos] = 0
        #         self.world_state[orgs.xpos, orgs.ypos] = orgs.id

        # for orgs in sorted(remove_list, reverse=True):
        #     self.org_list.pop(orgs)
        
        # self.cycles -= 1
        # if self.cycles == 0:
        #     self.running = False
        return