grid = list()

with open("2026/python/03/input.txt", "r") as input:
    for line in input.readlines():
        grid.append([c for c in line.strip()])

# If I get all the tree positions I don't really need to check for grid boundaries
tree_positions = set(
                        (y,x)
                        for y, line in enumerate(grid) 
                        for x, c in enumerate(line) 
                        if c == "#"
                    )

grid_height = len(grid)
grid_width = len(grid[0])

number_of_grid_aligned_squares = 0

for y in range(0, grid_height):
    for x in range(0, grid_width):
        if (y, x) in tree_positions:
                for distance in range(1, grid_width):
                    # calculate all the other positions for this distance for a tree square to be valid
                    calculated_positions = (
                        (y, x+distance),
                        (y+distance, x),
                        (y+distance, x+distance)
                    )

                    # Check that they are all in the tree positions set
                    if all(calculated_position in tree_positions for calculated_position in calculated_positions):
                        number_of_grid_aligned_squares += 1

print(f"part one: {number_of_grid_aligned_squares}")

number_of_squares = 0

for i, (y1, x1) in enumerate(tree_positions):
    for j, (y2, x2) in enumerate(tree_positions):
        if i == j:
            continue
        
        # Calculate the diffence in the y and x coordinate plan
        delta_y = y2-y1
        delta_x = x2-x1
        
        # Calculate tree positions for square with 90 deg rotation
        calculated_positions = (
            (y1 - delta_x, x1 + delta_y),
            (y2 - delta_x, x2 + delta_y)
        )

        # Check that the calculated positions are trees
        if all(tree in tree_positions for tree in calculated_positions):
            number_of_squares += 1

# Each square will be calculated 4 times because we get all the trees in the loops, so we need to divide by 4.
number_of_squares = number_of_squares // 4

print(f"part two: {number_of_squares}")
