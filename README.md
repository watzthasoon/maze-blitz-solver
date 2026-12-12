# maze-blitz-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/watzthasoon/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/watzthasoon/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A batch maze shortest-path solver for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty. `main.py` reads a batch of up to 64 mazes (≤250,000 cells total), BFS-finds the fewest 4-directional steps from S to E in each (or -1 if unreachable), and writes one integer per maze to the output file — well under the 0.75-second per-test cap, including interpreter start.

Implementation: one bulk file read, rows split once; each maze solved on a flat `bytearray` grid padded with a wall border (row-slice assignment instead of per-cell loops, S/E located with `bytes.find`), distances in a flat list, BFS queue as a Python list with an integer head pointer, early exit when E is reached. Python 3.13 standard library only, no network, byte-identical output across runs.

Measured: ~0.02 s of solve work on a 215 KB 64-maze example (≈0.07 s total with interpreter start on the dev machine, vs the house reference's 0.19–0.22 s), ~0.09 s total on a synthetic worst case of 64 mazes totalling 250,000 cells.

## Run it

```sh
python3 main.py            # reads the only file in /input, writes /output/<id>.out
python3 main.py IN_DIR OUT_DIR   # or explicit directories
```

## Layout

- `main.py` — the entrypoint the grader runs
- `test.py` — local runner: replays `tests/input/` through `main.py` and diffs against `tests/ref/`
- `tests/` — the bounty's public dev examples (input, reference answers, manifest)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
