# .github/workflows/

GitHub Actions workflows added by the fork.

- **Key files.** `tests.yml`: CPU-only, offline pytest run on `ubuntu-latest`.
- **Constraints.** Actions are pinned to full commit SHAs. `permissions` stays `contents: read`; no secrets, deploys or schedules. Do not use the `runner` context in job-level `env`; set paths inside steps.
- **Coverage.** The tests CI runs and the ones it leaves to a GPU host are listed in `docs/manuscript/02-reproduction.md`. Change both together.
