import itertools

barcodes = list()

with open("2026/python/04/input.txt", "r") as file:
    for line in file:
        barcodes.append(line.strip())

def calculate_instruction_length(barcode: str) -> int:
    # if all colors are ? then we need only one instruction
    if all(c == "?" for c in barcode):
        return 1

    barcode_length = len(barcode)

    # We check for each posible instruction length from 1 to the length of the barcode.
    for length in range(1, barcode_length+1):
        # New function I learned to "batch" iterable data into chunks of n length.
        color_groups = itertools.batched(barcode, length)
        # Zip_longest takes the value of each index and makes a tuple out of them and fills out to the longest length
        color_by_index_list = itertools.zip_longest(*color_groups, fillvalue="?")

        for color_by_index in color_by_index_list:
            color_by_index_set = set(color_by_index)

            # We don't care about the ? we just want to make sure that there is only one color by index
            color_by_index_set.discard("?")

            if len(color_by_index_set) > 1:
                break
        else:
            return length



total_instruction_length = 0
for barcode in barcodes:
  instruction_length = calculate_instruction_length(barcode)
  total_instruction_length += instruction_length
  
print(f"Part one: {total_instruction_length}")

giant_barcode = "".join(barcodes)
print(f"Part two: {calculate_instruction_length(giant_barcode)}")