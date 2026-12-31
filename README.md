# NEXUS
### An Experimental Science of Self-Organising Computation

NEXUS investigates whether useful computational behaviours can develop through local interaction, adaptive organisation, and experimental feedback—without directly programming each target behaviour.

**Status:** early research prototype. NEXUS has not demonstrated emergent intelligence, a new computational law, or superiority over established methods. Claims will require controlled evidence.

## Research programme
- **AION:** adaptive computational structures and organisation.
- **NOUMENON:** mechanism discovery and hypothesis formation.
- **EIDOLON:** detection and testing of candidate capabilities.
- **Experiment Engine:** interventions, measurement, reproducibility, and falsification.

Research cycle: **Observe → Experiment → Discover → Reorganise → Evolve**.

## NEXUS-001
The first prototype contains 1,000 computational cells on a 40 × 25 lattice. Cells exchange local signals, keep destination-specific memory, select from a bounded operation set, and adapt local connections under constraints.

The environment supplies an explicitly diffused destination beacon. This is an engineered scaffold, not an emergent discovery. The experiment compares a fixed beacon-following baseline with an adaptive condition.

### Run locally
Requirements: Python 3.10+; no third-party packages.

~~~bash
python -m experiments.run_nexus001
python -m unittest discover -s tests -v
~~~

Optional parameters:

~~~bash
python -m experiments.run_nexus001 --seed 7 --episodes 250 --units 1000
~~~

Outputs are written to outputs/episode_metrics.csv and outputs/summary.json. Generated outputs are ignored by Git by default.

## Scientific standards
Every claim must define the behaviour, baselines, ablations, resource and information budgets, random seeds, metrics, uncertainty, and falsification tests. A surprising result is not automatically emergence.

Read [Research principles](docs/RESEARCH_PRINCIPLES.md), [NEXUS-001 protocol](docs/experiments/NEXUS-001.md), and [Roadmap](docs/ROADMAP.md).

## Roadmap
- [x] Implement bounded local computational substrate.
- [x] Establish explicit environmental scaffold and fixed baseline.
- [x] Add unit tests and seed handling.
- [ ] Run at least 30 independent seeds and report uncertainty.
- [ ] Add controlled ablations.
- [ ] Develop NEXUS-002: structural adaptation under environmental disruption.
- [ ] Test transfer to unseen environments.
- [ ] Integrate capability detection and experiment-driven reorganisation.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Research criticism, reproducibility improvements, and negative results are welcome.

## License
No license has been assigned yet. Public visibility does not itself grant permission to reuse, distribute, or modify this repository.
