import numpy as np
import random
import ecosim.entities.Organism as org
import ecosim.entities.Food as food
from ecosim.entities.NeuralNetwork import NeuralNetwork
import copy

class Simulator:
    def __init__(self, scale, numorgs, numfood):
        self.SCALE = scale
        self.RADIUS = self.SCALE / 2
        # additional 128 needed for grid lines as they are 1 px wide
        self.WINDOW_HEIGHT = 128 * scale + 128
        self.WINDOW_WIDTH = 128 * scale + 128
        self.cycles = 300
        self.running = True
        self.generation = 1
        self.numorgs = numorgs
        self.numfood = numfood

        # Simulator Containers

        # world_state holds references to each object in the x, y coordinate. Holds 0 if empty
        self.world_state = [[0 for _ in range(128)] for _ in range(128)]
        self.org_list = []
        self.food_list = []

        self.spawn_orgs(numorgs)
        self.spawn_food(numfood)

    def spawn_orgs(self, numorgs, braintocopy: NeuralNetwork = None):
        for id in range(1, numorgs + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos][ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            orgs = org.Organism(id, xpos, ypos, random.randrange(-1, 2), random.randrange(-1, 2))

            if braintocopy is not None:
                braintocopy.mutate()
                orgs.brain = copy.deepcopy(braintocopy)

            self.org_list.append(orgs)
            self.world_state[xpos][ypos] = orgs

    def spawn_food(self, numfood):
        for id in range(1, numfood + 1):
            xpos = random.randrange(0, 128)
            ypos = random.randrange(0, 128)

            while self.world_state[xpos][ypos] != 0:
                xpos = random.randrange(0, 128)
                ypos = random.randrange(0, 128)

            foods = food.Food(id, xpos, ypos)
            self.food_list.append(foods)
            self.world_state[xpos][ypos] = foods

    def killOrg(self, orgs):
        orgs.alive = False
        self.world_state[orgs.xpos][orgs.ypos] = 0
        self.org_list.remove(orgs)

    def eat(self, orgs, food):
        food.eaten = True
        orgs.energy += 100
        orgs.total_energy_gain += 100

    def move(self, orgs):
        new_xpos = orgs.xpos + orgs.vx
        new_ypos = orgs.ypos + orgs.vy
        new_xpos, new_ypos = self.handle_wall_collision(new_xpos, new_ypos, orgs)
        orgs.energy -= 1 * np.linalg.norm(orgs.v) + 0.2

        if self.world_state[new_xpos][new_ypos] == 0:
            self.world_state[orgs.xpos][orgs.ypos] = 0
            self.world_state[new_xpos][new_ypos] = orgs
            orgs.xpos = new_xpos
            orgs.ypos = new_ypos

        elif isinstance(self.world_state[new_xpos][new_ypos], food.Food):
            foods = self.world_state[new_xpos][new_ypos]
            self.eat(orgs, foods)
            self.world_state[orgs.xpos][orgs.ypos] = 0
            self.world_state[new_xpos][new_ypos] = orgs
            orgs.xpos = new_xpos
            orgs.ypos = new_ypos

    def handle_wall_collision(self, xpos, ypos, orgs):
        # if x coordinate is past the screen to the left
        if xpos < 0:
            xpos = 0
            orgs.vx = -orgs.vx

        # if x coordinate is past the screen to the right
        if xpos > 127:
            xpos = 127
            orgs.vx = -orgs.vx

        # if y coordinate is past the bottom of the screen
        if ypos < 0:
            ypos = 0
            orgs.vy = -orgs.vy

        # if y cooridnate is past the top of the screen
        if ypos > 127:
            ypos = 127
            orgs.vy = -orgs.vy

        return xpos, ypos

    def cycle(self):
        for orgs in list(self.org_list):
            if orgs.alive:
                self.move(orgs)
                orgs.brainStep(self.world_state)
                orgs.age += 1
            if orgs.energy <= 0 and orgs.alive:
                self.killOrg(orgs)

        for foods in self.food_list:
            if foods.eaten:
                foods.regrow_timer -= 1

            if foods.regrow_timer == 0 and self.world_state[foods.xpos][foods.ypos] == 0:
                foods.eaten = False
                foods.regrow_timer = 300
                self.world_state[foods.xpos][foods.ypos] = foods
            # else:
            #     print(f"ID:{foods.id} Trampled")
        
        self.cycles -= 1
        print(len(self.org_list))

    def cleanup(self):
        highest_energy = 0
        if self.org_list: # edge case all die before gen up
            fittest = self.org_list[0]
            for orgs in self.org_list:
                if orgs.total_energy_gain > highest_energy:
                    highest_energy = orgs.energy
                    fittest = orgs

            print(fittest.total_energy_gain)
            print(fittest.id)

        self.generation += 1
        self.cycles = 300
        self.world_state = [[0 for _ in range(128)] for _ in range(128)]
        self.org_list = []
        self.food_list = []

        braintocopy = fittest.brain

        self.spawn_orgs(self.numorgs, braintocopy=braintocopy)
        self.spawn_food(self.numfood)


