# Reproduction guide

Companion documentation for the docxology fork. The detailed commands are in the [upstream reproduction guide](https://github.com/docxology/CRAM/blob/78eed9162b757af910a4312c63fe02a1ec02ac45/REPRODUCING.md); this page is a short route through it and a statement of what each check shows.

## What you need

- Use an NVIDIA GPU for the full reproduction, including the Triton Sudoku search kernels (`cram/cram_sudoku_general.py:47`). The authors used one NVIDIA H200 and one CPU thread for CPU fit times (`REPRODUCING.md` "Setup").
- Python 3.12 or later and `torch==2.11.0`, from `pyproject.toml`. On Linux the lock selects the CUDA build specified by the authors.
- [uv](https://docs.astral.sh/uv/), with `uv sync`.
- On a Slurm cluster, run commands inside jobs (`slurm/gpu.sbatch`, `slurm/cpu.sbatch`), not on a login node (`AGENTS.md` "Compute").

## Checks and what they establish

| Check | Command (from the repository root unless noted) | What it shows | Reported scope |
| --- | --- | --- | --- |
| Checkpoint integrity | `uv run python checkpoints/load.py` | Verifies the files against the SHA-256 digests in the manifest. A mismatch exits with a nonzero status before any model is loaded. | File integrity, as described in `checkpoints/README.md` and implemented in `checkpoints/load.py:45-63` |
| Unit tests | `uv run pytest` | The energies, searches, losses, adjoint and operation counter agree with brute-force or dense references | 102 tests in this fork (the authors report 91) [@cram-author-notes, verification summary] |
| Trained-model scores | `uv run python checkpoints/evaluate.py --seeds 0 1 2` | Each shipped model, searched by the paper's search, scores what its manifest record says. Exit status 0 only if every score equals its record | The authors checked the full non-Sudoku test sets and 10,000 Sudoku development puzzles [@cram-author-notes, verification summary] |
| Refit | `python sudoku.py diag`, `python maze_unique.py train ...` from `experiments/` | The authors obtained byte-identical Sudoku-Extreme and Maze-Unique `model.pt` files on an NVIDIA H200. | Reported in `REPRODUCING.md` under “What was checked from this layout” |

The per-table commands are in `REPRODUCING.md` under "Reproducing the results". Run them from `experiments/`.

## Data

`scripts/prepare_data.py` downloads and splits the datasets into `data/` (override with `CRAM_DATA`). The upstream sources and revisions are named in `REPRODUCING.md` "Data" and in the module docstrings (`cram/maze_unique.py:5`, `cram/maze_learned.py:3`, `cram/graph_coloring_data.py:4`). `cram/nqueens_data.py` and `cram/graph_coloring_data.py` pin the SHA-256 of the GRAM-built arrays; every loader and the `multi-solution` builder check them. Datasets, run outputs and clones of baseline code are not tracked by git, except `experiments/runs/table/` (`.gitignore`, `AGENTS.md` "Locations").

## Rules that keep results valid

From `AGENTS.md`:

- The test split is scored once per final run. Tune on `dev10k`, `dev100` or `train900`.
- A change to `cram/` or to a fit or search function requires a refit and a comparison of `model.pt` hashes with `checkpoints/manifest.json`, then `checkpoints/evaluate.py`.
- Do not edit `experiments/runs/table/`, `baselines/records/` or `results/` by hand; rerun the script that writes them.
- Do not rename run labels; the tracked records name them.

## Checking on a host without a GPU

On a CPU host, use the CPU fit-time commands for [Table 2 Sudoku-Extreme](https://github.com/docxology/CRAM/blob/ed4c1daf13d004016d0d54e07bd8c3f573df55c4/REPRODUCING.md#L145-L155)
and [Table 2 Maze-Unique](https://github.com/docxology/CRAM/blob/ed4c1daf13d004016d0d54e07bd8c3f573df55c4/REPRODUCING.md#L160-L173).
The [Table 3 graph-coloring recipe](https://github.com/docxology/CRAM/blob/ed4c1daf13d004016d0d54e07bd8c3f573df55c4/REPRODUCING.md#L204-L209)
also includes a CPU fit for the model used in the test scores. The GPU fit in
that recipe supplies the timed result. Run the Sudoku-Extreme `search` and
`final` commands on a CUDA host.

The fork's macOS documentation pass used `pytest --collect-only` in an isolated
environment to enumerate the cases described in the author's verification notes
[@cram-author-notes]. Use `pytest` to execute them.

### What the CPU workflow covers

The GitHub-hosted CPU workflow installs the locked dependencies from `uv.lock` with the CPU build of PyTorch in place of the CUDA build. It runs the tests that execute without an NVIDIA GPU or prepared datasets. The job log records the passing, skipped and deselected tests for this selection. [CPU test job](https://github.com/docxology/CRAM/actions/runs/46928426982/job/143629877387)

| Group | In CI |
| --- | --- |
| `baselines/flops/test_fullcount.py` | Runs on CPU |
| `tests/` Maze, graph coloring, N-Queens, hand set, training-method SGD and kernel | Runs on CPU |
| `tests/test_cram_sudoku.py`, `tests/test_cram_sudoku_general.py`, skipped without a CUDA device | Skipped by the tests themselves |
| `test_conflict_couplings_nonnegative`, which imports Triton | Deselected |
| `test_fit_loss_matches_rows` (N-Queens), reads the prepared `nqueens-8` dataset | Deselected |
| `test_maze_task_builds_the_chosen_kernel`, reads the prepared `maze-30x30-unique-1k` dataset | Deselected |

Full-suite verification also covers the GPU cases and tests that read datasets from `scripts/prepare_data.py`.

## What was and was not rerun upstream

`REPRODUCING.md` "What was checked from this layout" lists what the authors reran (the tests, `evaluate.py`, fresh Sudoku and Maze-Unique fits, the exporters) and what they did not (the full Sudoku test, tuning and selection stages, the training-method and data-efficiency studies, every baseline fit). The fork did not rerun any of these.
