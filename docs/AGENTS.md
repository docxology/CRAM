# docs/

This folder holds the [documentation index](README.md) and the companion manuscript consumed by Template. Follow the [render guide](rendering.md) to build and validate the PDF and HTML.

- **Key files.** `README.md` (index), `manuscript/00-overview.md` to `manuscript/04-references.md`.
- **Check.** Every relative link must resolve. Every `file:line` pointer in `manuscript/01-code-map.md` must still land on the named symbol; recheck with `grep -n` after any change to `cram/` or `experiments/`.
- **Constraints.** No new scientific claim, number or result: each number is quoted from a named repository file. Do not copy text from the paper; summarize and cite arXiv:2611.17309. Do not edit records in `experiments/runs/table/`, `baselines/records/` or `results/` by hand. Do not rename run labels (`CRAM-S`, `CU13`, `NQ/nq11`, `ALT`, `CRAM-HE`, `CHE8-mu`, `cram-0-fit`, ...). Manuscript sources live under `docs/manuscript/`, never in a root `manuscript/` folder. American English; no absolute local paths or secrets.
