import argparse
from elf import helpers


@helpers.timer()
def part1(data):
    fresh_ids = [line for line in data if "-" in line]
    fresh_ids = [range(int(n.split('-')[0]), int(n.split('-')[1])+1) for n in fresh_ids]
    ids = [int(line) for line in data if "-" not in line and line != ""]
    count = 0
    for test_id in ids:
        if any([test_id in fresh_id_range for fresh_id_range in fresh_ids]):
            count += 1
    return count


@helpers.timer()
def part2(data):
    fresh_ids = [line for line in data if "-" in line]
    fresh_ids = [(int(n.split('-')[0]), int(n.split('-')[1])) for n in fresh_ids]
    fresh_ids.sort()

    # Consolidate overlapping ranges
    while True:
        updated = False
        for i in range(1, len(fresh_ids)):
            if fresh_ids[i][0] <= fresh_ids[i-1][1]:
                # combine ranges into 1
                fresh_ids[i-1] = (fresh_ids[i-1][0], max(fresh_ids[i-1][1], fresh_ids[i][1]))
                fresh_ids.pop(i)
                updated = True
                break # exit for loop early
        if not updated:
            break # exit while loop

    # Count ids
    count = 0
    for low, high in fresh_ids:
        count += (high - (low - 1))
    return count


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
            solve(part=2, expected_result=14)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
