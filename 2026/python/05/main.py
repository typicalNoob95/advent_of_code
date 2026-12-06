from itertools import product
from functools import partial
from collections import deque

def append_display_value(actual_value: str, added_value: int) -> str:
    if actual_value == "0":
        actual_value = ""

    new_value = actual_value + str(added_value)
    return new_value

def multiply_display_value(actual_value: str, multiplier: int) -> str:
    return str(int(actual_value) * multiplier)

def divide_displayed_value(actual_value: str, divider: int) -> str:
    return str(int(actual_value) // divider)

def replace_instances(actual_value: str, old: int, new: int) -> str:
    return actual_value.replace(str(old), str(new))

def to_octal(actual_value: str) -> str:
    return oct(int(actual_value)).replace("0o", "")

def backspace(actual_value: str) -> str:
    if len(actual_value) == 1:
        return "0"
    return actual_value[0:-1]

commands = {
    partial(append_display_value, added_value=5),
    partial(multiply_display_value, multiplier=6),
    partial(replace_instances, old=1, new=9),
    to_octal,
    partial(divide_displayed_value, divider=3),
    partial(append_display_value, added_value=3),
    partial(multiply_display_value, multiplier=7),
    backspace,
    partial(replace_instances, old=0, new=9)
    }

def part_1():
    all_possible_commands_groups = product(commands, repeat=3)

    all_displayed_value = set()
    for command_group in all_possible_commands_groups:
        displayed_value = "0"
        for command in command_group:
            displayed_value = command(displayed_value)
        all_displayed_value.add(displayed_value)

    print(f"Part one: {sum(map(int, all_displayed_value))}")

def part_2():
    all_displayed_value = set("0")
    queue = deque(["0"])

    while queue:
        displayed_value = queue.popleft()
        for command in commands:
            new_displayed_value = command(displayed_value)
            if len(new_displayed_value) > 4:
                continue
            if new_displayed_value not in all_displayed_value:
                queue.append(new_displayed_value)
                all_displayed_value.add(new_displayed_value)
    print(f"Part one: {sum(map(int, all_displayed_value))}")

part_1()
part_2()
