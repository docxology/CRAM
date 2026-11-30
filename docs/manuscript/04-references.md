# References

Companion documentation for the docxology fork.

## The paper

Benjamin Hoover, Hugh Blayney and James C. R. Whittington. "Classical Energies Learn to Reason 1,000x Faster than Looped Models." arXiv:2611.17309, 2026. <https://arxiv.org/abs/2611.17309>

Metadata checked against the arXiv API record for 2611.17309 (categories cs.AI and cs.LG). arXiv lists no DOI, so none is given here.

BibTeX: see the Citation section of [`../../README.md`](../../README.md) and [`../../CITATION.cff`](../../CITATION.cff).

## The code

- Upstream repository: Prefrontal-AI/CRAM (<https://github.com/Prefrontal-AI/CRAM>), Apache License 2.0. This fork keeps the upstream `LICENSE` unchanged.
- The authors' blog post, as linked in `README.md`: <https://prefrontal.ai/news/cram/>.

## Data sources named in the repository

Each is named, with its revision, in `REPRODUCING.md` "Data" and in the module docstrings.

| Task | Source | Where it is named |
| --- | --- | --- |
| Sudoku-Extreme | Hugging Face `sapientinc/sudoku-extreme` | `REPRODUCING.md`; `scripts/prepare_data.py` |
| Maze-Unique | Hugging Face `locuslab/EqR-data` | `REPRODUCING.md`; `cram/maze_unique.py` docstring |
| Maze-Hard | Hugging Face `sapientinc/maze-30x30-hard-1k` | `REPRODUCING.md`; `cram/maze_learned.py` docstring |
| N-Queens, graph coloring | GRAM's dataset builders (`ahn-ml/gram-release`) | `REPRODUCING.md`; `cram/nqueens_data.py`, `cram/graph_coloring_data.py` docstrings |

## Baselines

The baselines (HRM, TRM, TRMP, EqR, EBR, GRAM, FRM, FPRM) run from their authors' code, cloned into `third_party/` by `baselines/fetch.sh`; see [`../../baselines/README.md`](../../baselines/README.md) for each repository and commit.
