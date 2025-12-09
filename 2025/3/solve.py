import argparse
from elf import helpers


def joltage(batteries, digits_left):
    if digits_left == 0: return 0

    for digit in range(9, 0, -1):
        max_pos = len(batteries) - digits_left
        pos = batteries.find(str(digit))
        if -1 < pos <= max_pos:
            return (digit * (10**(digits_left - 1))) + joltage(batteries[pos+1:], digits_left - 1)


@helpers.timer()
def part1(data):
    joltages = [joltage(bank, 2) for bank in data]
    return sum(joltages)


@helpers.timer()
def part2(data):
    joltages = [joltage(bank, 12) for bank in data]
    return sum(joltages)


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
            solve(part=1, expected_result=357)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=3121910778619)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
