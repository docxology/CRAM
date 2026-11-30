# experiments/

One script per experiment: fits, searches, timing and exports. Run every script from this folder with the repository's Python.

- **Key files.** `sudoku.py` (Table 2 Sudoku: `diag`, `search`, `final`, `time`, `rows`), `maze_unique.py` and `maze_unique_fit_time.py`, `hand_set.py`, `nqueens_offset.py`, `nqueens_free.py`, `graph_coloring.py`, `maze_hard_latent.py`, `training_methods.py` and `training_curves.py`, `data_efficiency.py`, and the `*_export.py` scripts that write `../results/`. `recipes/` holds the selected settings. `runs/` holds outputs.
- **Run.** Commands per table and figure: `REPRODUCING.md`. Each script's docstring states its energy, training rule, search and options. On Slurm use `slurm/gpu.sbatch` and `slurm/cpu.sbatch`.
- **Constraints.** `runs/` is ignored by git except `runs/table/`; the records there are data, so do not edit them by hand and rerun the script that writes them. The test split is scored once per final run; tune on `dev10k`, `dev100` or `train900`. Final scripts refuse a test run until the development run or frozen recipe exists. Do not rename run folders or row keys (`CRAM-S`, `CU13`, `NQ/nq11`, `ALT`, `CRAM-HE`, `CHE8-mu`, `cram-0-fit`, `cram-sgd-fg`, `cram-latent-zmu`).
