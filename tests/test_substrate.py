import random
import unittest

from nexus.config import Config
from nexus.substrate import Operation, Substrate
from nexus.world import World


class TestSubstrate(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(123)
        self.substrate = Substrate(40, 25, self.rng)

    def test_initial_unit_count(self):
        self.assertEqual(len(self.substrate.cells), 1000)

    def test_initial_lattice_degree(self):
        self.assertEqual(len(self.substrate.cells[0].neighbours), 2)
        self.assertEqual(len(self.substrate.cells[10 * 40 + 10].neighbours), 4)

    def test_edges_are_symmetric(self):
        for cell in self.substrate.cells:
            for neighbour in cell.neighbours:
                self.assertIn(cell.cell_id, self.substrate.cells[neighbour].neighbours)

    def test_memory_is_destination_specific(self):
        cell = self.substrate.cells[10]
        cell.values_for(999)[20] = 0.7
        self.assertEqual(cell.value(999, 20), 0.7)
        self.assertEqual(cell.value(998, 20), 0.0)

    def test_local_edge_addition_is_symmetric(self):
        a = self.substrate.to_id((5, 5))
        b = self.substrate.to_id((6, 6))
        before = self.substrate.edge_count()
        self.assertTrue(self.substrate.add_local_edge(a, b, max_degree=8))
        self.assertIn(b, self.substrate.cells[a].neighbours)
        self.assertIn(a, self.substrate.cells[b].neighbours)
        self.assertEqual(self.substrate.edge_count(), before + 1)

    def test_lattice_edges_cannot_be_pruned(self):
        a = self.substrate.to_id((5, 5))
        b = self.substrate.to_id((6, 5))
        self.assertFalse(self.substrate.remove_edge(a, b))

    def test_operation_set_is_bounded(self):
        self.assertTrue(all(isinstance(c.operation, Operation) for c in self.substrate.cells))

    def test_world_has_1000_cells_and_open_endpoints(self):
        world = World.create(Config(), random.Random(9))
        self.assertEqual(len(world.substrate.cells), 1000)
        self.assertFalse(world.is_blocked(world.source))
        self.assertFalse(world.is_blocked(world.destination))


if __name__ == "__main__":
    unittest.main()
