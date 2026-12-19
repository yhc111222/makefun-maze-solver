#!/usr/bin/env python3
"""Fastest maze shortest-path solver for make.fun.

Reads the single file in MAKEFUN_INPUT_DIR (fallback /input), which holds
several grid mazes separated by empty lines. Writes one answer per maze to
the matching .out file in MAKEFUN_OUTPUT_DIR (fallback /output):
the shortest path length from S to E, or -1 when unreachable.
"""
import os


def solve_maze(lines):
    rows = len(lines)
    cols = max(len(ln) for ln in lines)
    grid = bytearray(rows * cols)
    start = end = -1
    for r, ln in enumerate(lines):
        base = r * cols
        for c, ch in enumerate(ln):
            if ch == 35:
                grid[base + c] = 1
            elif ch == 83:
                start = base + c
            elif ch == 69:
                end = base + c
    if start < 0 or end < 0:
        return -1
    visited = bytearray(rows * cols)
    visited[start] = 1
    queue = [start]
    head = 0
    dist = 0
    last_row_start = (rows - 1) * cols
    while head < len(queue):
        dist += 1
        level_end = len(queue)
        while head < level_end:
            cur = queue[head]
            head += 1
            col = cur % cols
            if col > 0:
                nb = cur - 1
                if not visited[nb] and not grid[nb]:
                    if nb == end:
                        return dist
                    visited[nb] = 1
                    queue.append(nb)
            if col < cols - 1:
                nb = cur + 1
                if not visited[nb] and not grid[nb]:
                    if nb == end:
                        return dist
                    visited[nb] = 1
                    queue.append(nb)
            if cur >= cols:
                nb = cur - cols
                if not visited[nb] and not grid[nb]:
                    if nb == end:
                        return dist
                    visited[nb] = 1
                    queue.append(nb)
            if cur < last_row_start:
                nb = cur + cols
                if not visited[nb] and not grid[nb]:
                    if nb == end:
                        return dist
                    visited[nb] = 1
                    queue.append(nb)
    return -1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    answers = []
    maze = []
    for line in data.split(b'\n'):
        line = line.rstrip(b'\r')
        if line.strip():
            maze.append(line)
        elif maze:
            answers.append(str(solve_maze(maze)))
            maze = []
    if maze:
        answers.append(str(solve_maze(maze)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name.rsplit('.', 1)[0] + '.out'
    with open(os.path.join(out_dir, out_name), 'w') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
