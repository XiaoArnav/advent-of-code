from pathlib import Path
import re
import sys
import time

def read_input(target: str | Path, filename: str = "puzzle.txt") -> str:
    p = Path(target)
    path = p.with_name(filename) if p.suffix == ".py" else p / filename
    return path.read_text(encoding="utf-8").rstrip("\r\n")

def lines(data: str) -> list[str]:
    return data.splitlines()

def ints(text:str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", text)]

def run_day(day_file: str | Path, part1, part2, example: bool = False) -> None:
    use_example = example or "--example" in sys.argv
    data = read_input(day_file, "example.txt" if use_example else "puzzle.txt")
    for name, fn in (("Part1", part1), ("Part2", part2)):
        t0 = time.perf_counter()
        ans = fn(data)
        print(f"{name}: {ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
