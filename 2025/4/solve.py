import argparse
from itertools import product
from elf import helpers


def valid_cell(row, col, max_row, max_col):
    return (0 <= row <= max_row) and (0 <= col <= max_col)


def count_rolls_for_cell(grid, rows, cols, row, col):
    max_row = rows - 1
    max_col = cols - 1
    cells = [(row - 1, col - 1),
             (row - 1, col),
             (row - 1, col + 1),
             (row, col - 1),
             (row, col + 1),
             (row + 1, col - 1),
             (row + 1, col),
             (row + 1, col + 1)
    ]
    count = 0
    for row, col in cells:
        if valid_cell(row, col, max_row, max_col):
            count += grid[row][col]
    return count


def count_rolls(grid):
    counts = []
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == 0:
                # Don't count cells without a roll
                continue
            counts.append(count_rolls_for_cell(grid, len(grid), len(grid[0]), row, col))
    return counts


def find_rolls(grid, rows, cols):
    rolls_to_remove = []
    for row, col in product(range(rows), range(cols)):
        if grid[row][col] == 0:
            # Don't count cells without a roll
            continue
        if count_rolls_for_cell(grid, rows, cols, row, col) < 4:
            rolls_to_remove.append((row, col)) # Mark cell for removal
    return rolls_to_remove


def remove_rolls(grid, rolls_to_remove):
    for row, col in rolls_to_remove:
        grid[row][col] = 0


@helpers.timer()
def part1(data):
    grid = []
    for line in data:
        line = line.replace(".", "0").replace("@", "1")
        grid.append([int(i) for i in line])
    counts = count_rolls(grid)
    return sum([1 for count in counts if count < 4])


@helpers.timer()
def part2(data):
    grid = []
    for line in data:
        line = line.replace(".", "0").replace("@", "1")
        grid.append([int(i) for i in line])

    rows = len(grid)
    cols = len(grid[0])

    count = 0
    while True:
        rolls_to_remove = find_rolls(grid, rows, cols)
        remove_rolls(grid, rolls_to_remove)
        count += len(rolls_to_remove)
        if not rolls_to_remove:
            break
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
            solve(part=1, expected_result=13)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=43)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
