# CRAM API reference

CRAM is a docxology fork of [Prefrontal-AI/CRAM](https://github.com/Prefrontal-AI/CRAM). The package exposes pairwise-energy models and loading/evaluation helpers under `cram/` and reproduces the upstream baselines through `baselines/` and `scripts/`.

## Public surface

- `cram/` — core model, checkpoint loading and reasoning/search interfaces.
- `baselines/` — pinned baseline dynamics/data/scoring implementations.
- `scripts/` — thin runners for reproduction/checkpoint verification.
- Tests: `uv run --locked python -m pytest -q` (see [docs/verification.md](../verification.md)).

## Layout and provenance

See [README.md](../../README.md), [docs/README.md](../README.md) and [CITATION.cff](../../CITATION.cff) for upstream attribution and fork changes.
