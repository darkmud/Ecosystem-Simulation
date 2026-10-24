import numpy as np
import pygame
import random

SCALE = 8
RADIUS = SCALE / 2

class Organism:
    def __init__(self, id, xpos, ypos):
        self.id = id
        self.xpos = xpos
        self.ypos = ypos
        self.color = pygame.Color(random.randrange(0,255), random.randrange(0,255), random.randrange(0,255))
        self.vec = np.array([random.randrange(-2,2), random.randrange(-2,2)])
        self.velocity = np.linalg.vector_norm(self.vec)

    def move(self):
        self.xpos = self.xpos + self.vec[0]
        self.ypos = self.ypos + self.vec[1]

        if self.xpos < RADIUS or self.xpos > 128 * SCALE - RADIUS:
            self.vec[0] = self.vec[0] * -1
            self.xpos = self.xpos + self.vec[0]

        if self.ypos < RADIUS or self.ypos > 128 * SCALE - RADIUS:
            self.vec[1] = self.vec[1] * -1
            self.ypos = self.ypos + self.vec[1]

    def reflect(self):
        self.vec[0] = self.vec[0] * -1
        self.vec[1] = self.vec[1] * -1