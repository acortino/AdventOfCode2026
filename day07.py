from functools import cache
from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "input"

Coordinates = tuple[float, float]


def solve(instructions: dict[str, tuple], target: str = "SHOVEL") -> Coordinates:
    visiting = set()

    @cache
    def resolve(point: str) -> Coordinates:
        if point in visiting:
            raise ValueError(f"Circular dependency: {point}")

        visiting.add(point)

        try:
            return calculate_coordinates(point)
        finally:
            visiting.remove(point)

    def calculate_coordinates(point: str) -> Coordinates:
        instruction = instructions[point]

        match instruction:
            case ("absolute", coords):
                return coords

            case ("relative", (dx, dy), dependency):
                x, y = resolve(dependency)
                return x + dx, y + dy

            case ("between", point1, point2):
                x1, y1 = resolve(point1)
                x2, y2 = resolve(point2)
                return (x1 + x2) / 2, (y1 + y2) / 2

            case _:
                raise ValueError(f"Unknown instruction: {instruction}")

    return resolve(target)


def parse_instructions(coordinates: list[str]) -> dict[str, tuple]:
    results: dict = {}
    for line in coordinates:
        point, instruction = line.split(" is ", 1)
        point = point.strip()

        match instruction.split():
            case ["between", point1, "and", point2]:
                results[point] = ("between", point1, point2)
            case [coords, "from", dependency]:
                x, y = coords.split(",")
                results[point] = ("relative", (int(x), int(y)), dependency)
            case ["at", coords]:
                x, y = coords.split(",")
                results[point] = ("absolute", (int(x), int(y)))
            case _:
                raise ValueError(f"Unknown instruction: {line}")

    return results


if __name__ == "__main__":
    coordinates: list[str] = (INPUT_DIR / "day07.txt").read_text().splitlines()

    # Parser's tests
    lines = [
        "A is at 100,200",
        "B is 20,40 from A",
        "C is 40,60 from A",
        "SHOVEL is between B and C",
    ]

    expected = {
        "A": ("absolute", (100, 200)),
        "B": ("relative", (20, 40), "A"),
        "C": ("relative", (40, 60), "A"),
        "SHOVEL": ("between", "B", "C"),
    }

    assert parse_instructions(lines) == expected

    # Solver's tests
    instructions: dict = {
        "A": ("absolute", (100, 200)),
        "B": ("relative", (20, 40), "A"),
        "C": ("relative", (40, 60), "A"),
        "SHOVEL": ("between", "B", "C"),
    }

    assert solve(instructions) == (130, 250)
    assert solve(instructions, "A") == (100, 200)
    assert solve(instructions, "B") == (120, 240)
    assert solve(instructions, "C") == (140, 260)

    # State isolation tests
    assert solve({"A": ("absolute", (10, 20))}, "A") == (10, 20)
    assert solve({"A": ("absolute", (30, 40))}, "A") == (30, 40)

    # Circular deps
    instructions = {
        "A": ("relative", (10, 20), "B"),
        "B": ("relative", (30, 40), "A"),
    }
    try:
        solve(instructions, "A")
    except ValueError as e:
        assert "Circular dependency" in str(e)
    else:
        raise AssertionError("Expected ValueError")

    # Unknown instructions
    instructions = {
        "A": ("unknown", (10, 20), "B"),
    }
    try:
        solve(instructions, "A")
    except ValueError as e:
        assert "Unknown instruction:" in str(e)
    else:
        raise AssertionError("Expected ValueError")

    # ADvent Of Code example
    lines = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]

    assert solve(parse_instructions(lines)) == (10185, 13797)

    instructions = parse_instructions(coordinates)
    x, y = solve(instructions)
    print(f"{int(x)},{int(y)}")
