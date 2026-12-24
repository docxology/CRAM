# Documentation index

> Fork documentation. This repository is the docxology fork of the upstream Prefrontal-AI/CRAM repository. The files listed here as "fork" were added by the fork; the table identifies core upstream files and any fork changes relevant to this guide. The [paper](https://arxiv.org/abs/2611.17309) is by Benjamin Hoover, Hugh Blayney, and James C. R. Whittington.

| Document | Origin | What it holds |
| --- | --- | --- |
| [`../README.md`](../README.md) | upstream, with a fork section appended | Purpose, quickstart, citation, license, fork documentation |
| [`../REPRODUCING.md`](../REPRODUCING.md) | upstream | Layout, setup, data, trained models, the command behind each table and figure, what was checked |
| [`../AGENTS.md`](../AGENTS.md) | upstream | Facts a coding agent needs: environment, compute, locations, ground truth, naming rules |
| [`../checkpoints/README.md`](../checkpoints/README.md) | upstream, with fork verifier notes | Trained models, tensor descriptions, and how to verify the checkpoint hashes |
| [`../baselines/README.md`](../baselines/README.md) | upstream | Wrappers for the baselines, their locations and variables |
| [`../CITATION.cff`](../CITATION.cff) | fork | Citation metadata for the paper |
| [Companion manuscript](manuscript/README.md) | fork | Section index for the companion documentation |
| [Render guide](rendering.md) | fork | Pinned Template commands for building and validating the PDF and HTML |
| [`manuscript/config.yaml`](manuscript/config.yaml) | fork | Template settings for PDF and HTML |
| [`../LICENSE`](../LICENSE) | upstream | Apache License 2.0 |
| [`AGENTS.md`](AGENTS.md) | fork | Notes for agents editing this folder |
| [`../.github/workflows/tests.yml`](../.github/workflows/tests.yml) | fork | CPU-only offline CI; the tests it covers are listed in [`manuscript/02-reproduction.md`](manuscript/02-reproduction.md) |

Folder guides for coding agents (fork): [`cram/`](../cram/AGENTS.md), [`experiments/`](../experiments/AGENTS.md), [`checkpoints/`](../checkpoints/AGENTS.md), [`baselines/`](../baselines/AGENTS.md), [`scripts/`](../scripts/AGENTS.md), [`tests/`](../tests/AGENTS.md), [`results/`](../results/AGENTS.md), [`slurm/`](../slurm/AGENTS.md).

## Companion manuscript

Start with the [overview](manuscript/00-overview.md).

| File | Content |
| --- | --- |
| [`manuscript/00-overview.md`](manuscript/00-overview.md) | What CRAM is, in the fork's own words, and how the companion is scoped |
| [`manuscript/01-code-map.md`](manuscript/01-code-map.md) | Paper concept to code, with file:line pointers |
| [`manuscript/02-reproduction.md`](manuscript/02-reproduction.md) | How to reproduce and check, and what a non-GPU host can do |
| [`manuscript/03-results-ledger.md`](manuscript/03-results-ledger.md) | Which repository file holds each reported number |
| [`manuscript/04-references.md`](manuscript/04-references.md) | The paper, the upstream repository, the data sources named in the repository |

## Source of truth

The numbers in the paper come from files in the repository, listed in "Which file holds which result" in [`REPRODUCING.md`](../REPRODUCING.md). The companion quotes numbers only from named repository files and adds no result of its own.

## Fork changes

Changes relative to upstream Prefrontal-AI/CRAM:

- **Documentation.** `docs/` (this index, the companion manuscript and the render guide), the fork notes in `README.md`, `checkpoints/README.md` and the `AGENTS.md` files.
- **Checkpoint integrity.** `checkpoints/load.py` (`verify` and `check`; a manifest mismatch exits with a failing status), `checkpoints/evaluate.py` (verify before loading), `baselines/fprm/common.py` (pinned checkpoint and config digests, `weights_only=True`), and allowlist checkpoint loaders for untrusted baseline checkpoints (`baselines/eqr/safe_load.py`, `baselines/gram/score.py`, `baselines/frm/`).
- **Data integrity.** SHA-256 pins and checks in `cram/maze_learned.py`, `cram/maze_unique.py`, `cram/nqueens_data.py`, `cram/graph_coloring_data.py` and `scripts/prepare_data.py`; explicit `SystemExit` checks replacing `assert` for external state, so the checks still run under `python -O`.
- **Test gating.** Development gates in `experiments/sudoku.py`, `experiments/maze_unique.py`, `experiments/hand_set.py` and `experiments/maze_hard_latent.py`; graph-coloring summary independence in `experiments/graph_coloring.py`.
- **CPU-only CI.** `.github/workflows/tests.yml`.
