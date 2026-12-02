# Code map: paper concept to file and line

Companion documentation for the docxology fork. Line numbers are for this fork's commit; recheck with `grep -n` after edits. Paths are from the repository root.

## Energy

| Concept | Where |
| --- | --- |
| Sudoku-Extreme general pairwise energy, equation and parameter count | `experiments/sudoku.py:16-22` (docstring); `board_energy` at `experiments/sudoku.py:115`; `full_S` at `experiments/sudoku.py:94`; `pair_index` at `experiments/sudoku.py:89` |
| Same-digit pair energy (one scalar per pair; the form of the hand-set Sudoku energy) | `cram/cram_sudoku.py:1-12`, `pair_energy` at `cram/cram_sudoku.py:268` |
| Maze-Unique energy, 18 parameters | `cram/cram_maze.py:6` (equation), `CRAMMazeFreeEnergy` at `cram/cram_maze.py:117`, offsets at `cram/cram_maze.py:111` [@cram-model-index] |
| Separable maze energy variant | `CRAMMazeEnergy` at `cram/cram_maze.py:50`; `MazeEnergy` at `cram/maze_unique.py:111` |
| N-Queens: free table per cell pair | `cram/cram_nqueens.py:1-7`, `board_energy` at `cram/cram_nqueens.py:54` |
| N-Queens: table shared by pairs with the same offset (Table 3 rows) | `OffsetTask` at `experiments/nqueens_offset.py:152`, `pair_tables` at `experiments/nqueens_offset.py:117` |
| Graph coloring energy | `energy_t` at `cram/cram_graph_coloring.py:95`, `pair_tensor` at `cram/cram_graph_coloring.py:81` |
| Maze-Hard answer energy with gated links | `H3Energy` at `cram/maze_h3.py:52` (`support`) |

## Learned pairwise weights and the fit

| Concept | Where |
| --- | --- |
| Pseudolikelihood loss, Sudoku | `pl_loss` at `experiments/sudoku.py:107`; the same-digit form at `cram/cram_sudoku.py:105` |
| Fit loop (SGD with momentum, cosine rate, proximal L1) | `train` at `experiments/sudoku.py:121`; `prox_l1` at `cram/cram_sudoku.py:113` |
| Digit relabeling augmentation | `experiments/sudoku.py:29` (docstring), `augment_digit` at `cram/cram_sudoku.py:68` |
| Inference-ready model: the temperature unit and the stopping threshold are computed from the fit | `prepare` at `experiments/sudoku.py:265`, `ready` at `experiments/sudoku.py:255` |
| Maze-Unique loss and fit | `pl_loss` at `cram/maze_unique.py:182`; `train` at `experiments/maze_unique.py:104` |
| N-Queens fit | `fit` at `cram/cram_nqueens.py:67`; offset-shared fit at `experiments/nqueens_offset.py:205` |
| Graph-coloring fit | `fit` at `cram/cram_graph_coloring.py:122`; `pl_loss` at `cram/cram_graph_coloring.py:103` |

## Descent, search and stopping

| Concept | Where |
| --- | --- |
| Protocol: chains, restarts, checks, stops, results | `Search` at `cram/cram_sudoku_search.py:155` |
| Learned Sudoku search (focused Gibbs on the general energy) | `GeneralSearch` at `cram/cram_sudoku_general.py:151`, kernel `_moves_general` at `cram/cram_sudoku_general.py:47` |
| Hand-set Sudoku search (sparse neighbor lists) | `SparseSearch` at `cram/cram_sudoku_sparse.py:128` |
| Search driver and stopping thresholds | `search` at `experiments/sudoku.py:286`; stop options documented at `experiments/sudoku.py:37-44` |
| Maze-Unique search (Gibbs, and a damped descent) | `gibbs` at `cram/maze_unique.py:246`; `descend` at `cram/maze_unique.py:198`; `gibbs_from` at `cram/cram_maze.py:166` |
| N-Queens search | `solve` at `cram/cram_nqueens.py:139` |
| Graph-coloring search and the term test | `solve` at `cram/cram_graph_coloring.py:261`; `term_thresholds` at `cram/cram_graph_coloring.py:174`; `accepts_terms` at `cram/cram_graph_coloring.py:194` |

