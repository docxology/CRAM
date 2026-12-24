# checkpoints/

The trained weights of every CRAM model in the paper, a loader and an evaluator. Each file is a byte copy of an untracked run file.

- **Key files.** `manifest.json` (run folder, SHA-256 and recorded score per model; written by `scripts/collect_checkpoints.py`), `load.py` (`names`, `path`, `load`, `verify`, `check`), `evaluate.py` (one function per task), `README.md` (tensors and models).
- **Run (from the repository root).** `uv run python checkpoints/load.py` checks every hash. `uv run python checkpoints/evaluate.py --seeds 0 1 2` rebuilds each model, searches the test set (Sudoku: the 10,000 development puzzles by default) and exits with status 0 only if every score equals its record. Needs one NVIDIA GPU and the datasets.
- **Constraints.** Do not edit weights, `final.json` or `manifest.json` by hand. Regenerate with a refit and `scripts/collect_checkpoints.py`. Do not rename the model names or seed folders.
