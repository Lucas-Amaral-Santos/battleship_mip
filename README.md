# Solving the Battleship Puzzle with Integer Programming

Python implementation of the two integer programming formulations from
**Meuffels, W. J. M. & den Hertog, D. (2010). *Solving the Battleship puzzle as an integer programming problem*.
INFORMS Transactions on Education, 10(3), 156–162.**

Developed for the Integer Linear Programming course of the Computer Science PhD program at UFF.

## The puzzle

A grid hides a fleet of ships. Each row and column shows how many ship cells it contains, and a few cells are
revealed as clues (water, a ship end, a middle segment or a one-cell submarine). The goal is to place the whole
fleet so that every row/column count and every clue is satisfied, with no two ships touching.

## Models

| Model | File | Idea |
| --- | --- | --- |
| **Cell-based** | `battleship_cellbased.py` | A binary variable for each cell and each segment type (water, left/right/top/bottom end, middle, submarine); constraints link neighbouring cells into valid ships |
| **Ship-based** | `battleship_shipbased.py` | A binary variable for each possible placement of each ship (position + orientation); constraints cover clues, counts and no-touching |

Both models are written with [Python-MIP](https://www.python-mip.com/) and solved with **Gurobi** and **CBC**.

## Results

Two instances from the paper (`inst1.py`: 15 × 10 grid; `inst2.py`: 30 × 20 grid). Wall-clock solve times:

| Instance | Model | CBC | Gurobi |
| --- | --- | --- | --- |
| 1 | Cell-based | 0.61 s | 0.03 s |
| 1 | Ship-based | 0.08 s | 0.02 s |
| 2 | Cell-based | 7,410 s | infeasible reported |
| 2 | Ship-based | 78 s | 15.9 s |

The ship-based formulation is much faster on the harder instance.
Full solver logs are in `results/`.

## Files

| File | What it does |
| --- | --- |
| `battleship_cellbased.py`, `battleship_shipbased.py` | The two formulations |
| `inst1.py`, `inst2.py` | Puzzle instances (grid size, row/column counts, clues) |
| `knapsack.py`, `tsp.py` | Python-MIP warm-up examples from its documentation |
| `results/` | Solver logs for each model, instance and solver |
| `Solving the Battleship puzzle as an integer programming problem.pdf` | The reference paper |

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python battleship_shipbased.py
```

The models use Gurobi (`solver_name='GRB'`), which needs a license. Change it to `solver_name='CBC'` to use the free CBC solver.
To switch instances, change the `from inst2 import ...` line.

## Author

**Lucas Amaral** — Computer Science PhD student, Universidade Federal Fluminense (UFF)
[GitHub](https://github.com/Lucas-Amaral-Santos) · [LinkedIn](https://linkedin.com/in/lucas-amaral-076375164)
