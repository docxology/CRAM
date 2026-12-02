# Reproduction guide

Companion documentation for the docxology fork. The authoritative instructions are [reproduction instructions](https://github.com/docxology/CRAM/blob/78eed9162b757af910a4312c63fe02a1ec02ac45/REPRODUCING.md); this page is a short route through it and a statement of what each check shows.

## What you need

- One NVIDIA GPU. The Sudoku search kernels are Triton kernels (`cram/cram_sudoku_general.py:47`, `REPRODUCING.md` "Setup"). The paper's times are from one NVIDIA H200 (`REPRODUCING.md` "Setup").
- Python 3.12 or later and `torch==2.11.0`, from `pyproject.toml`. On Linux the lock selects the CUDA build specified by the authors.
- [uv](https://docs.astral.sh/uv/), with `uv sync`.
- On a Slurm cluster, run commands inside jobs (`slurm/gpu.sbatch`, `slurm/cpu.sbatch`), not on a login node (`AGENTS.md` "Compute").

## Three levels of checking

| Level | Command (from the repository root) | What it shows | Cost (from `REPRODUCING.md`) |
| --- | --- | --- | --- |
| 1. Unit tests | `uv run pytest` | The energies, searches, losses, adjoint and operation counter agree with brute-force or dense references | The authors report 91 passing tests [@cram-author-notes, verification summary] |
| 2. Trained models | `uv run python checkpoints/evaluate.py --seeds 0 1 2` | Each shipped model, searched by the paper's search, scores what its manifest record says. Exit status 0 only if every score equals its record | The authors checked the full non-Sudoku test sets and 10,000 Sudoku development puzzles [@cram-author-notes, verification summary] |
| 3. Refit | `python sudoku.py diag`, `python maze_unique.py train ...` from `experiments/` | A fresh fit gives `model.pt` files byte-identical to the checkpoints on an NVIDIA H200 | seconds per model |

The per-table commands are in `REPRODUCING.md` under "Reproducing the results". Run them from `experiments/`.

## Data

`scripts/prepare_data.py` downloads and splits the datasets into `data/` (override with `CRAM_DATA`). The upstream sources and revisions are named in `REPRODUCING.md` "Data" and in the module docstrings (`cram/maze_unique.py:5`, `cram/maze_learned.py:3`, `cram/graph_coloring_data.py:4`). Datasets, run outputs and clones of baseline code are not tracked by git, except `experiments/runs/table/` (`.gitignore`, `AGENTS.md` "Locations").

## Rules that keep results valid

From `AGENTS.md`:

- The test split is scored once per final run. Tune on `dev10k`, `dev100` or `train900`.
- A change to `cram/` or to a fit or search function requires a refit and a comparison of `model.pt` hashes with `checkpoints/manifest.json`, then `checkpoints/evaluate.py`.
- Do not edit `experiments/runs/table/`, `baselines/records/` or `results/` by hand; rerun the script that writes them.
- Do not rename run labels; the tracked records name them.

## Checking on a host without a GPU

A host without an NVIDIA GPU cannot run the search kernels or the Table commands. It can still install the dependencies and list the tests. The fork's documentation pass did this in an isolated environment on a macOS host: `pytest --collect-only` listed the tests described in the author verification notes [@cram-author-notes]. Collection does not execute them, so it does not replace level 1.

### What the CPU workflow covers

`.github/workflows/tests.yml` runs on GitHub-hosted runners, which have no GPU. It installs the locked packages from `uv.lock` with the CPU build of torch 2.11.0 in place of the locked CUDA 12.8 build, and runs the tests that execute on a CPU without downloaded data. Run on a macOS CPU host with the workflow's commands, the result was 74 passed, 13 skipped and 4 deselected of 91.

| Group | Tests | In CI |
| --- | --- | --- |
| `baselines/flops/test_fullcount.py` | 17 | yes |
| `tests/` Maze, graph coloring, N-Queens, hand set, training-method SGD and kernel | 57 | yes |
| `tests/test_cram_sudoku.py`, `tests/test_cram_sudoku_general.py`, skipped without a CUDA device | 13 | skipped by the tests themselves |
| `test_conflict_couplings_nonnegative` (2 parametrized), imports Triton, which the CPU torch wheel does not install | 2 | deselected |
| `test_fit_loss_matches_rows` (N-Queens), reads the prepared `nqueens-8` dataset | 1 | deselected |
| `test_maze_task_builds_the_chosen_kernel`, reads the prepared `maze-30x30-unique-1k` dataset | 1 | deselected |

A green CPU run does not replace level 1: the Sudoku tests and the four deselected tests need a GPU host, with data from `scripts/prepare_data.py`.

## What was and was not rerun upstream

`REPRODUCING.md` "What was checked from this layout" lists what the authors reran (the tests, `evaluate.py`, fresh Sudoku and Maze-Unique fits, the exporters) and what they did not (the full Sudoku test, tuning and selection stages, the training-method and data-efficiency studies, every baseline fit). The fork did not rerun any of these.
