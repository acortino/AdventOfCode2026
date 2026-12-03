import math

def day_one():
    appearances = {}
    with open('input/day_one.txt', 'r') as day_one_list:
        for line in day_one_list:
            if value := line.strip():
                key = int(value)
                appearances[key] = appearances.get(key, 0) + 1

        top_keys = sorted(appearances, key=appearances.get, reverse=True)[:3]
        return math.prod(top_keys)

if __name__ == '__main__':
    print(day_one())
