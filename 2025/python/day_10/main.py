import numpy as np
from scipy.linalg import lu

def gaussian_elimination(press_matrix, lights):
    

def part_one(machines: list[dict]):
    for machine in machines:
        number_of_lights: int = len(machine["lights"])
        number_of_button_sets = len(machine["buttons"])

        press_matrix = []
        for l in range(number_of_lights):
            light_touched = []
            for bs in range(number_of_button_sets):
                if l in machine["buttons"][bs]:
                    light_touched.append(1)
                else:
                    light_touched.append(0)

            press_matrix.append(light_touched)

        for light in press_matrix:
            print(light)
        print()


def part_two():
    pass

if __name__ == "__main__":
    machines = []
    with open("2025/python/day_10/sample.txt", "r") as file:
        for line in file.readlines():
            machine = {
                "lights": [],
                "buttons": [],
                "jolts": []
            }

            lights, buttons_and_jolts = line.split(" ", 1)
            buttons, jolts = buttons_and_jolts.split("{")

            lights = lights.replace("[", "").replace("]", "")
            lights_str = lights
            lights = []
            for light in lights_str:
                if light == ".":
                    lights.append(0)
                elif light == "#":
                    lights.append(1)

            buttons = buttons.strip().replace("(", "").replace(")", "").replace(",", "")
            buttons_str = buttons.split(" ")
            buttons = []
            for button_set in buttons_str:
                b = []
                for but in button_set:
                    b.append(int(but))
                buttons.append(b)

            jolts = jolts.strip().replace("}", "").split(",")
            jolts = list(map(int, jolts))
            machine["lights"] = lights
            machine["buttons"] = buttons
            machine["jolts"] = jolts

            machines.append(machine)

    part_one(machines)