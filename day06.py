from collections import defaultdict, deque
from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "input"


def find_corners(graph: dict[str, set[str]]) -> list[str]:
    return [corner for corner in graph if len(graph[corner]) == 2]


def parse_graph(lines: list[str]) -> defaultdict:
    graph = defaultdict(set)

    for line in lines:
        light, neighbors = line.split("-")

        for neighbor in neighbors.split(","):
            graph[light].add(neighbor)
            graph[neighbor].add(light)

    return graph


def day_six(light_manual: list[str]) -> str:
    graph: dict[str, set[str]] = parse_graph(light_manual)
    corners: list[str] = find_corners(graph)
    queue = deque(corners)
    visited = set(corners)
    last_node: str = ""

    # Multi-source BFS reaches the unique center last
    while queue:
        node = queue.popleft()
        last_node = node
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return last_node


if __name__ == "__main__":
    light_manual: list[str] = (INPUT_DIR / "day06.txt").read_text().splitlines()

    test_lights_manual = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
    expected_test_graph = {
        "7": {"8", "5"},
        "8": {"6", "7", "3"},
        "6": {"9", "8", "1", "5"},
        "9": {"6", "4", "2"},
        "1": {"6", "4", "3"},
        "4": {"9", "1"},
        "5": {"6", "7", "2"},
        "2": {"9", "5"},
        "3": {"8", "1"},
    }
    assert parse_graph(test_lights_manual) == expected_test_graph
    assert set(find_corners(expected_test_graph)) == {"7", "4", "2", "3"}
    assert day_six(test_lights_manual) == "6"
    print(day_six(light_manual))
