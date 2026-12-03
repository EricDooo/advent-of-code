import sys
from pathlib import Path
import heapq
from collections import defaultdict

def parse(text):
    return text.strip().splitlines()


def part1(data):
    id_count = defaultdict(int)
    for id in data:
        id_count[int(id)] += 1

    heap = []
    for key, value in id_count.items():
        heapq.heappush(heap, (value, key))
        if len(heap) > 3:
            heapq.heappop(heap)

    product = 1
    for _, id in heap:
        product *= id
    return product


def part2(data):
    id_count = defaultdict(int)
    for id in data:
        id_count[int(id)] += 1

    heap = []
    for key, value in id_count.items():
        heapq.heappush(heap, (-value, key))
        if len(heap) > 3:
            heapq.heappop(heap)

    product = 1
    for _, id in heap:
        product *= id
    return product
    pass


if __name__ == "__main__":
    # Usage: python solution.py [input file]  (defaults to input.txt next to this script)
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((Path(__file__).parent / name).read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
