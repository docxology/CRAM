# baselines/

Wrappers that train, score and count each baseline with its authors' code. The wrappers do not hold that code; `fetch.sh` clones each repository at the paper's commit into `third_party/`.

- **Key files.** `README.md` (locations, variables, per-baseline notes), `clock.py` (fit clock), `collect.py` (writes `records/` and `results/baseline-fit-times.json`), `flops/fullcount.py` (operation counter), `flops/test_fullcount.py` (its tests, part of `pytest`), one folder per baseline (`hrm`, `trm`, `trmp`, `eqr`, `ebr`, `gram`, `frm`, `fprm`, `dynamics`, `sweep`).
- **Run.** From this folder, for example `sbatch trm/fit.sbatch sudoku 0`. Each baseline has its own Python environment named at the top of its job script. The wrappers compile, but no baseline was trained again from this layout; see `README.md`.
- **Constraints.** `records/` holds tracked data: do not edit by hand, rerun `collect.py`. `runs/` and `third_party/` are ignored by git. The FRM fits need `FRM_CAMPAIGNS`, an earlier campaign folder, and cannot be repeated from this repository alone.
