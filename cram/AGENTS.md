# cram/

The library: data loaders, pairwise energies with their losses, search kernels, operation counts. Installed as the `cram` package (`pyproject.toml`).

- **Key files.** `cram_sudoku_general.py` (the Sudoku model of the paper, `GeneralSearch`), `cram_sudoku_search.py` (data loader, base `Search`), `cram_sudoku.py` and `cram_sudoku_sparse.py` (same-digit energy, hand-set search), `cram_maze.py` and `maze_unique.py` (Maze-Unique energy, loss, Gibbs search), `cram_maze_hard_simple.py`, `cram_maze_hard_graph.py`, `maze_h3.py`, `latent_settle_triton.py` (Maze-Hard hidden layer and adjoint), `cram_nqueens.py`, `cram_graph_coloring.py` with `nqueens_data.py` and `graph_coloring_data.py`, `opcount.py`, `table.py`, `paths.py`.
- **Read first.** The module docstring: each states its equation, inputs and dimension names. `docs/manuscript/01-code-map.md` maps concepts to lines.
- **Check.** From the repository root: `uv run pytest` (one NVIDIA GPU). The Sudoku kernels are Triton.
- **Constraints.** Training never differentiates through a solver or relaxation; the Maze-Hard hidden layer uses the adjoint at the fixed point. After any change here, refit and compare `model.pt` hashes with `checkpoints/manifest.json`, then run `checkpoints/evaluate.py`. Do not rename run labels used by the tracked records.
