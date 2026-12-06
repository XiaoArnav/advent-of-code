from collections import defaultdict, deque
import math
from utils import lines, run_day


def build_adj(data: str):
    adj = defaultdict(set)
    for row in lines(data):
        left, right = row.split("-")
        u = int(left)
        for v in map(int, right.split(",")):
            adj[u].add(v)
            adj[v].add(u)
    return adj


def part1(data: str):
    adj = build_adj(data)
    border = [u for u, nbrs in adj.items() if len(nbrs) < 4]
    seen = set(border)
    q = deque(border)
    last = border[0]
    while q:
        last = q.popleft()
        for nxt in adj[last]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return last


def orient_all(r: int, c: int):
    return [
        (r, c),
        (r, -c),
        (-r, c),
        (-r, -c),
        (c, r),
        (c, -r),
        (-c, r),
        (-c, -r),
    ]


def part2(data: str):
    adj = build_adj(data)
    n = math.isqrt(len(adj))
    c0 = next(u for u, nbrs in adj.items() if len(nbrs) == 2)
    row0 = [c0, next(iter(adj[c0]))]
    placed = set(row0)
    while len(row0) < n:
        nxt = next(v for v in adj[row0[-1]] if v not in placed and len(adj[v]) < 4)
        row0.append(nxt)
        placed.add(nxt)
    grid = [row0]
    for r in range(1, n):
        first = next(v for v in adj[grid[r - 1][0]] if v not in placed)
        row = [first]
        placed.add(first)
        for c in range(1, n):
            nxt = next(
                v for v in (adj[grid[r - 1][c]] & adj[row[-1]]) if v not in placed
            )
            row.append(nxt)
            placed.add(nxt)
        grid.append(row)
    pos = {val: (r, c) for r, row in enumerate(grid) for c, val in enumerate(row)}
    if len(adj) < 20:
        anchors, target = {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7
    else:
        anchors, target = {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026
    for k in range(8):
        o1, o2, o3 = (
            orient_all(*pos[1])[k],
            orient_all(*pos[2])[k],
            orient_all(*pos[3])[k],
        )
        dx, dy = anchors[1][0] - o1[0], anchors[1][1] - o1[1]
        if (o2[0] + dx, o2[1] + dy) == anchors[2] and (
            o3[0] + dx,
            o3[1] + dy,
        ) == anchors[3]:
            ot = orient_all(*pos[target])[k]
            return f"{ot[0] + dx},{ot[1] + dy}"


if __name__ == "__main__":
    run_day(__file__, part1, part2)
