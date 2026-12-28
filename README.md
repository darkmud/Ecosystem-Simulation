# Ecosystem Simulation

## ALL FEEDBACK WELCOME. BEGINNER LEARNING PROJECT.

**Ecosim** is a neural-network-powered ecosystem simulator. Thousands of simple
organisms, each guided by a tiny neural network, forage for food, burn energy,
and die inside a bounded 2D grid — built with
[pygame-ce](https://pyga.me/) and [NumPy](https://numpy.org/).

I wanted to delve into neural networks and neural evolution. This is a loose work 
in progress to explore how this all works. Currently, it utilizes a fixed topology 
network and evolves through the use of Tournament Selection and Gaussian Perturbation.

> **Status:** EARLY DEVELOPMENT. The simulation loop, rendering, and
> energy/food mechanics are working. Genetic evolution and learned foraging
> are in progress (see [Roadmap](#roadmap)).

<!-- Screenshot of the running simulation goes here -->
| ![screenshot](docs/screenshot.png) |
|:--:|
| *1,000 organisms foraging on a 128 × 128 grid* |

## How it works

- **World** — a fixed 128 × 128 grid (`world_state`) holds whatever occupies
  each cell: an `Organism`, a `Food`, or empty.
- **Organisms** — each has a position, a direction (one of 8 neighbors),
  energy (starts at 100), an age, and a `NeuralNetwork` brain. Every cycle it
  moves one cell (spending energy for the move), then its brain chooses the
  next direction.
- **Neural network** — a small 6 → 4 → 8 feed-forward network (tanh
  activation) maps sensor input (normalized energy, position, velocity, and
  age) to one of 8 movement directions via `argmax`. Weights are random for
  now; selection-based learning is the next milestone.
- **Food** — food items spawn across the grid. Eating grants +100 energy;
  eaten food regrows after 300 cycles once its cell is free.
- **Death** — an organism whose energy reaches 0 is removed from the world.
- **Cycles & generations** — a generation is a batch of 300 cycles, rendered
  at 60 FPS. After each generation the cycle counter resets; `evolve()` is
  the planned next step.

## Project structure

```
src/ecosim/
├── __main__.py          # Entry point (python -m ecosim)
├── main.py              # Main loop: events → cycle → draw → tick
├── config.py            # Simulation configuration (WIP)
├── engine/
│   ├── Simulator.py     # World state, spawning, movement, eating, death
│   └── Renderer.py      # pygame rendering, input handling, grid overlay
└── entities/
    ├── Organism.py      # Organism state, sensors, brain step
    ├── Food.py          # Food item and regrowth timer
    ├── NeuralNetwork.py # Minimal NN (Layer + forward pass)
    └── Genome.py        # (WIP) genome for evolution

Tests/
└── test_spawn.py        # Spawn tests
```

## Installation

Requires Python ≥ 3.14.

```bash
git clone <your-repo-url>
cd Ecosystem-Simulation
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e .
```

## Running

```bash
python -m ecosim
```

### Controls

| Input               | Action            |
| ------------------- | ----------------- |
| `G`                 | Toggle grid       |
| Resize the window   | Window is live    |
| Close the window    | Quit              |

## Testing

```bash
pytest
```

## Configuration

Tuning values (grid size, organism/food counts, energy costs, regrowth time)
are currently set in `Simulator`, `Organism`, and `Food`. Centralizing them in
`ecosim/config.py` is on the roadmap.

## Roadmap

- [ ] Food-aware sensors so the network can actually learn to forage
- [ ] Move all tuning values into `config.py`
- [ ] Type hints, docstrings, and broader test coverage (movement, eating, death)
- [ ] Reproduction and population dynamics

## Dependencies

- [pygame-ce](https://pypi.org/project/pygame-ce/) — rendering & input
- [NumPy](https://pypi.org/project/numpy/) — math & neural network
- [pygame-gridcalculator](https://pypi.org/project/pygame_gridcalculator/) — grid overlay

## Contributing

Issues and pull requests are welcome. For anything structural, please read the
notes above and keep `engine` (simulation) separate from `Renderer` (display).

## License

MIT — © Sean Cheng
