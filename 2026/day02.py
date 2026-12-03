"""
Day 02

https://adventofcode.com/2026/day/2
"""

from typing import List, Tuple, Dict, Set, Optional
from pathlib import Path

from numpy import unique


INPUT_FILE = Path(__file__).resolve().parent / "./inputs/day02.example"


def read_input(file_path: Path = INPUT_FILE) -> List[str]:
    return Path(file_path).read_text().strip().split("\n")[0]


def star1(inp):
    order = ['r', 'o', 'y', 'g', 'b', 'v']
    i = 0
    l = 0
    last = 0
    for c in inp:
        n = order.index(c)
        if n > last:
            dist = n-last
        else:
            dist = len(order)-last+n
        l = l + dist
        last = n

    return l


def star2(inp):
    order = ['r', 'o', 'y', 'g', 'b', 'v']
    l = 0
    for i,c in enumerate(order):
        x = inp.count(c)
        # We always start with r, since that will always be 6 away.
        # Then we can assume that we will always have a selection that is 5 away
        # and the rest of the same will be 6 away, for all letters.
        # if a letter is 0 we will remove 1 from the count, that will fix the 
        # fact the next letter should be 4 not five. (or 3 for double misses).
        if i == 0:
            l = 6*x
        else:
            # TODO: This fails in some scenarios where we have missing letters
            l = l + 5 + 6*(x-1)

            
    return l


def main():
    inp = read_input()
    ans1 = star1(inp)
    ans2 = star2(inp)
    print("Star 1:", ans1)
    print("Star 2:", ans2)


if __name__ == "__main__":
    main()
