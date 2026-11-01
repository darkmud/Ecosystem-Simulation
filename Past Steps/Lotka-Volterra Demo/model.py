import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

PREY_POP = 10
PRED_POP = 3
PREY_GR = 0.5
PRED_RATE = 0.2
PRED_DR = 0.3
CONV_EFF = 0.4

state = np.array([PRED_POP, PREY_POP])
time = 0
t_span = (0, 500)
t_eval = np.linspace(0, 500, 1000)

def lotka_volterra(t, y, a, b, c, d):
    P, Q = y

    dPdt = a * P - b * P * Q
    dQdt = c * b * P * Q - d * Q

    return [dPdt, dQdt]

solution = solve_ivp(
    lotka_volterra,
    t_span,
    [PREY_POP, PRED_POP],
    args=(PREY_GR, PRED_RATE, CONV_EFF, PRED_DR),
    t_eval=t_eval
)

# Extract results
time = solution.t
prey = solution.y[0]
predators = solution.y[1]

# Plot populations
plt.plot(time, prey, label="Prey")
plt.plot(time, predators, label="Predators")
plt.xlabel("Time")
plt.ylabel("Population")
plt.legend()
plt.grid()
plt.show()