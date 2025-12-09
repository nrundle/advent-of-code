import argparse
from elf import helpers


@helpers.timer()
def part1(data):
    directions = []
    for line in data:
        direction = line[0]
        count = int(line[1:])
        # Only keep the remainder after full rotations
        count = count % 100
        if direction == "L": count = -count
        directions.append(count)

    positions = [50]
    for direction in directions:
        new_position = positions[-1] + direction
        if new_position < 0:
            new_position += 100
        elif new_position > 99:
            new_position -= 100
        positions.append(new_position)
    return positions.count(0)


@helpers.timer()
def part2(data):
    directions = []
    for line in data:
        direction = line[0]
        count = int(line[1:])
        full_rotations = count // 100
        count = count % 100
        if direction == "L": count = -count
        directions.append((count, full_rotations))

    positions = [50]
    zeros = 0
    for direction, full_rotations in directions:
        zeros += full_rotations
        new_position = positions[-1] + direction
        if new_position < 0:
            new_position += 100
            if positions[-1] != 0: zeros += 1
        elif new_position > 99:
            new_position -= 100
            if new_position != 0: zeros += 1
        positions.append(new_position)
    return zeros + positions.count(0)


def solve(part, expected_result):
    with open("test_input.txt") as f:
        data = f.read().splitlines()

    if part == 1:
        result = part1(data)
    else:
        result = part2(data)
    assert result == expected_result, f"ERROR in part {part}: {result} != {expected_result}"

    with open("input.txt") as f:
        data = f.read().splitlines()

    if part == 1:
        result = part1(data)
    else:
        result = part2(data)
    print(f"Solution for part {part}: {result}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=0, help="Part to solve, default: ALL")
    args = parser.parse_args()

    try:
        if args.part == 0 or args.part == 1:
            solve(part=1, expected_result=3)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=6)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