## Maze-Hard hidden layer

| Concept | Where |
| --- | --- |
| Screened graph-Laplacian latent energy | `cram/cram_maze_hard_simple.py:6` (equation), `SimpleLatentEnergy` at `cram/cram_maze_hard_simple.py:55`, `GatedLatentEnergy` at `cram/cram_maze_hard_simple.py:259` |
| Adjoint gradient at the fixed point (no differentiation through the relaxation) | `HamuxSimple` at `cram/cram_maze_hard_simple.py:183`, `HamuxGated` at `cram/cram_maze_hard_simple.py:387` |
| The paper's Maze-Hard model | `GraphLatentEnergyMU` at `cram/cram_maze_hard_graph.py:159` |
| Fused GPU kernels for the relaxation and the adjoint | `settle` at `cram/latent_settle_triton.py:97`, `adjoint_mu_grad` at `cram/latent_settle_triton.py:199` |
| Training and scoring | `fit_recipe` at `experiments/maze_hard_latent.py:171`, `score` at `experiments/maze_hard_latent.py:477`; recipe `experiments/recipes/maze-hard-latent.json` |
| Tie-cell diagnostic | `tie_cells` at `cram/maze_h3p.py:17` |

## Training methods

| Concept | Where |
| --- | --- |
| Twelve training methods on the Sudoku and Maze-Unique energies | `loss_fn` at `experiments/training_methods.py:349`, `train` at `experiments/training_methods.py:557` |
| 20-seed curves | `experiments/training_curves.py` |
| Job scripts | `slurm/training_methods/` |

## Operation counts

| Concept | Where |
| --- | --- |
| Counting convention (arithmetic counted; comparisons recorded, not counted; indexing free) | `baselines/flops/fullcount.py:1-30`, `FullCounter` at `baselines/flops/fullcount.py:173` |
| CRAM kernels transcribed for counting | `baselines/flops/cram_kernels.py` |
| Per-puzzle counts from saved records | `cram/opcount.py:1-12` |
| Fit-time clock | `FitClock` at `baselines/clock.py:46` |

## Data

| Concept | Where |
| --- | --- |
| Download and split scripts | [`sudoku`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/scripts/prepare_data.py#L81), [`maze_unique`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/scripts/prepare_data.py#L127), [`maze_hard`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/scripts/prepare_data.py#L134), [`multi_solution`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/scripts/prepare_data.py#L147) |
| Sudoku loader | `load_puzzles` at `cram/cram_sudoku_search.py:130` |
| Maze-Unique loader and development split | `load` at `cram/maze_unique.py:87`, `dev_split` at `cram/maze_unique.py:80` |
| Maze-Hard loader | `load` at `cram/maze_learned.py:36` |
| N-Queens and graph-coloring data | `cram/nqueens_data.py:29`, `cram/graph_coloring_data.py:54` |

## Trained models and evaluation

| Concept | Where |
| --- | --- |
| Load weights | `load` at `checkpoints/load.py:36`, `check` at `checkpoints/load.py:45` |
| Rebuild and score each model | [`sudoku`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/checkpoints/evaluate.py#L54), [`maze`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/checkpoints/evaluate.py#L89), [`nqueens`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/checkpoints/evaluate.py#L102), [`graph_coloring`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/checkpoints/evaluate.py#L115), [`maze_hard`](https://github.com/Prefrontal-AI/CRAM/blob/62bbe830c7d6f87f2ba18f30a28039258b986454/checkpoints/evaluate.py#L130) |
| Manifest of hashes and recorded scores | `checkpoints/manifest.json`, written by `scripts/collect_checkpoints.py:92` |
| Table rows | `write_row` at `cram/table.py:33` |
