import pygame
from pygame_gridcalculator import GridCalculator

class Renderer:
    def __init__(self, sim): #TODO fix sim passing in into config file
        pygame.init()
        self.screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)
        self.grid = GridCalculator(sim.WINDOW_WIDTH, sim.WINDOW_HEIGHT, 128, 128)
        self.grid_bool = False
        self.food_square = pygame.Surface((sim.SCALE, sim.SCALE))
        self.food_square.fill((0, 128, 0)) # Food color green

    def worldToScreen(self, xpos, ypos, radius, squareBool=False):
        # Due to the line width in the grid calculation, x-y coordinates are converted to screen coordinates as follows:
        # (x position * SCALE) + radius offset + number of lines expected (x position + 1 more due to 0 indexing)
        # There is an additional radius addition compared to squares as circles are defined by pygame in the center
        x = xpos * 2 * radius + radius + xpos + 1
        y = ypos * 2 * radius + radius + ypos + 1

        if squareBool:
            x -= radius
            y -= radius

        return (x, y)

    def handle_events(self, sim):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sim.cycles = 0
                sim.running = False
            elif event.type == pygame.VIDEORESIZE:
                sim.WINDOW_WIDTH, sim.WINDOW_HEIGHT= event.w, event.h
                self.screen = pygame.display.set_mode((sim.WINDOW_WIDTH,sim.WINDOW_HEIGHT), pygame.RESIZABLE)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    self.grid_bool = not self.grid_bool


    def draw(self, sim):
        self.screen.fill("white")
        if self.grid_bool:
            self.grid.draw_grid_to_surface(self.screen, (0, 0, 0))
            self.grid_bool = True
            
        for food in sim.food_list:
            if not food.eaten:
                self.screen.blits([(self.food_square, self.worldToScreen(food.xpos, food.ypos, sim.RADIUS, squareBool=True))], doreturn=False)

        for orgs in sim.org_list:
            if orgs.alive:
                pygame.draw.circle(self.screen, pygame.Color(orgs.color), center=self.worldToScreen(orgs.xpos, orgs.ypos, sim.RADIUS), radius=sim.RADIUS)

        # flip() the display to put your work on screen
        pygame.display.flip()
        