from math import floor
from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "input"


def interpret_button(button: str, current_value: int) -> int:
    button_clean = button[1:-1]
    if "*" in button_clean:
        return current_value * int(button_clean[1:])
    elif "/" in button_clean:
        return floor(current_value / int(button_clean[1:]))
    elif "oct" == button_clean:
        return int(oct(current_value)[2:])
    elif "bksp" == button_clean:
        return 0 if -10 < current_value < 10 else int(str(current_value)[:-1])
    elif "->" in button_clean:
        return int(str(current_value).replace(button_clean[0], button_clean[3]))
    return int(str(current_value) + str(button_clean))


def explore_tree(
    buttons: list[str], current_value: int, remaining_press: int, results: set[int]
) -> None:
    results.add(current_value)

    if remaining_press <= 0:
        return

    for button in buttons:
        next_value = interpret_button(button, current_value)
        explore_tree(buttons, next_value, remaining_press - 1, results)


def day_five(microwave_buttons: list[str]) -> int:
    results: set[int] = set()
    explore_tree(microwave_buttons, 0, 3, results)
    return sum(results)


if __name__ == "__main__":
    microwave_buttons: list[str] = (INPUT_DIR / "day05.txt").read_text().split(" ")

    assert day_five(["[9]", "[*9]"]) == 3627
    assert day_five(["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]) == 4268

    print(day_five(microwave_buttons))
