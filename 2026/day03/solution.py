import sys
from pathlib import Path
import heapq
from collections import defaultdict, Counter

def parse(text):
    return text.strip().splitlines()


def part1(data):
    squares = 0
    ROWS, COLS = len(data), len(data[0])
    for r, row in enumerate(data):  
        for c, chr in enumerate(row):
            if chr != "#":
                continue
            for k in range(1, min(ROWS - r, COLS - c)):
                if (data[r][c+k] == "#" and 
                    data[r+k][c] == "#" and 
                    data[r+k][c+k] == "#"):
                    squares += 1
    return squares

def part2(data): # (r, c+t)   (r+t, c+s)   (r+s, c+s-t)   (r+s-t, c)
    ROWS, COLS = len(data), len(data[0])
    tree = lambda r, c: data[r][c] == "#"
    squares = 0
    for r in range(ROWS):
        for c in range(COLS):
            for s in range(1, min(ROWS - r, COLS - c)):
                for t in range(s):
                    if (tree(r, c + t) and tree(r + t, c + s) and
                            tree(r + s, c + s - t) and tree(r + s - t, c)):
                        squares += 1
    return squares

if __name__ == "__main__":
    # Usage: python solution.py [input file]  (defaults to input.txt next to this script)
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((Path(__file__).parent / name).read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
