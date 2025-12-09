import argparse
from functools import cache
from elf import helpers


@helpers.timer()
def part1(data):
    diagram = data
    start = diagram[0].find("S")
    beam_columns = set([start])
    splits = 0
    for row in range(1, len(diagram)):
        beams_removed = set()
        beams_added = set()
        for beam_column in beam_columns:
            if diagram[row][beam_column] == ".":
                diagram[row] = diagram[row][:beam_column] + "|" + diagram[row][beam_column+1:]
            elif diagram[row][beam_column] == "^":
                left_beam = beam_column - 1
                right_beam = beam_column + 1
                if left_beam >= 0:
                    diagram[row] = diagram[row][:left_beam] + "|" + diagram[row][left_beam+1:]
                    beams_added.add(left_beam)
                if right_beam < len(diagram[row]):
                    diagram[row] = diagram[row][:right_beam] + "|" + diagram[row][right_beam+1:]
                    beams_added.add(right_beam)
                beams_removed.add(beam_column)
                splits += 1
        beam_columns.difference_update(beams_removed)
        beam_columns.update(beams_added)
    return splits


@cache
def process(diagram, beam):
    if not diagram:
        return 1
    for row in range(len(diagram)):
        if diagram[row][beam] == "^":
            # split time
            left_timeline = beam - 1
            right_timeline = beam + 1
            if left_timeline >= 0 and right_timeline < len(diagram[row]):
                return process(diagram[row+1:], left_timeline) + process(diagram[row+1:], right_timeline)
            elif left_timeline >= 0:
                return process(diagram[row+1:], left_timeline)
            elif right_timeline < len(diagram[row]):
                return process(diagram[row+1:], right_timeline)
    # Ran to completion
    return 1


@helpers.timer()
def part2(data):
    diagram = data
    start = diagram[0].find("S")
    return process(tuple(diagram)[1:], start)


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
            solve(part=1, expected_result=21)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=40)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
