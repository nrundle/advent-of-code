import argparse
from itertools import combinations
from math import sqrt
from elf import helpers


def get_distances(junction_boxes):
    distances = []
    for pair in combinations(junction_boxes, 2):
        box1 = pair[0]
        box2 = pair[1]
        distance = sqrt((box2[0] - box1[0])**2 + (box2[1] - box1[1])**2 + (box2[2] - box1[2])**2)
        distances.append((distance, box1, box2))
    return sorted(distances)


@helpers.timer()
def part1(data, connections):
    junction_boxes = [line.split(",") for line in data]
    junction_boxes = [tuple([int(coordinate) for coordinate in box]) for box in junction_boxes]
    distances = get_distances(junction_boxes)

    circuits = []
    for distance in distances[:connections]:
        box1 = distance[1]
        box2 = distance[2]
        circuit_found = False
        for circuit in circuits:
            if box1 in circuit or box2 in circuit:
                circuit.add(box1)
                circuit.add(box2)
                circuit_found = True
                break
        if not circuit_found:
            circuits.append(set([box1, box2]))

    # Combine circuits that share at least one box
    while True:
        modified = False
        for i in range(len(circuits) - 1):
            for j in range(i+1, len(circuits)):
                if not circuits[i].isdisjoint(circuits[j]):
                    circuits[i].update(circuits[j])
                    circuits.pop(j)
                    modified = True
                    break
            else:
                continue
            break
        if not modified:
            break

    circuits.sort(key=len, reverse=True)
    return len(circuits[0]) * len(circuits[1]) * len(circuits[2])


@helpers.timer()
def part2(data):
    junction_boxes = [line.split(",") for line in data]
    junction_boxes = [tuple([int(coordinate) for coordinate in box]) for box in junction_boxes]
    distances = get_distances(junction_boxes)

    circuits = [set([box]) for box in junction_boxes]
    for distance in distances:
        box1 = distance[1]
        box2 = distance[2]
        for circuit in circuits:
            if box1 in circuit or box2 in circuit:
                circuit.add(box1)
                circuit.add(box2)
                break

        # Combine circuits that share at least one box
        while True:
            modified = False
            for i in range(len(circuits) - 1):
                for j in range(i+1, len(circuits)):
                    if not circuits[i].isdisjoint(circuits[j]):
                        circuits[i].update(circuits[j])
                        circuits.pop(j)
                        modified = True
                        break
                else:
                    continue
                break
            if not modified:
                break
        if len(circuits) == 1:
            return box1[0] * box2[0]
    return 0



def solve(part, expected_result):
    with open("test_input.txt") as f:
        data = f.read().splitlines()

    if part == 1:
        result = part1(data, 10)
    else:
        result = part2(data)
    assert result == expected_result, f"ERROR in part {part}: {result} != {expected_result}"

    with open("input.txt") as f:
        data = f.read().splitlines()

    if part == 1:
        result = part1(data, 1000)
    else:
        result = part2(data)
    print(f"Solution for part {part}: {result}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=0, help="Part to solve, default: ALL")
    args = parser.parse_args()

    try:
        if args.part == 0 or args.part == 1:
            solve(part=1, expected_result=40)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=25272)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
