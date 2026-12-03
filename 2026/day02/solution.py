import sys
from pathlib import Path
import heapq
from collections import defaultdict, Counter

def parse(text):
    return text.strip().splitlines()


def part1(data):
    pos = {c: i for i, c in enumerate("roygbv")}
    distance, cur = 0, 0
    for c in data[0].strip():
        nxt = pos[c]
        distance += (nxt - cur - 1) % 6 + 1
        cur = nxt
    return distance


def part2(data):
    s = data[0].strip()
    for back, c in zip((5, 4, 3, 2, 1), "oygbv"):
        if c in s:
            return 6 * len(s) - back
    return 6 * len(s)      # only reds

if __name__ == "__main__":
    # Usage: python solution.py [input file]  (defaults to input.txt next to this script)
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((Path(__file__).parent / name).read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
