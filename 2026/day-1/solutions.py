from collections import Counter
from utils import ints, lines, run_day

def part1(data: str):
    nums = ints(data)
    counts = Counter(nums)
    top3 = counts.most_common(3)
    ans = 1
    for item_id, _ in top3:
        ans *= item_id
    return ans
    
def part2(data: str):
    counts = Counter(ints(data))
    least3 = counts.most_common()[-3:]
    ans = 1
    for item_id, _ in least3:
        ans *= item_id
    return ans
    


if __name__ == "__main__":
    run_day(__file__, part1, part2)
