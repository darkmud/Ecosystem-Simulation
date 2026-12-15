class Food:
    def __init__(self, id, xpos, ypos):
        self.id = id
        self.xpos = xpos
        self.ypos = ypos
        self.eaten = False
        self.regrow_timer = 300