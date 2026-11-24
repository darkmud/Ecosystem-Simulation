import numpy as np
import random
import NeuralNetwork as NN

class Organism:
    def __init__(self, id, xpos, ypos, vx, vy):
        # Movement Attributes
        self.id = id
        self.r = np.array((xpos, ypos))
        self.v = np.array((vx ,vy))
        # self.movement = {"N" : np.array((0, 1)),
        #                  "NE" : np.array((1, 1)),
        #                  "E" : np.array((1, 0)),
        #                  "SE" : np.array((1, -1)),
        #                  "S" : np.array((0, -1)),
        #                  "SW" : np.array((-1, -1)),
        #                  "W" : np.array((-1, 0)),
        #                  "NW" : np.array((-1, -1))}

        # Organism Attributes
        self.color = (random.randrange(0,255), random.randrange(0,255), random.randrange(0,255))
        self.energy = 100
        self.age = 0
        self.brain = NN.NeuralNetwork()
        self.alive = True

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

    # SENSORS
    def getSensors(self, world_state):

        return sensorVec
    
    def getClosestFood(self, world_state):
        return

    # def getEnergy(self):
    #     return self.energy

    # def getXpos(self):
    #     return self.xpos

    # def getYpos(self):
    #     return self.ypos

    # def getVx(self):
    #     return self.vx
    
    # def getVy(self):
    #     return self.vy