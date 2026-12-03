from collections import Counter
from utils import run_day


def part1(data: str):
    program = data.strip()
    colors = "roygbv"
    pos = 0
    total = 0
    for ch in program:
        target = colors.index(ch)
        step = (target - pos) % 6 or 6
        total += step
        pos = target
    return total


def part2(data: str):
    program = data.strip()
    colors = "roygbv"
    counts = Counter(program)
    pos = 0
    total = 0
    for _ in range(len(program)):
        for step in (6, 5, 4, 3, 2, 1):
            target = (pos + step) % 6
            ch = colors[target]
            if counts[ch] > 0:
                counts[ch] -= 1
                total += step
                pos = target
                break
    return total


if __name__ == "__main__":
    run_day(__file__, part1, part2)
