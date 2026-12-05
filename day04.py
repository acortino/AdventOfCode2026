from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "input"


def get_divisor_from_distance(distance: int) -> list[int]:
    return [i for i in range(1, distance + 1) if distance % i == 0]


def get_known_characters(barcode: str) -> list[tuple[int, str]]:
    return [(i, char) for i, char in enumerate(barcode) if not char == "?"]


def get_min_instructions(barcode: str) -> int:
    divisors: set[int] = set()
    known_characters = get_known_characters(barcode)

    for i in range(0, len(known_characters) - 1):
        for j in range(i + 1, len(known_characters)):
            if known_characters[i][1] != known_characters[j][1]:
                distance = known_characters[j][0] - known_characters[i][0]
                divisors.update(get_divisor_from_distance(distance))

    candidate = 1

    while candidate in divisors:
        candidate += 1

    return candidate


def day_four(damaged_barcode: list[str]) -> int:
    total_instructions: int = 0
    for barcode in damaged_barcode:
        total_instructions += get_min_instructions(barcode)
    return total_instructions


if __name__ == "__main__":
    damaged_barcode: list[str] = (INPUT_DIR / "day04.txt").read_text().splitlines()

    assert get_divisor_from_distance(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36]
    assert get_known_characters("o??v???y") == [(0, "o"), (3, "v"), (7, "y")]

    assert get_min_instructions("rgbrgbrgbr") == 3
    assert get_min_instructions("?rv") == 2
    assert get_min_instructions("o??v???y") == 5
    assert get_min_instructions("??bg?v??") == 4
    assert get_min_instructions("??b?????") == 1
    assert get_min_instructions("???") == 1

    print(day_four(damaged_barcode))
