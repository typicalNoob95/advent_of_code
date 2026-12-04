from collections import Counter

train_program = list()

with open('2026/python/02/input.txt', "r") as input:
    for instruction in input.readline():
        train_program.append(instruction)

sequence = "roygbv"
sequence_length = len(sequence)

def distance(source: str, dest: str) -> int:
    # If we have to get to the same color, we have to do the whole deal over again
    if source == dest:
        return sequence_length
    else:
        return (sequence.index(dest) - sequence.index(source)) % sequence_length
    
def greatest_distance(source: int, destinations: list[str]) -> tuple[str, int]:
    if destinations:
        best_destination = max(destinations, key=lambda d: distance(source, d))
        return (best_destination, distance(source, best_destination))
    return tuple()

position = "r"
total_distance = 0
for instruction in train_program:
    total_distance += distance(position, instruction)
    position = instruction

print(f"part one: {total_distance}")

train_program_counter = Counter(train_program)

position = "r"
total_distance = 0

while train_program_counter:
    next_destination, next_distance = greatest_distance(position, train_program_counter.keys())
    total_distance += next_distance
    position = next_destination
    train_program_counter[next_destination] -= 1
    if train_program_counter[next_destination] == 0:
        del train_program_counter[next_destination]

print(f"part two: {total_distance}")



