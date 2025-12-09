import argparse
import math
from elf import helpers


def parse_operators(operators):
    parsed_operators = []
    temp_string = operators[0]
    for c in operators[1:]:
        if c != ' ':
            parsed_operators.append(temp_string)
            temp_string = c
        else:
            temp_string += c
    # Add the last one in
    parsed_operators.append(temp_string + c)
    return parsed_operators


def fix_problems(problems, operators):
    # First, break rows into individual values based on column widths
    rows = []
    for row in problems:
        parsed_row = []
        column_index = 0
        for operator in operators:
            column_width = len(operator)
            parsed_row.append(row[column_index:column_index + column_width - 1])
            column_index += column_width
        rows.append(parsed_row.copy())

    # Next, split the digits apart in each column of each row
    rows = [[[digit for digit in value] for value in row] for row in rows]

    # Then, group by problems
    fixed_problems = []
    for i in range(len(rows[0])):
        problem = []
        for row in rows:
            problem.append(row[i])
        fixed_problems.append(problem.copy())

    # Now, rearrange the problems vertically and turn into integers
    fixed_problems = [[value for value in zip(*problem)] for problem in fixed_problems]
    fixed_problems = [[int("".join(value)) for value in problem] for problem in fixed_problems]

    return fixed_problems


@helpers.timer()
def part1(data):
    problems = [d.split() for d in data]
    operators = problems[-1].copy()
    problems = [[int(n) for n in problem] for problem in problems[0:-1]]
    problems = [problem for problem in zip(*problems)]
    answers = []
    for i, operator in enumerate(operators):
        if operator == "+":
            answers.append(sum(problems[i]))
        else:
            answers.append(math.prod(problems[i]))
    return sum(answers)


@helpers.timer()
def part2(data):
    problems = data[:-1]
    operators = data[-1]

    # Get operators with their column widths retained
    operators = parse_operators(operators)

    # Adjust the problems to read the correct way
    problems = fix_problems(problems, operators)

    answers = []
    for i, operator in enumerate(operators):
        if operator.strip() == "+":
            answers.append(sum(problems[i]))
        else:
            answers.append(math.prod(problems[i]))
    return sum(answers)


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
            solve(part=1, expected_result=4277556)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=3263827)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
