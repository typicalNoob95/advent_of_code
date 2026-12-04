grid = list()

with open("2026/python/03/input.txt", "r") as input:
    for line in input.readlines():
        grid.append([c for c in line.strip()])

grid_height = len(grid)
grid_width = len(grid[0])

number_of_squares = 0

for y in range(0, grid_height):
    for x in range(0, grid_width):
        actual_position = grid[y][x]
        if actual_position == "#":
                for distance in range(1, grid_width):
                    if y+distance >= grid_height or x+distance >= grid_width:
                        continue
                    if grid[y][x+distance] == "#" and grid[y+distance][x] == "#" and grid[y+distance][x+distance] == "#":
                        number_of_squares += 1

print(f"part one: {number_of_squares}")

number_of_squares = 0
tree_positions = set(
                        (y,x)
                        for y, line in enumerate(grid) 
                        for x, c in enumerate(line) 
                        if c == "#"
                    )

for i, (y1, x1) in enumerate(tree_positions):
    for j, (y2, x2) in enumerate(tree_positions):
        if i == j:
            continue
        
        # Calculate the diffence in the y and x coordinate plan
        delta_y = y2-y1
        delta_x = x2-x1
        
        # Calculate tree positions for square with 90 deg rotation
        third_tree = (y1 - delta_x, x1 + delta_y)
        fourth_tree = (y2 - delta_x, x2 + delta_y)

        # Check that the calculated positions are trees
        if third_tree not in tree_positions or fourth_tree not in tree_positions:
            continue
    
        number_of_squares += 1

# Each square will be calculated 4 times, so we need to divide by 4.
number_of_squares = number_of_squares // 4

print(f"part two: {number_of_squares}")
