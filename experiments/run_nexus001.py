from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from nexus.config import Config
from nexus.experiment import run_experiment


def main() -> None:
    parser = argparse.ArgumentParser(description="Run NEXUS-001 signal-routing experiment")
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--episodes", type=int, default=250)
    parser.add_argument("--units", type=int, default=1000)
    args = parser.parse_args()
    if args.units != 1000:
        parser.error("This validated prototype currently supports --units 1000 only.")
    config = Config(seed=args.seed, episodes=args.episodes)
    rows, summary = run_experiment(config)
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)
    with (output_dir / "episode_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("\n=== NEXUS-001: Distributed Signal Routing ===")
    print(f"Units: {config.units} ({config.width} x {config.height})")
    print(f"Episodes: {config.episodes}; seed: {config.seed}")
    print(f"Baseline final-window delivery: {summary['baseline_final_window_delivery_rate']:.3f}")
    print(f"Adaptive final-window delivery: {summary['adaptive_final_window_delivery_rate']:.3f}")
    print(f"Difference: {summary['adaptive_minus_baseline']:+.3f}")
    print(f"Adaptive final edge count: {summary['adaptive_final_edge_count']}")
    print("\nNote: a single run is a prototype observation, not scientific proof.")


if __name__ == "__main__":
    main()
