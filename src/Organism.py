import numpy as np
import pygame
import random

class Organism:
    def __init__(self, id, xpos, ypos, vx, vy, scale):
        self.id = id
        self.r = np.array((xpos, ypos))
        self.v = np.array((vx ,vy))
        self.radius = int(scale / 2)
        self.scale = scale

        self.color = pygame.Color(random.randrange(0,255), random.randrange(0,255), random.randrange(0,255))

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
    
    def move(self, dt):
        self.r += self.v * dt

        if self.xpos < self.radius or self.xpos > 128 * self.scale - self.radius:
            self.v[0] = self.v[0] * -1
            self.xpos = self.xpos + self.v[0]

        if self.ypos < self.radius or self.ypos > 128 * self.scale - self.radius:
            self.v[1] = self.v[1] * -1
            self.ypos = self.ypos + self.v[1]