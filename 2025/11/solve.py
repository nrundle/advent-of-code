import argparse
from elf import helpers
from functools import cache
import numpy as np


devices = dict()


def parse(data):
    for line in data:
        device = line.split(":")[0]
        connections = line.split(":")[1].strip().split()
        global devices
        devices[device] = connections.copy()


@cache
def get_paths_to_out(device):
    if device == "out":
        return 1
    return sum(map(get_paths_to_out, devices[device]))


@cache
def get_paths_to_out2(device):
    if device == "out":
        return np.array((1, 0, 0, 0))

    total = sum(map(get_paths_to_out2, devices[device]))

    if device == "dac":
        total = np.array((0, total[0], 0, total[2]))
    elif device == "fft":
        total = np.array((0, 0, total[0], total[1]))
    return total


@helpers.timer()
def part1(data):
    parse(data)
    paths = get_paths_to_out("you")
    get_paths_to_out.cache_clear()
    return paths


@helpers.timer()
def part2(data):
    parse(data)
    paths = get_paths_to_out2("svr")
    get_paths_to_out2.cache_clear()
    return paths[3]


def solve(part, expected_result):
    with open("test_input.txt") as f:
        data = f.read().splitlines()

    if part == 1:
        result = part1(data)
    else:
        with open("test_input2.txt") as f:
            data = f.read().splitlines()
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
            solve(part=1, expected_result=5)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=2)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
