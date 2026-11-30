# Results ledger

Companion documentation for the docxology fork. This page lists which repository file holds each reported number. It adds no result. Every value below is quoted from the named file; where a value is a record, the record is the source of truth, not this page.

## Quoted values

| Quantity | Value | Source file |
| --- | --- | --- |
| Sudoku-Extreme, test puzzles solved | 99.996% | `README.md` (result table) |
| Sudoku-Extreme, parameters | 263,169 learned; about 7,700 nonzero | `README.md`; `checkpoints/README.md` |
| Sudoku-Extreme, nonzero costs of the three fits | 7,716, 7,750 and 7,761 | `REPRODUCING.md` (Table 2: Sudoku-Extreme); `checkpoints/README.md` |
| Sudoku-Extreme, test puzzles solved by the three fits | 412,768, 412,770 and 412,769 of 412,786 | `REPRODUCING.md` (Table 2: Sudoku-Extreme) |
| Sudoku-Extreme, seed 0 recorded test score | 412,768 solved of 412,786, 18 budget failures, 0 wrong stops | `checkpoints/manifest.json` (`sudoku-extreme`, seed 0, `expected`) |
| Sudoku-Extreme, search settings | hi 0.40, lo 0.31, theta 0.45 (multiples of the temperature unit) | `REPRODUCING.md`; `experiments/sudoku.py:6` |
| Sudoku-Extreme, training time | 42 ms | `README.md` |
| Maze-Unique, test mazes solved | 100% (1,000 of 1,000 for every seed) | `README.md`; `REPRODUCING.md` (Table 2: Maze-Unique) |
| Maze-Unique, parameters | 18 | `README.md`; `checkpoints/README.md` |
| Maze-Unique, training time | 132 ms | `README.md` |
| N-Queens parameters | 113 (8 x 8) and 181 (10 x 10) | `checkpoints/README.md` |
| Graph-coloring parameters | 7,332 learned, 869 nonzero (8 vertices); 18,660 learned, 475 nonzero (10 vertices) | `checkpoints/README.md` |
| Maze-Hard parameters | 29 | `checkpoints/README.md` |
| Maze-Hard, test mazes solved | 999 of 1,000 for every seed | `REPRODUCING.md` (Maze-Hard) |
| Maze-Hard, reported fit time | 25.6 s (one cold fit of seed 0) | `REPRODUCING.md` (Maze-Hard) |
| Unit tests | 91 | `REPRODUCING.md` (Setup) |

## Where each table and figure reads from

This reproduces the "Which file holds which result" table of `REPRODUCING.md` in abbreviated form; that table is authoritative.

| Paper item | Files | Written by |
| --- | --- | --- |
| Table 2, CRAM rows | `experiments/runs/table/*.json` | `sudoku.py rows`, `maze_unique.py rows`, `hand_set.py rows` |
| Table 2, baseline fit times and scores | `results/baseline-fit-times.json`, `baselines/records/` | `baselines/collect.py` |
| Operation counts | `results/op-counts.json`, `results/flop-counts.json` | `baselines/flops/fc2_export.py`, `baselines/flops/report.py` |
| Table 3 | `results/multi-solution-table.json`, `nqueens-results.json`, `graph-coloring-results.json`, `nqueens-coverage-ebr.json`, `ebr-comparison.json` | `multi_solution_export.py` and the exports it builds on; `baselines/ebr/comparison.py` |
| Compute figure | `results/cram-anytime/`, `results/compute-sweep/` | `compute_curve_export.py`, `baselines/sweep/build.py` |
| Difficulty figure | `results/difficulty/sudoku-difficulty.json` | `difficulty_export.py` |
| Data-efficiency figure | `results/sudoku-data-eff-shared-v99.json`, `results/sudoku-data-eff-baselines-v99.json` | `data_efficiency.py export`, `data_efficiency_baselines.py` |
| Training methods | `results/alt-training/` | `training_methods.py export`, `training_curves.py export*`, `training_methods_export.py` |
| Halting of looped models | `results/halting-full.json`, `results/looped-dynamics.json`, `results/ebr-halting.json` | `baselines/dynamics/`, `baselines/ebr/halting.py` |
| Maze-Hard table and figure | `experiments/runs/table/maze-hard__cram-latent-zmu.json`, `results/maze-hard-figure.json` | `maze_hard_latent.py score`, `maze_hard_figure_export.py` |
| Timed baseline fits | `baselines/records/table.md` and the per-fit JSON records | `baselines/collect.py` |

## Provenance notes

- The records record the commit that wrote them (`cram/table.py:24`).
- The checkpoints are byte copies of untracked run files; `checkpoints/manifest.json` holds the run folder and SHA-256 of each (`checkpoints/README.md`).
- The N-Queens and graph-coloring fits are deterministic; the three seeds of Table 3 for these tasks are seeds of the search (`checkpoints/README.md`).
