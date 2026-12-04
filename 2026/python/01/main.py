from collections import Counter

id_list = list()

with open("2026/python/01/input.txt", "r") as file:
    for line in file.readlines():
        id_list.append(line.strip())

id_counter = Counter(id_list)
three_most_common = [int(id[0]) for id in id_counter.most_common(3)]
three_least_common = [int(id[0]) for id in id_counter.most_common()[-3::]]


part_1 = three_most_common[0] * three_most_common[1] * three_most_common[2]
part_2 = three_least_common[0] * three_least_common[1] * three_least_common[2]
print(f"part one: {part_1}")
print(f"part two: {part_2}")