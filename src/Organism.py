import numpy as np

class Organism:
    vec = np.zeros((1,1))
    velocity = np.linalg.vector_norm(vec)
    
    def __init__(self, id, xpos, ypos):
        self.id = id
        self.xpos = xpos
        self.ypos = ypos