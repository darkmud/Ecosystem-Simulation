import numpy as np
import random
import NeuralNetwork as NN

class Organism:
    def __init__(self, id, xpos, ypos, vx, vy, radius):
        # Movement Attributes
        self.id = id
        self.r = np.array((xpos, ypos))
        self.v = np.array((vx ,vy))
        self.radius = radius
        self.mass = 1
        self.movement = {"N" : np.array((0, 1)),
                         "NE" : np.array((1, 1)),
                         "E" : np.array((1, 0)),
                         "SE" : np.array((1, -1)),
                         "S" : np.array((0, -1)),
                         "SW" : np.array((-1, -1)),
                         "W" : np.array((-1, 0)),
                         "NW" : np.array((-1, -1))}

        # Organism Attributes
        self.color = (random.randrange(0,255), random.randrange(0,255), random.randrange(0,255))
        self.energy = 100
        self.age = 0
        self.brain = NN.NeuralNetwork()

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

    def move(self):
        self.energy -= 1 * np.linalg.norm(self.v) + 0.2
        if self.energy > 0:
            self.r = self.r + self.v
            self.handle_wall_collision()

    def handle_wall_collision(self):
        # if x coordinate is past the screen to the left
        if self.xpos < 0:
            self.xpos = 0
            self.vx = -self.vx

        # if x cooridnate is past the screen to the right
        if self.xpos > 127:
            self.xpos = 127
            self.vx = -self.vx

        # if y coordinate is past the bottom of the screen
        if self.ypos < 0:
            self.ypos = 0
            self.vy = -self.vy

        # if y cooridnate is past the top of the screen
        if self.ypos > 127:
            self.ypos = 127
            self.vy = -self.vy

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