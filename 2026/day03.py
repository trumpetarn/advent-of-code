"""
Day 03

https://adventofcode.com/2026/day/3
"""

from typing import List, Tuple, Dict, Set, Optional
from pathlib import Path


INPUT_FILE = Path(__file__).resolve().parent / "./inputs/day03.in"


def read_input(file_path: Path = INPUT_FILE) -> List[str]:
    return Path(file_path).read_text().strip().split("\n")


def star1(inp):
    trees = set()
    pot_square = set()
    for i,row in enumerate(inp):
        for j,c in enumerate(list(row)):
            if c == '#':
                if (j,i) in trees:
                    pot_square.add((i,j))
                trees.add((i,j))

    x =  min(len(inp[0]), len(inp))
    res = 0
    res2 = 0
    for coord in trees:
        for j in range(1,x-max(coord)):
            if ((coord[0], coord[1]+j) in trees and 
            (coord[0]+j, coord[1]) in trees and 
            (coord[0]+j, coord[1]+j) in trees):
                res = res + 1
            
                        
    for coord in pot_square:
        c1 = coord
        c2 = (coord[1], coord[0])
        dist = abs(c1[0]-c2[0])+abs(c1[1]-c2[1])
        c3 = (c1[0], c1[1])
        c4 = (c3[1], c3[0])
        if c2 in trees and c3 in trees and c4 in trees:
            res2 = res2+1
             
    return res, res2


def main():
    inp = read_input()
    ans1, ans2 = star1(inp)
    print("Star 1:", ans1)
    print("Star 2:", ans2)


if __name__ == "__main__":
    main()
