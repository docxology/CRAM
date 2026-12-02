# References

Companion documentation for the docxology fork.

## The paper

Benjamin Hoover, Hugh Blayney and James C. R. Whittington. "Classical Energies Learn to Reason 1,000x Faster than Looped Models." [arXiv preprint](https://arxiv.org/abs/2611.17309), 2026 [@hoover-cram].

Metadata checked against the [arXiv record](https://arxiv.org/abs/2611.17309) (categories cs.AI and cs.LG). arXiv lists no DOI, so none is given here.

BibTeX: see the Citation section of [repository README](https://github.com/docxology/CRAM/blob/78eed9162b757af910a4312c63fe02a1ec02ac45/README.md#citation) and [`CITATION.cff`](https://github.com/docxology/CRAM/blob/78eed9162b757af910a4312c63fe02a1ec02ac45/CITATION.cff).

## The code

- Upstream repository: Prefrontal-AI/CRAM (<https://github.com/Prefrontal-AI/CRAM>), [Apache License](https://www.apache.org/licenses/LICENSE-2.0). This fork keeps the upstream `LICENSE` unchanged.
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

The baselines (HRM, TRM, TRMP, EqR, EBR, GRAM, FRM, FPRM) run from their authors' code, cloned into `third_party/` by `baselines/fetch.sh`; see [baseline documentation](https://github.com/docxology/CRAM/blob/78eed9162b757af910a4312c63fe02a1ec02ac45/baselines/README.md) for each repository and commit.

::: {#refs}
:::
