import sys
from pathlib import Path

TEMPLATE = '''from utils import ints, lines, run_day

def part1(data: str):
    pass

def part2(data: str):

    pass

if __name__ == "__main__":
    run_day(__file__, part1, part2)
'''

d = Path("2026") / f"day-{int(sys.argv[1]):02d}"
d.mkdir(parents=True, exist_ok=True)
for name, text in [("solutions.py", TEMPLATE), ("example.txt", ""), ("puzzle.txt", "")]:
    (d / name).touch() if not text else (d / name).exists() or (d / name).write_text(text)
print(f"Ready: {d}")
