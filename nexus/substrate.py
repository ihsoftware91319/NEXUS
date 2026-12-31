from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Tuple
import random

Coord = Tuple[int, int]


class Operation(str, Enum):
    """Permitted local forwarding policies."""
    SELECT = "select"
    MIX = "mix"
    DELAY = "delay"
    RECUR = "recur"


@dataclass
class Cell:
    cell_id: int
    position: Coord
    neighbours: set[int] = field(default_factory=set)
    memory: Dict[int, Dict[int, float]] = field(default_factory=dict)
    operation: Operation = Operation.SELECT
    last_successful_edge: Optional[int] = None
    local_successes: int = 0
    local_failures: int = 0
    resource: float = 100.0
    beacon: float = 0.0

    def values_for(self, destination: int) -> Dict[int, float]:
        return self.memory.setdefault(destination, {})

    def value(self, destination: int, neighbour: int) -> float:
        return self.values_for(destination).get(neighbour, 0.0)


class Substrate:
    """Dynamic local graph; cells inspect only local neighbours and memory."""

    def __init__(self, width: int, height: int, rng: random.Random):
        self.width = width
        self.height = height
        self.rng = rng
        self.cells: List[Cell] = []
        for y in range(height):
            for x in range(width):
                cid = self.to_id((x, y))
                self.cells.append(Cell(cell_id=cid, position=(x, y)))
        self._build_lattice()

    def to_id(self, pos: Coord) -> int:
        x, y = pos
        return y * self.width + x

    def to_pos(self, cell_id: int) -> Coord:
        return (cell_id % self.width, cell_id // self.width)

    def _build_lattice(self) -> None:
        for cell in self.cells:
            x, y = cell.position
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    cell.neighbours.add(self.to_id((nx, ny)))

    def add_local_edge(self, cell_id: int, candidate_id: int, max_degree: int) -> bool:
        a, b = self.cells[cell_id], self.cells[candidate_id]
        if cell_id == candidate_id or candidate_id in a.neighbours:
            return False
        ax, ay = a.position
        bx, by = b.position
        if max(abs(ax - bx), abs(ay - by)) > 2:
            return False
        if len(a.neighbours) >= max_degree or len(b.neighbours) >= max_degree:
            return False
        a.neighbours.add(candidate_id)
        b.neighbours.add(cell_id)
        return True

    def remove_edge(self, cell_id: int, neighbour_id: int) -> bool:
        a, b = self.cells[cell_id], self.cells[neighbour_id]
        if neighbour_id not in a.neighbours:
            return False
        ax, ay = a.position
        bx, by = b.position
        if abs(ax - bx) + abs(ay - by) == 1:
            return False
        a.neighbours.remove(neighbour_id)
        b.neighbours.remove(cell_id)
        return True

    def edge_count(self) -> int:
        return sum(len(c.neighbours) for c in self.cells) // 2

    def adapt_structure(self, max_degree: int, add_probability: float,
                        prune_threshold: float, destination: int) -> None:
        for cell in self.cells:
            for neighbour in list(cell.neighbours):
                ax, ay = cell.position
                bx, by = self.cells[neighbour].position
                is_lattice = abs(ax - bx) + abs(ay - by) == 1
                if not is_lattice and cell.value(destination, neighbour) < prune_threshold:
                    self.remove_edge(cell.cell_id, neighbour)
            if self.rng.random() < add_probability and len(cell.neighbours) < max_degree:
                x, y = cell.position
                candidates = []
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        if dx == 0 and dy == 0:
                            continue
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.width and 0 <= ny < self.height:
                            nid = self.to_id((nx, ny))
                            if nid not in cell.neighbours:
                                candidates.append(nid)
                if candidates:
                    self.add_local_edge(cell.cell_id, self.rng.choice(candidates), max_degree)

    def choose_next(self, cell_id: int, destination: int, rng: random.Random,
                    epsilon: float, excluded: Optional[set[int]] = None) -> Optional[int]:
        cell = self.cells[cell_id]
        excluded = excluded or set()
        options = sorted(n for n in cell.neighbours if n not in excluded)
        if not options:
            return None
        if cell.operation == Operation.DELAY and rng.random() < 0.08:
            return cell_id
        if cell.operation == Operation.RECUR and cell.last_successful_edge in options:
            if rng.random() > epsilon:
                return cell.last_successful_edge
        if rng.random() < epsilon:
            return rng.choice(options)
        values = cell.values_for(destination)
        scores = {n: self.cells[n].beacon + 0.15 * values.get(n, 0.0) for n in options}
        if cell.operation == Operation.MIX:
            floor = min(scores.values(), default=0.0)
            weights = [max(0.001, scores[n] - floor + 0.01) for n in options]
            return rng.choices(options, weights=weights, k=1)[0]
        best = max(scores.values())
        best_options = [n for n in options if scores[n] >= best - 1e-12]
        return rng.choice(best_options)

    def update_edge_value(self, cell_id: int, destination: int, neighbour: int,
                          target: float, learning_rate: float) -> None:
        values = self.cells[cell_id].values_for(destination)
        old = values.get(neighbour, 0.0)
        values[neighbour] = old + learning_rate * (target - old)

    def adapt_operation(self, cell_id: int, rng: random.Random) -> None:
        cell = self.cells[cell_id]
        if cell.local_failures >= 3 and rng.random() < 0.08:
            choices = [op for op in Operation if op != cell.operation]
            cell.operation = rng.choice(choices)
            cell.local_failures = 0

    def consume_resource(self, cell_id: int, amount: float = 0.1) -> None:
        self.cells[cell_id].resource = max(0.0, self.cells[cell_id].resource - amount)

    def reset_resources(self, amount: float = 100.0) -> None:
        for cell in self.cells:
            cell.resource = amount
