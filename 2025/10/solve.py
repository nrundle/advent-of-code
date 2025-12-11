import argparse
from dataclasses import dataclass
from itertools import combinations, product
from elf import helpers
import sympy


@dataclass
class Machine():
    light_diagram: list[bool]
    buttons: list[tuple[int, ...]]
    joltages: list[int]
    lights: list[bool]
    counters: list[int]


    def press_button(self, button):
        for light in self.buttons[button]:
            self.lights[light] = not self.lights[light]
            self.counters[light] += 1

    def reset_lights(self):
        self.lights = [False for _ in range(len(self.lights))]

    def __str__(self):
        result = "["
        for light in self.lights:
            if light:
                result += "#"
            else:
                result += "."
        result += "]"
        return result


def parse(data):
    machines = []
    for line in data:
        light_diagram = line.split()[0][1:-1]
        light_diagram = light_diagram.replace(".", "0").replace("#", "1")
        light_diagram = [bool(int(light)) for light in light_diagram]

        buttons = line.split()[1:-1]
        buttons = [button[1:-1].split(',') for button in buttons]
        buttons = [tuple([int(light) for light in button]) for button in buttons]

        joltages = line.split()[-1]
        joltages = [int(joltage) for joltage in joltages[1:-1].split(',')]

        lights = [False for _ in range(len(light_diagram))]
        counters = [0 for _ in range(len(joltages))]
        machines.append(Machine(light_diagram, buttons, joltages, lights, counters))
    return machines


@helpers.timer()
def part1(data):
    machines = parse(data)
    fewest_presses = []
    for machine in machines:
        for num_buttons in range(1, len(machine.buttons) + 1):
            for buttons in combinations(range(len(machine.buttons)), num_buttons):
                machine.reset_lights()
                for button in buttons:
                    machine.press_button(button)
                if machine.lights == machine.light_diagram:
                    fewest_presses.append(num_buttons)
                    break
            else:
                continue
            break
    return sum(fewest_presses)


@helpers.timer()
def part2(data):
    machines = parse(data)
    least_presses_total = []
    for machine in machines:
        variables = sympy.symbols(' '.join([chr(val) for val in range(ord('a'), ord('a') + len(machine.buttons))]), integer=True)
        matrices = []
        for button in machine.buttons:
            lights = [0 for _ in range(len(machine.lights))]
            for light in button:
                lights[light] = 1
            matrices.append(sympy.Matrix(lights))
        C = sympy.Matrix(machine.joltages)
        equations = []
        for i in range(len(matrices[0])):
            equation = "0"
            for j in range(len(variables)):
                equation += f" + variables[{j}] * matrices[{j}][i]"
            equation += "- C[i]"
            equations.append(eval(equation))
        solution = sympy.solve(equations, variables)
        unknowns = []
        for variable in variables:
            if not solution.get(variable):
                unknowns.append(variable)
        least_presses = 10**10
        for values in product(range(max(machine.joltages)), repeat=len(unknowns)):
            dict_values = {z[0]: z[1] for z in zip(unknowns, values)}
            presses = sum([v for v in dict_values.values()])
            coeffs = dict_values.copy()
            for variable in variables:
                if solution.get(variable):
                    button_press = solution.get(variable).subs(dict_values)
                    if not button_press.is_integer or button_press < 0:
                        presses = 10**10 # Invalid
                        break
                    else:
                        coeffs[variable] = button_press
                        presses += button_press
            if presses < least_presses:
                least_presses = presses
        least_presses_total.append(least_presses)
    return sum(least_presses_total)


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
            solve(part=1, expected_result=7)
        if args.part == 0 or args.part == 2:
            solve(part=2, expected_result=33)
        if args.part not in [0, 1, 2]:
            print("Error part must be 1 or 2")
            exit(1)
    except AssertionError as err:
        print(err)
        exit(2)


if __name__ == "__main__":
    main()
