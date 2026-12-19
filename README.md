# Fastest Python Maze Shortest-Path Solver

Reads one grid maze from stdin (`#` wall, `.` open, `S` start, `E` end,
optional `rows cols` header line) and prints the length of the shortest
path from `S` to `E`, or `-1` when no path exists.

Implementation: level-by-level BFS over a flat bytearray grid with integer
cell indices and a list-as-queue, minimizing per-cell overhead in pure Python.

Run: `python3 solution.py < maze.txt`
