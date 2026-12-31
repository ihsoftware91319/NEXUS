# NEXUS-001 — Foundational Substrate and Signal Routing

**Status:** prototype implemented; scientific validation incomplete.

## Research question
Can locally interacting computational cells use bounded memory and constrained structural adaptation to maintain distributed signal delivery?

## Substrate
- 1,000 cells on a 40 × 25 lattice.
- Local four-neighbour lattice at initialisation.
- Optional links may connect nearby cells.
- Each cell has destination-specific edge memory and one operation: SELECT, MIX, DELAY, or RECUR.
- Resources are bounded and replenished between episodes.

## Environment and scaffold
Interior cells are randomly blocked. Source and destination are opposite corners. A destination beacon is diffused through synchronous local neighbour updates before routing. This is an explicit environmental scaffold; the system does not independently discover the destination.

## Conditions
1. Fixed beacon-following baseline: no learning, operation mutation, or rewiring.
2. Adaptive condition: local memory updates, bounded operation mutation after repeated failures, and constrained local rewiring.

This is an initial engineering comparison, not a fully matched ablation study. Conditions use separate deterministic random streams (seed and seed + 1).

## Metrics
- Packet delivery rate per episode.
- Mean successful path length.
- Mean hops per packet.
- Edge count.

## Known limitations
- One seed is insufficient for inference.
- The adaptive condition may not outperform the fixed beacon baseline.
- The beacon can make the task easy and dominate learning.
- Operation and topology adaptation have not been isolated by ablations.
- The implementation does not establish a novel computational capability.

## Required next validation
1. Run at least 30 independent seeds.
2. Report mean effect and uncertainty interval.
3. Add connection-only, memory-only, operation-only, and combined ablations.
4. Add dynamic obstacles and test recovery after disruption (NEXUS-002).
5. Include held-out obstacle configurations and transfer tests.
6. Audit information access for fairness.
