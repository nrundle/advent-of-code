import argparse
from itertools import combinations
from elf import helpers
from shapely.geometry.polygon import Polygon


@helpers.timer()
def part1(data):
    tiles = [line.split(',') for line in data]
    tiles = [tuple([int(coordinate) for coordinate in tile]) for tile in tiles]
    largest_area = 0
    for pair in combinations(tiles, 2):
        length = abs(pair[1][0] - pair[0][0]) + 1
        height = abs(pair[1][1] - pair[0][1]) + 1
        area = length * height
        if area > largest_area:
            largest_area = area
    return largest_area


@helpers.timer()
def part2(data):
    tiles = [line.split(',') for line in data]
    tiles = [tuple([int(coordinate) for coordinate in tile]) for tile in tiles]
    tiles.append(tiles[0])
    polygon = Polygon(tiles)

    areas = []
    for pair in combinations(tiles, 2):
        length = abs(pair[1][0] - pair[0][0]) + 1
        height = abs(pair[1][1] - pair[0][1]) + 1
        area = length * height
        areas.append((area, pair))
    areas.sort(reverse=True)

    for area in areas:
        point1 = area[1][0]
        point2 = area[1][1]
        rectangle = Polygon([point1, (point1[0], point2[1]), point2, (point2[0], point1[1])])
        if rectangle.covered_by(polygon):
            return area[0]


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
            solve(part=1, expected_result=50)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=24)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
