import numpy as np
import scipy.integrate as solve_ivp
import matplotlib.pyplot as plt

PREY_POP = 20
PRED_POP = 100
PREY_GR = 0.2
PRED_RATE = 0.4
PRED_DR = 0.3
CONV_EFF = 0.2

state = np.array([PRED_POP, PREY_POP])
time = 0

while True:
    print("hi")