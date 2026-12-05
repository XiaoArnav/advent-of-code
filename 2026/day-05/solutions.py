from utils import run_day


def press(val: int, op: str) -> int:
    if op == "oct":
        return int(oct(val)[2:])
    if op == "bksp":
        return val // 10
    if op.startswith("*"):
        return val * int(op[1:])
    if op.startswith("/"):
        return val // int(op[1:])
    if "->" in op:
        a, b = op.split("->")
        return int(str(val).replace(a, b))
    return int(f"{val}{op}")


def part1(data: str):
    buttons = [tok[1:-1] for tok in data.split()]
    seen = {0}
    frontier = {0}
    for _ in range(3):
        frontier = {press(v, b) for v in frontier for b in buttons} - seen
        seen |= frontier
    return sum(seen)


def part2(data: str):
    buttons = [tok[1:-1] for tok in data.split()]
    seen = {0}
    frontier = {0}
    while frontier:
        nxt = set()
        for v in frontier:
            for b in buttons:
                res = press(v, b)
                if res <= 9999 and res not in seen:
                    nxt.add(res)
        seen |= nxt
        frontier = nxt
    return sum(seen)


if __name__ == "__main__":
    run_day(__file__, part1, part2)
