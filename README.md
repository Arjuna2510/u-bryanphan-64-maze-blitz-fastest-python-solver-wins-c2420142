# u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142


[![make.fun ·
u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Arjuna2510/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Arjuna2510/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)


A fast exact shortest-path solver for batches of grid mazes in Python 3.13, standard library only. It reads the batch from `/input/<id>.in` and writes one minimum step count per maze to `/output/<id>.out`.


## Run it

```sh
python3 main.py <input-file> <output-file>
```

## Method

Bidirectional breadth-first search with the grid padded by a border of walls (so neighbour checks need no bounds tests) and 'S'/'E' located with one C-speed scan each. Both searches expand one full level at a time, always the side with the smaller frontier, with the four neighbours unrolled inline; a level's best meeting candidate is returned only after the whole level is done, so the meeting distance stays exact.

Verified exact against a plain BFS reference on thousands of random mazes (open, walled, corridor, unreachable) and against the kit's public examples. Local timings (this VM, Python 3.12, end-to-end incl. interpreter startup): p1-practice 48 ms, ex1-brief 29 ms, ex2-edges 28 ms; the near-cap 17x120x120 open case solves in ~92 ms.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yhcjvpjj&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
