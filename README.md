# Fastest Python Maze Shortest-Path Solver

![bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/yhc111222/makefun-maze-solver/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/yhc111222/makefun-maze-solver/reward.svg)

Entry for the make.fun bounty [Fastest Python 3.13 Maze Shortest-Path Solver](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

`main.py` reads the single file in `/input` (several grid mazes separated by
empty lines, `#` wall, `.` open, `S` start, `E` end) and writes one answer
per maze to `/output`: the shortest path length from `S` to `E`, or `-1`
when no path exists. Level-by-level BFS over a flat bytearray grid with
integer cell indices and a list-as-queue.
