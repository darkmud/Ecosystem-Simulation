import numpy as np
import random
from ecosim.entities.NeuralNetwork import NeuralNetwork
from ecosim.entities.Food import Food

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
        self.total_energy_gain = 0
        self.age = 0
        self.brain = NeuralNetwork()
        self.alive = True
        self.visionRadius = 5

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
        foodx, foody = self.getClosestFood(world_state)
        sensorVec = np.array((foodx, foody, self.getEnergyNorm(), self.getXpos(), self.getYpos(), self.vx, self.vy, self.getAge()))
        return sensorVec

    def getEnergyNorm(self):
        return self.energy / 100

    def getXpos(self):
        return self.xpos / 128

    def getYpos(self):
        return self.ypos / 128

    def getAge(self):
        return self.age / 1000

    def getClosestFood(self, world_state):
        results = self.getVisionCone()
        dist = self.visionRadius + 1
        closestFood = np.array((0, 0)) / np.linalg.norm(np.array((0, 0)))
        for x, y in results:
            if isinstance(world_state[x][y], Food):
                distNew = np.linalg.norm((x - self.xpos, y - self.ypos))
                if distNew < dist:
                    dist = distNew
                    closestFood = np.array((x - self.xpos, y - self.ypos)) / distNew

        return closestFood

    def getVisionCone(self):
        # Get Bounding Box of Vision Radius
        minX = max(0, self.xpos - self.visionRadius)
        maxX = min(self.xpos + self.visionRadius, 127)
        minY = max(0, self.ypos - self.visionRadius)
        maxY = min(self.ypos + self.visionRadius, 127)
        
        x_coords = range(minX, maxX)
        y_coords = range(minY, maxY)

        rad = np.radians(60)
        dx, dy = np.cos(rad), np.sin(rad)
        r_squared = self.visionRadius * self.visionRadius
        cos_half_angle_sq = 0.75
        results = []

        for x in x_coords:
            for y in y_coords:
                vx, vy = x - self.xpos, y - self.ypos
                dist_sq = vx * vx + vy * vy

                if dist_sq <= r_squared:
                    dot = vx * dx + vy * dy
                    if dot > 0 and (dot * dot) >= cos_half_angle_sq * dist_sq:
                        results.append((x, y))

        return results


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