import ecosim.entities.Organism as org
import ecosim.entities.Food as food
from ecosim.engine import Simulator

def test_spawn_orgs():
    sim = Simulator(1, 1000, 0)
    org_count = 0

    for row in sim.world_state:
        for col in row:
            if isinstance(col, org.Organism):
                org_count += 1

    assert org_count == 1000
    assert len(sim.org_list) == 1000

def test_spawn_food():
    sim = Simulator(1, 0, 1000)
    org_count = 0

    for row in sim.world_state:
        for col in row:
            if isinstance(col, food.Food):
                org_count += 1

    assert org_count == 1000
    assert len(sim.food_list) == 1000