import argparse
from elf import helpers


@helpers.timer()
def part1(data):
    ranges = [(int(range.split('-')[0]), int(range.split('-')[1])) for range in data.split(',')]

    invalid_ids = []
    for low, high in ranges:
        for test_id in range(low, high+1):
            str_id = str(test_id)
            # Only need to test even length IDs
            if len(str_id) % 2 == 0:
                mid = int(len(str_id) / 2)
                if str_id[0:mid] == str_id[mid:]:
                    invalid_ids.append(test_id)
    return sum(invalid_ids)


@helpers.timer()
def part2(data):
    ranges = [(int(range.split('-')[0]), int(range.split('-')[1])) for range in data.split(',')]
    invalid_ids = []
    for low, high in ranges:
        for test_id in range(low, high+1):
            str_id = str(test_id)
            # Find all the ways to slice the string to produce equal size slices
            multiples = [n for n in range(1, len(str_id)) if len(str_id) % n == 0]
            # Iterate over each multiple to see if slicing the string produces all identical slices
            for multiple in multiples:
                if len(set([str_id[i:i+multiple] for i in range(0, len(str_id), multiple)])) == 1:
                    invalid_ids.append(test_id)
                    # Stop if invalid detected
                    break
    return sum(invalid_ids)


def solve(part, expected_result):
    with open("test_input.txt") as f:
        data = f.read()

    if part == 1:
        result = part1(data)
    else:
        result = part2(data)
    assert result == expected_result, f"ERROR in part {part}: {result} != {expected_result}"

    with open("input.txt") as f:
        data = f.read()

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
            solve(part=1, expected_result=1227775554)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=4174379265)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
