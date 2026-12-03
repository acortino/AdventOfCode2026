from pathlib import Path
from heapq import nlargest

import math

INPUT_DIR = Path(__file__).resolve().parent / "input"

def day_one():
    appearances = {}
    with open(INPUT_DIR / 'day_one.txt', 'r') as day_one_list:
        for line in day_one_list:
            if value := line.strip():
                key = int(value)
                appearances[key] = appearances.get(key, 0) + 1

        top_keys = nlargest(3, appearances, key=appearances.get)
        return math.prod(top_keys)

if __name__ == '__main__':
    print(day_one())
