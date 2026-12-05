from utils import lines, run_day


def part1(data: str):
    grid = lines(data)
    h, w = len(grid), len(grid[0])
    total = 0
    for r in range(h):
        for c in range(w):
            if grid[r][c] != "#":
                continue
            for s in range(1, min(h - r, w - c)):
                if (
                    grid[r][c + s] == "#"
                    and grid[r + s][c] == "#"
                    and grid[r + s][c + s] == "#"
                ):
                    total += 1
    return total


def part2(data: str):
    grid = lines(data)
    trees = {
        (r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"
    }
    total = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            dr, dc = r2 - r1, c2 - c1
            if dr >= 0 and dc > 0:
                if (r2 + dc, c2 - dr) in trees and (r1 + dc, c1 - dr) in trees:
                    total += 1
    return total


if __name__ == "__main__":
    run_day(__file__, part1, part2)
