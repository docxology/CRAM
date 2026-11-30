# scripts/

Data preparation and checkpoint collection. Run from the repository root.

- **Key files.** `prepare_data.py` (`sudoku`, `maze-unique`, `maze-hard`, `multi-solution`; writes `data/` or `CRAM_DATA`; checks a hash of each split), `sudoku_extreme_splits.json` (the official rows of every Sudoku split), `collect_checkpoints.py` (writes `checkpoints/manifest.json`).
- **Run.** `uv run python scripts/prepare_data.py sudoku` (needs about 32 GB of memory and writes 2 GB). N-Queens and graph coloring need `baselines/fetch.sh gram` first. Dataset revisions are in `REPRODUCING.md` "Data".
- **Constraints.** Do not edit `sudoku_extreme_splits.json`; it defines the splits that the records depend on. Test data is never used for tuning.
