from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "input"


def day_two(program: str, waypoints_pattern: str) -> int:
    distance = 0
    current_position = 0

    for target_color in program:

        if target_color not in waypoints_pattern:
            raise ValueError(f"Invalid color: {target_color}")

        for _ in range(len(waypoints_pattern)):
            current_position += 1
            distance += 1

            if current_position == len(waypoints_pattern):
                current_position = 0

            if waypoints_pattern[current_position] == target_color:
                break

    return distance


if __name__ == '__main__':
    with open(INPUT_DIR / 'day02.txt', 'r') as f:
        robot_program = f.readline().strip()

    assert day_two('obbvb', 'roygbv') == 16
    assert day_two('roygbv', 'roygbv') == 11
    assert day_two('vbgyor', 'roygbv') == 30
    assert day_two('vvvvvv', 'roygbv') == 35

    print(day_two(robot_program, 'roygbv'))
