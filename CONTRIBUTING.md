# Contributing to NEXUS

NEXUS is an experimental research codebase. Contributions should improve clarity, reproducibility, testability, or scientific quality.

## Before proposing a change
- Read the research principles and relevant experiment protocol.
- Open an issue for substantial design changes.
- State the hypothesis or engineering problem addressed.
- Do not present an untested idea as an established capability.

## Code expectations
- Python 3.10+; standard library by default.
- Keep mechanisms bounded and inspectable.
- Add or update tests for behavioural changes.
- Preserve deterministic seed handling where possible.
- Document configuration, assumptions, and limitations.
- Never commit credentials, personal data, generated caches, or unreviewed large outputs.

## Validation
~~~bash
python -m unittest discover -s tests -v
python -m experiments.run_nexus001
~~~

Negative results, failed hypotheses, and null effects are valid contributions. Do not remove inconvenient results or make causal claims from a single seed.
