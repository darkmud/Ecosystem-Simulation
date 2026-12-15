import numpy as np
import random
import ecosim.entities.NeuralNetwork as NN

class Organism:
    def __init__(self, id, xpos, ypos, vx, vy):
        # Movement Attributes
        self.id = id
        self.r = np.array((xpos, ypos))
        self.v = np.array((vx ,vy))
        self.MOVEMENT = [
            (0, -1), # 0  North
            (1, -1), # 1 Northeast
            (1, 0),  # 2 East
            (1, 1),  # 3 Southeast
            (0, 1),  # 4 South
            (-1, 1), # 5 Southwest
            (-1, 0), # 6 West
            (-1, -1) # 7 Northwest
        ]

        # Organism Attributes
        self.color = (random.randrange(0,255), random.randrange(0,255), random.randrange(0,255))
        self.energy = 100
        self.age = 0
        self.brain = NN.NeuralNetwork()
        self.alive = True

    def brainStep(self, world_state):
        movIDX = self.brain.forward_pass(self.getSensors(world_state))
        self.vx, self.vy = self.MOVEMENT[movIDX][0], self.MOVEMENT[movIDX][1]

    # def reproduce(self, world_state):
    #     self.energy -= 30
    #     child = Organism(self.id, self.xpos+1 // 2, self.ypos+1 // 2, self.vx, self.vy)
    #     world_state[child.xpos][child.ypos] = child

    #     return child

    # SENSORS
    def getSensors(self, world_state):
        sensorVec = np.array((self.getEnergyNorm(), self.getXpos(), self.getYpos(), self.vx, self.vy, self.getAge()))
        return sensorVec
    
    def getClosestFood(self, world_state):
        return

    def getEnergyNorm(self):
        return self.energy / 100

    def getXpos(self):
        return self.xpos / 128

    def getYpos(self):
        return self.ypos / 128

    def getAge(self):
        return self.age / 1000

    # def getVx(self):
    #     return self.vx
    
    # def getVy(self):
    #     return self.vy

        # Credit scipython Documentation https://scipython.com/blog/two-dimensional-collisions/
    @property
    def xpos(self):
        return self.r[0]
    @xpos.setter
    def xpos(self, value):
        self.r[0] = value
    @property
    def ypos(self):
        return self.r[1]
    @ypos.setter
    def ypos(self, value):
        self.r[1] = value
    @property
    def vx(self):
        return self.v[0]
    @vx.setter
    def vx(self, value):
        self.v[0] = value
    @property
    def vy(self):
        return self.v[1]
    @vy.setter
    def vy(self, value):
        self.v[1] = value