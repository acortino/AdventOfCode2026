from pathlib import Path
from time import perf_counter
from typing import Iterable

INPUT_DIR = Path(__file__).resolve().parent / "input"


def day_three(tree_map: Iterable[str]) -> int:
    square_count: int = 0

    tree_grid: list[str] = [line.rstrip("\r\n") for line in tree_map]

    for y, line in enumerate(tree_grid):
        max_distance = len(tree_grid) - y - 1
        for x, cell in enumerate(line):
            if cell == "#":
                # We don't need to loop the whole forest, if 2 lines left, we cannot have square of 6x6
                for next_x in range(x + 1, min(len(line) - 1, x + max_distance) + 1):
                    if line[next_x] == "#":
                        distance = next_x - x
                        bottom_y = y + distance
                        bottom_line = tree_grid[bottom_y]

                        if bottom_line[x] == "#" and bottom_line[next_x] == "#":
                            square_count += 1

    return square_count


def day_three_optimized(tree_map: Iterable[str]) -> int:
    square_count: int = 0

    # Only save tree coordinates because we don't need empty space, it improves loop
    tree_positions: list[set[int]] = [
        {x for x, cell in enumerate(line) if cell == "#"} for line in tree_map
    ]

    for y, line in enumerate(tree_positions):
        ordered_trees: list[int] = sorted(line)
        max_distance: int = len(tree_positions) - y - 1
        for pos, x in enumerate(ordered_trees):
            for next_pos in range(pos + 1, len(ordered_trees)):
                next_x: int = ordered_trees[next_pos]
                distance: int = next_x - x

                if distance > max_distance:
                    break

                bottom_line: set[int] = tree_positions[y + distance]

                if x in bottom_line and next_x in bottom_line:
                    square_count += 1

    return square_count


if __name__ == "__main__":
    tree_map: list[str] = (INPUT_DIR / "day03.txt").read_text().splitlines()

    start: float = perf_counter()
    result: int = day_three(tree_map)
    original_time: float = perf_counter() - start

    start = perf_counter()
    result_optimized = day_three_optimized(tree_map)
    optimized_time = perf_counter() - start

    assert result == result_optimized

    print(f"Result:    {result}")
    print(f"Original:  {original_time:.6f}s")
    print(f"Optimized: {optimized_time:.6f}s")
    print(f"Speedup:   {original_time / optimized_time:.2f}x")
