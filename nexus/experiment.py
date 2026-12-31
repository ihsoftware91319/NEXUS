from __future__ import annotations

from dataclasses import asdict
from typing import Dict, List
import random

from .config import Config
from .world import World


def _deliver_packet(world: World, rng: random.Random, max_hops: int,
                    adaptive: bool, epsilon: float) -> tuple[bool, int, list[int]]:
    sub = world.substrate
    current = world.source
    destination = world.destination
    path = [current]
    visited = {current}
    for _ in range(max_hops):
        if current == destination:
            return True, len(path) - 1, path
        if adaptive:
            nxt = sub.choose_next(current, destination, rng, epsilon, visited)
        else:
            options = sorted(world.available_neighbours(current))
            if options:
                best = max(sub.cells[n].beacon for n in options)
                candidates = [n for n in options if sub.cells[n].beacon >= best - 1e-12]
                nxt = rng.choice(candidates)
            else:
                nxt = None
        if nxt is None or nxt in world.blocked:
            break
        if nxt == current:
            continue
        if nxt in visited:
            break
        path.append(nxt)
        visited.add(nxt)
        current = nxt
        sub.consume_resource(current)
    return current == destination, len(path) - 1, path


def _learn_from_path(world: World, path: list[int], success: bool,
                     config: Config, rng: random.Random) -> None:
    sub = world.substrate
    destination = world.destination
    if success:
        reward = 1.0 / max(1, len(path) - 1)
        for a, b in zip(path[:-1], path[1:]):
            sub.update_edge_value(a, destination, b, reward, config.learning_rate)
            sub.cells[a].last_successful_edge = b
            sub.cells[a].local_successes += 1
            sub.cells[a].local_failures = max(0, sub.cells[a].local_failures - 1)
    else:
        for a, b in zip(path[:-1], path[1:]):
            sub.update_edge_value(a, destination, b, -0.25, config.learning_rate)
            sub.cells[a].local_failures += 1
            sub.adapt_operation(a, rng)


def run_condition(config: Config, adaptive: bool, seed: int) -> List[Dict]:
    rng = random.Random(seed)
    world = World.create(config, rng)
    rows: List[Dict] = []
    initial_edges = world.substrate.edge_count()
    for episode in range(config.episodes):
        successes = 0
        successful_hops = []
        total_hops = 0
        epsilon = (config.exploration_start +
                   (config.exploration_end - config.exploration_start) *
                   (episode / max(1, config.episodes - 1)))
        for _ in range(config.packets_per_episode):
            ok, hops, path = _deliver_packet(world, rng, config.max_hops, adaptive, epsilon)
            total_hops += hops
            if ok:
                successes += 1
                successful_hops.append(hops)
            if adaptive:
                _learn_from_path(world, path, ok, config, rng)
        if adaptive:
            world.substrate.adapt_structure(
                config.max_degree, config.connection_add_probability,
                config.prune_threshold, world.destination
            )
        world.substrate.reset_resources()
        rows.append({
            "condition": "adaptive" if adaptive else "fixed_random",
            "episode": episode + 1,
            "delivery_rate": successes / config.packets_per_episode,
            "mean_successful_hops": (sum(successful_hops) / len(successful_hops)
                                     if successful_hops else None),
            "mean_hops_per_packet": total_hops / config.packets_per_episode,
            "edge_count": world.substrate.edge_count(),
            "initial_edge_count": initial_edges,
            "epsilon": epsilon,
        })
    return rows


def run_experiment(config: Config) -> tuple[list[dict], dict]:
    baseline = run_condition(config, adaptive=False, seed=config.seed)
    adaptive = run_condition(config, adaptive=True, seed=config.seed + 1)
    rows = baseline + adaptive

    def mean(values):
        return sum(values) / len(values) if values else 0.0

    tail = max(1, config.episodes // 5)
    base_tail = [r["delivery_rate"] for r in baseline[-tail:]]
    adapt_tail = [r["delivery_rate"] for r in adaptive[-tail:]]
    summary = {
        "configuration": asdict(config),
        "baseline_final_window_delivery_rate": mean(base_tail),
        "adaptive_final_window_delivery_rate": mean(adapt_tail),
        "adaptive_minus_baseline": mean(adapt_tail) - mean(base_tail),
        "baseline_final_edge_count": baseline[-1]["edge_count"],
        "adaptive_final_edge_count": adaptive[-1]["edge_count"],
        "interpretation": "Descriptive single-seed prototype result only. Repeat across independent seeds and add ablations before making research claims.",
    }
    return rows, summary
