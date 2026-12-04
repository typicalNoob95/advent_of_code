import re, itertools
from pathlib import Path

SAMPLE_PATH = Path(__file__).parent / "sample.txt"
INPUT_PATH = Path(__file__).parent / "input.txt"

def parse_

def part_one(machines: list[dict]):
   pass

def part_two():
    pass

if __name__ == "__main__":
    machines = []
    with open(SAMPLE_PATH, "r") as file:
        for line in file.readlines():
            match = re.match(r"^\[([.#]+)\] ([()\d, ]+) \{([\d,]+)\}$", line.strip())
           
            wanted_lights, buttons, jolts = match.groups()
            wanted_lights = {index for index, char in enumerate(wanted_lights) if char == "#"}
            buttons = [set(map(int, button[1:-1].split(','))) for button in buttons.split()]
            jolts = list(map(int, jolts.split(",")))

            print(wanted_lights)
            print(buttons)
            print(jolts)
            print()