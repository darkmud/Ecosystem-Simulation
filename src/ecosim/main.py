import numpy as np
import matplotlib.pyplot as plt

from ecosim.engine import Renderer, Simulator
import pygame
from pygame.time import Clock


def main():
    sim = Simulator(scale=6, numorgs=100, numfood=1000)
    render = Renderer(sim)
    clock = Clock()

    try:
        while sim.running:
            while sim.cycles > 0:
                render.handle_events(sim)
                sim.cycle()
                render.draw(sim)
                # DRAW CYCLE
                clock.tick(2000)  # limits FPS to 60

            print(f"Cycle completed. Generation:{sim.generation}")
            sim.cleanup()

    finally:
        pygame.quit()
