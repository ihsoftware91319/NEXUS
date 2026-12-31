from __future__ import annotations

from dataclasses import dataclass
from typing import Set
import random

from .config import Config
from .substrate import Substrate


@dataclass
class World:
    config: Config
    substrate: Substrate
    blocked: Set[int]
    source: int
    destination: int

    @classmethod
    def create(cls, config: Config, rng: random.Random) -> "World":
        substrate = Substrate(config.width, config.height, rng)
        source = substrate.to_id((0, 0))
        destination = substrate.to_id((config.width - 1, config.height - 1))
        candidates = [
            c.cell_id for c in substrate.cells
            if c.cell_id not in (source, destination)
            and c.position[0] not in (0, config.width - 1)
            and c.position[1] not in (0, config.height - 1)
        ]
        count = int(len(candidates) * config.obstacle_fraction)
        blocked = set(rng.sample(candidates, count))
        world = cls(config, substrate, blocked, source, destination)
        world.diffuse_destination_beacon()
        return world

    def diffuse_destination_beacon(self, decay: float = 0.97, iterations: int = 160) -> None:
        """Explicit environmental scaffold, not a claimed discovery."""
        for cell in self.substrate.cells:
            cell.beacon = 0.0
        self.substrate.cells[self.destination].beacon = 1.0
        for _ in range(iterations):
            old = [cell.beacon for cell in self.substrate.cells]
            new = old[:]
            for cell in self.substrate.cells:
                cid = cell.cell_id
                if cid in self.blocked or cid == self.destination:
                    continue
                neighbours = [n for n in cell.neighbours if n not in self.blocked]
                if neighbours:
                    new[cid] = max(old[cid], decay * max(old[n] for n in neighbours))
            for cell, value in zip(self.substrate.cells, new):
                cell.beacon = value

    def is_blocked(self, cell_id: int) -> bool:
        return cell_id in self.blocked

    def available_neighbours(self, cell_id: int) -> list[int]:
        return [n for n in self.substrate.cells[cell_id].neighbours if n not in self.blocked]
