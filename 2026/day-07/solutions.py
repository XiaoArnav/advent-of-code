from collections import defaultdict, deque
from fractions import Fraction
from utils import ints, lines, run_day

def solve_for(data: str, target: str) -> str:
    eqs = []
    adj = defaultdict(set)
    for row in lines(data):
        lhs, rhs = row.split(" is ")
        if rhs.startswith("at "):
            x, y = ints(rhs)
            eqs.append(({lhs: Fraction(1)}, Fraction(x), Fraction(y)))
        elif rhs.startswith("between "):
            a, b = rhs[8:].split(" and ")
            eqs.append(({lhs: Fraction(2), a: Fraction(-1), b: Fraction(-1)}, Fraction(0), Fraction(0)))
            for u in (a, b):
                adj[lhs].add(u)
                adj[u].add(lhs)
        else:
            dx, dy = ints(rhs)
            src = rhs.split(" from ")[1]
            eqs.append(({lhs: Fraction(1), src: Fraction(-1)}, Fraction(dx), Fraction(dy)))
            adj[lhs].add(src)
            adj[src].add(lhs)

    comp = {target}
    q = deque([target])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in comp:
                comp.add(v)
                q.append(v)

    names = sorted(comp)
    idx = {v: i for i, v in enumerate(names)}
    n = len(names)
    m = []
    for coeffs, rx, ry in eqs:
        if any(v in comp for v in coeffs):
            row = [Fraction(0)] * (n + 2)
            for v, c in coeffs.items():
                row[idx[v]] += c
            row[n], row[n + 1] = rx, ry
            m.append(row)

    r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = 1 / m[r][c]
        m[r] = [v * inv for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [m[i][j] - f * m[r][j] for j in range(n + 2)]
        r += 1

    ti = idx[target]
    for row in m:
        if row[ti] == 1 and all(row[j] == 0 for j in range(n) if j != ti):
            return f"{int(row[n])},{int(row[n + 1])}"
    return "not found"

def part1(data: str):
    return solve_for(data, "SHOVEL")

def part2(data: str):
    return solve_for(data, "X")

if __name__ == "__main__":
    run_day(__file__, part1, part2)
