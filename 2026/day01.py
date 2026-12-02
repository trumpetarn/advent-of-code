"""
Day 01

https://adventofcode.com/2026/day/1
"""

import math
from typing import List, Tuple, Dict, Set, Optional
from pathlib import Path

from numpy import sort, unique


def read_input(file_path: str = "./inputs/day01.in") -> List[str]:
    f = Path(file_path).read_text().strip().split("\n")
    return f


def star1(input):
    s = set(input)
    res = []
    for i in range(3):
        mc = max(set(s), key=input.count)
        res.append(int(mc))
        s.remove(mc)
    return math.prod(res)


def star2(input):
    s = set(input)
    res = []
    for i in range(3):
        mc = min(set(s), key=input.count)
        res.append(int(mc))
        s.remove(mc)
    return math.prod(res)


def main():
    input = read_input()
    ans1 = star1(input)
    ans2 = star2(input)
    print("Star 1:", ans1)
    print("Star 2:", ans2)


if __name__ == "__main__":
    main()
