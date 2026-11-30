# slurm/

Job scripts. Submit from the repository root.

- **Key files.** `gpu.sbatch` and `cpu.sbatch` (run a command line from `experiments/` on one GPU or one CPU thread), `training_methods/` (stage scripts for the training-method study; each header states its stage and array indices).
- **Run.** `sbatch slurm/gpu.sbatch "<commands>"`, `sbatch slurm/cpu.sbatch "<commands>"`, `sbatch --array=0-9 slurm/training_methods/tune.sbatch`. A stage whose output exists is skipped, so a stopped job can be submitted again. The scripts name no partition; the cluster default applies.
- **Constraints.** Do not run fits, searches or tests on a login node. Keep run-folder labels (`ALT`, `ALT-sgd`, `ALT-free`) unchanged.
