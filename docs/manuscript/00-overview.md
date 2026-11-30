# CRAM companion: overview

> Companion documentation for the docxology fork of Prefrontal-AI/CRAM. It was written for the fork. It is not the paper and not an upstream file. It describes what the code in this repository implements and how to reproduce it. For the science, read the paper: Benjamin Hoover, Hugh Blayney and James C. R. Whittington, "Classical Energies Learn to Reason 1,000x Faster than Looped Models", arXiv:2611.17309 ([abstract](https://arxiv.org/abs/2611.17309)).

## Scope and rules of this companion

- It adds no result. Every number appears with the repository file it comes from.
- It paraphrases; it does not reproduce the paper's text.
- Pointers have the form `path:line` and refer to the files as committed in this fork. Recheck them after code changes.
- Table numbers are those of the paper, as `REPRODUCING.md` uses them: Table 2 is Sudoku-Extreme and Maze-Unique, Table 3 is N-Queens and graph coloring.

## What the code implements

CRAM is a pairwise energy over discrete cell states. A board is a choice of one state per cell; the energy sums a learned cost for every pair of cells plus a learned input cost per cell. Lower energy is a better board (`experiments/sudoku.py:16`, `checkpoints/README.md`). The code has four parts:

1. **Energy.** One free cost table per cell pair (Sudoku: a 9 x 9 table for each of 3,240 pairs) or one shared table per grid offset (Maze: a 2 x 2 table per offset). No rule of the puzzle is written into the learned energies; the fit must find which cells interact (`experiments/sudoku.py:16-22`).
2. **Fit.** Pseudolikelihood: each free cell's labeled value is scored given the labeled values of all other cells, so a fit evaluates the energy at the solved board and runs no search. Training never differentiates through a solver (`experiments/sudoku.py:23`, `AGENTS.md` "Training rule").
3. **Search.** Single-cell heat-bath moves (focused Gibbs sampling) with several chains per puzzle, a falling temperature and restarts (`cram/cram_sudoku_general.py:151`, `cram/cram_sudoku_search.py:155`).
4. **Stopping.** The energy decides when to stop: a chain stops when its energy is at or below a threshold taken from the training solutions (`experiments/sudoku.py:37-44`, `--stop fit`).

Maze-Hard adds a hidden layer on the open cells whose fixed point is found by relaxation; its parameter gradient comes from the adjoint at that fixed point (`cram/cram_maze_hard_simple.py:1-24`).

## Headline numbers, with their source

| Quantity | Value | File |
| --- | --- | --- |
| Sudoku-Extreme test puzzles solved | 99.996% | `README.md` result table |
| Sudoku-Extreme parameters | 263,169 (about 7,700 nonzero) | `README.md`, `checkpoints/README.md` |
| Sudoku-Extreme training time | 42 ms | `README.md` |
| Maze-Unique test mazes solved | 100% | `README.md` |
| Maze-Unique parameters | 18 | `README.md`, `checkpoints/README.md` |
| Maze-Unique training time | 132 ms | `README.md` |

Details and the per-seed records are in [03-results-ledger.md](03-results-ledger.md).

## Reading order

1. [01-code-map.md](01-code-map.md): which file implements which concept.
2. [02-reproduction.md](02-reproduction.md): what to run, and what each check proves.
3. [03-results-ledger.md](03-results-ledger.md): where each reported number lives.
4. [04-references.md](04-references.md): the paper, the upstream repository, the data sources.
