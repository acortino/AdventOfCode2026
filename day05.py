from math import floor
from pathlib import Path
from time import perf_counter
from typing import Callable

INPUT_DIR = Path(__file__).resolve().parent / "input"


def compile_button(button: str) -> Callable[[int], int]:
    clean = button[1:-1]

    if clean.startswith("*"):
        factor = int(clean[1:])
        return lambda x: x * factor

    if clean.startswith("/"):
        divisor = int(clean[1:])
        return lambda x: x // divisor

    if clean == "oct":
        return lambda x: int(format(x, "o"))

    if clean == "bksp":
        return lambda x: x // 10

    if "->" in clean:
        source, target = clean.split("->")
        return lambda x: int(str(x).replace(source, target))

    digit = int(clean)
    return lambda x: x * 10 + digit


def generate_buttons_functions(buttons: list[str]) -> list[Callable[[int], int]]:
    return [compile_button(button) for button in buttons]


def explore_tree_dfs(
    operations: list[Callable[[int], int]],
    current_value: int,
    remaining_press: int,
    results: set[int],
) -> None:
    results.add(current_value)

    if remaining_press <= 0:
        return

    for operation in operations:
        next_value = operation(current_value)

        explore_tree_dfs(operations, next_value, remaining_press - 1, results)


def day_five_dfs(microwave_buttons: list[str], max_presses: int) -> int:
    results: set[int] = set()
    f_buttons = generate_buttons_functions(microwave_buttons)
    explore_tree_dfs(f_buttons, 0, max_presses, results)
    return sum(results)


def day_five_bfs(microwave_buttons: list[str], max_presses: int) -> int:
    results = {0}
    frontier = {0}

    f_buttons = generate_buttons_functions(microwave_buttons)

    for _ in range(max_presses):
        next_frontier = set()

        for value in frontier:
            for operation in f_buttons:
                next_value = operation(value)

                if next_value not in results:
                    results.add(next_value)
                    next_frontier.add(next_value)

        frontier = next_frontier

        if not frontier:
            break

    return sum(results)


if __name__ == "__main__":
    microwave_buttons: list[str] = (INPUT_DIR / "day05.txt").read_text().split()
    max_presses = 6

    # Multiplication
    operations = generate_buttons_functions(["[*2]", "[*9]"])
    assert operations[0](10) == 20
    assert operations[1](10) == 90

    # Division
    operations = generate_buttons_functions(["[/2]", "[/3]"])
    assert operations[0](10) == 5
    assert operations[1](10) == 3

    # Append
    operations = generate_buttons_functions(["[1]", "[9]"])
    assert operations[0](10) == 101
    assert operations[1](10) == 109

    # Replacement
    operations = generate_buttons_functions(["[1->9]", "[2->3]"])
    assert operations[0](12) == 92
    assert operations[1](12) == 13

    assert day_five_dfs(["[9]", "[*9]"], 3) == 3627
    assert day_five_dfs(["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"], 3) == 4268
    assert day_five_bfs(["[9]", "[*9]"], 3) == 3627
    assert day_five_bfs(["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"], 3) == 4268

    start: float = perf_counter()
    result: int = day_five_dfs(microwave_buttons, max_presses)
    dfs_time: float = perf_counter() - start

    start = perf_counter()
    result = day_five_bfs(microwave_buttons, max_presses)
    bfs_time: float = perf_counter() - start

    print(f"Result:    {result}")
    print(f"DFS:  {dfs_time:.6f}s")
    print(f"BFS: {bfs_time:.6f}s")
    print(f"Speedup:   {dfs_time / bfs_time:.2f}x")
