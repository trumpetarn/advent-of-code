"""
$title_comment
"""

from typing import List, Tuple, Dict, Set, Optional
from pathlib import Path


INPUT_FILE = Path(__file__).resolve().parent / "$input_file"


def read_input(file_path: Path = INPUT_FILE) -> List[str]:
    return Path(file_path).read_text().strip().split("\n")


def star1(inp):
    return 0


def star2(inp):
    return 0


def main():
    inp = read_input()
    ans1 = star1(inp)
    ans2 = star2(inp)
    print("Star 1:", ans1)
    print("Star 2:", ans2)


if __name__ == "__main__":
    main()
