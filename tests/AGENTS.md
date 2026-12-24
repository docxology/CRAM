# tests/

Pytest tests for the library and the run scripts. `pyproject.toml` sets `testpaths` to this folder plus `baselines/flops/test_fullcount.py`, and `pythonpath` to `experiments` and `baselines/flops` so the run scripts import by name.

- **Key files.** `test_cram_sudoku*.py`, `test_cram_maze.py`, `test_cram_maze_hard_simple.py` (fixed point and adjoint against a dense solve), `test_cram_nqueens.py`, `test_cram_graph_coloring.py`, `test_hand_set.py`, `test_nq_offset_fit.py`, `test_training_methods_*.py`.
- **Run.** From the repository root: `uv run pytest`. `REPRODUCING.md` states 102 tests, about 2 minutes on one NVIDIA GPU. Without a GPU, 85 of the 102 tests pass, 13 Sudoku tests skip and 4 need Triton or prepared data; `.github/workflows/tests.yml` runs that CPU subset and `docs/manuscript/02-reproduction.md` lists it.
- **Constraints.** Tests compare against brute-force or dense references; keep them real, with no mocks of the energies or searches. A change to `cram/` needs a green run on a GPU host before it is called done.
