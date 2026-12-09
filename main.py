"""Fast exact shortest-path solver for batches of grid mazes.

Reads a batch of mazes and writes one line per maze: the minimum number of
4-directional steps from 'S' to 'E', or -1 if 'E' cannot be reached.

Input: line 1 is integer T (1..64). Each maze begins with 'R C', followed
by R lines of C characters ('.' open, '#' wall, 'S' start, 'E' exit).

Modes (in priority order):
  python3 main.py <input-file> <output-file>   read/write those files
  python3 main.py                               read the single file in
                                                /input, write /output/<id>.out
  (no /input file)                              read stdin, write stdout

Python 3.13, standard library only.
"""

import os
import sys
from collections import deque


def shortest(rows, n_rows, n_cols):
    """Minimum steps from 'S' to 'E' in one maze, or -1."""
    width = n_cols + 2
    wall = b"#" * width
    grid = bytearray(wall)
    start = -1
    goal = -1
    for r in range(n_rows):
        row = rows[r]
        grid += b"#" + row + b"#"
        k = row.find(b"S")
        if k >= 0:
            start = (r + 1) * width + k + 1
        k = row.find(b"E")
        if k >= 0:
            goal = (r + 1) * width + k + 1
    grid += wall
    if start < 0 or goal < 0:
        return -1
    dist = [-1] * (width * (n_rows + 2))
    dist[start] = 0
    queue = deque((start,))
    pop = queue.popleft
    push = queue.append
    while queue:
        u = pop()
        du = dist[u] + 1
        for v in (u - 1, u + 1, u - width, u + width):
            if grid[v] == 35:  # '#'
                continue
            if dist[v] >= 0:
                continue
            if v == goal:
                return du
            dist[v] = du
            push(v)
    return -1


def solve(data):
    """Solve a whole batch; data is the raw input bytes. Returns text."""
    toks = data.split()
    if not toks:
        return ""
    n = int(toks[0])
    i = 1
    out = []
    for _ in range(n):
        rows_n = int(toks[i])
        cols_n = int(toks[i + 1])
        i += 2
        out.append(str(shortest(toks[i:i + rows_n], rows_n, cols_n)))
        i += rows_n
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) == 3:
        with open(argv[1], "rb") as fh:
            data = fh.read()
        result = solve(data)
        with open(argv[2], "wb") as fh:
            fh.write(result.encode())
        return
    in_dir = "/input"
    out_dir = "/output"
    if len(argv) == 1 and os.path.isdir(in_dir):
        names = [nm for nm in os.listdir(in_dir)
                 if nm.endswith(".in") and
                 os.path.isfile(os.path.join(in_dir, nm))]
        if len(names) == 1:
            stem = names[0][:-3]
            with open(os.path.join(in_dir, names[0]), "rb") as fh:
                data = fh.read()
            result = solve(data)
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
                fh.write(result.encode())
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main(sys.argv)
