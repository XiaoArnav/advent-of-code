from utils import lines, run_day


def min_k(s: str) -> int:
    for k in range(1, len(s) + 1):
        if all(len({ch for ch in s[r::k] if ch != "?"}) <= 1 for r in range(k)):
            return k
    return len(s)


def part1(data: str):
    return sum(min_k(row) for row in lines(data))


def part2(data: str):
    return min_k("".join(lines(data)))


if __name__ == "__main__":
    run_day(__file__, part1, part2)
