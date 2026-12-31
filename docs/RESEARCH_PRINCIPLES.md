# NEXUS Research Principles

## Purpose
NEXUS investigates whether useful computational behaviours can arise from local interactions, adaptive organisation, and closed-loop experimentation. Emergence is an empirical question, not an assumption.

## Operational discipline
For every proposed capability, specify observable input-output behaviour, task and environment distribution, what was explicitly programmed, allowed local information and resources, comparison baselines, ablations, and measurable success/failure/transfer criteria.

## Evidence ladder
1. Unexpected observation.
2. Reproducible behaviour across seeds and runs.
3. Intervention-supported mechanism.
4. Generalisation to held-out environments or tasks.
5. Capability claim after competing explanations are tested.

Do not skip levels. Novelty also requires a literature review.

## Minimum controls
- Fixed-architecture baseline.
- Mechanism-specific ablations.
- Matched compute, information, and resource budgets.
- Multiple independent random seeds.
- Uncertainty intervals and effect sizes.
- Held-out environments for transfer.
- Transparent reporting of null and negative outcomes.

## Reproducibility record
Record repository commit, Python version, configuration, seed, environment generation, metrics, and output checksums.

## Safety and scope
The prototype must not execute arbitrary generated code or access external systems. Keep operations bounded, resource-limited, and testable.
