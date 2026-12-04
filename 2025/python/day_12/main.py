from pathlib import Path

SAMPLE_PATH = Path(__file__).parent / "sample.txt"
INPUT_PATH = Path(__file__).parent / "input.txt"

def normalize_shape(coords: list[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    if not coords:
        return tuple()
        
    # Find the offset
    min_x = min(c[0] for c in coords)
    min_y = min(c[1] for c in coords)

    # Apply the shift
    normalized_coords = [(c[0] - min_x, c[1] - min_y) for c in coords]
    
    # Canonical sorting: sort by Y first, then X (primary Y, secondary X)
    return tuple(sorted(normalized_coords, key=lambda c: (c[1], c[0])))

def generate_all_pesent_rotations(presents: set[tuple[int]]) -> None:
    for present in presents:
        initial_shape = next(iter(present))
        MAX = 2

        # Rotate initial shape and mirror it
        rot_90 = []
        rot_180 = []
        rot_270 = []
        mirror = []
        for coordinate in initial_shape:
            rot_90_coordinate = (coordinate[1], MAX - coordinate[0])
            rot_90.append(rot_90_coordinate)

            rot_180_coordinate = (MAX - coordinate[0], MAX - coordinate[1])
            rot_180.append(rot_180_coordinate)

            rot_270_coordinate = (MAX - coordinate[1], coordinate[0])
            rot_270.append(rot_270_coordinate)

            mirror_coordinate = (MAX -coordinate[0], coordinate[1])
            mirror.append(mirror_coordinate)

        present.add(normalize_shape(rot_90))
        present.add(normalize_shape(rot_180))
        present.add(normalize_shape(rot_270))
        present.add(normalize_shape(mirror))

        #Mirror inital shape and rotatate that one too
        mirror_90 = []
        mirror_180 = []
        mirror_270 = []

        for coordinate in mirror:
            rot_90_coordinate = (coordinate[1], MAX - coordinate[0])
            mirror_90.append(rot_90_coordinate)

            rot_180_coordinate = (MAX - coordinate[0], MAX - coordinate[1])
            mirror_180.append(rot_180_coordinate)

            rot_270_coordinate = (MAX - coordinate[1], coordinate[0])
            mirror_270.append(rot_270_coordinate)

        present.add(normalize_shape(mirror_90))
        present.add(normalize_shape(mirror_180))
        present.add(normalize_shape(mirror_270))
                    
def print_shape(shape_coords: list[tuple[int, int]]):
    """
    Prints a 2D visualization of a polyomino shape given its coordinates.
    Assumes the coordinates are normalized (min x and min y are 0).
    
    Args:
        shape_coords: A list or tuple of (x, y) coordinates representing the cells of the shape.
    """
    if not shape_coords:
        print("Empty Shape")
        return

    # 1. Determine the bounding box dimensions
    max_x = max(c[0] for c in shape_coords)
    max_y = max(c[1] for c in shape_coords)
    
    # Grid dimensions (max coordinate + 1)
    width = max_x + 1
    height = max_y + 1

    # 2. Convert the coordinate list into a set for fast lookup
    # This allows checking if a cell (x, y) is part of the shape in O(1) time.
    shape_set = set(shape_coords)
    
    # 3. Iterate through the grid and print the visualization
    # We iterate by row (y) first, then by column (x).
    for y in range(height):
        row_output = ""
        for x in range(width):
            if (x, y) in shape_set:
                row_output += "#"  # Part of the present
            else:
                row_output += "."  # Empty space
        
        # Add a label for the Y-axis if the grid is large
        if height > 5:
            print(f"y={y:2d}: {row_output}")
        else:
            print(row_output)

    print()
    
def solve_region(grid_size, present_requirements):
    if present_requirements == 0:
        return True



def parse_puzzle_input(path: Path) -> tuple:
    present_shapes = list()

    with open(path, "r") as file:
        lines = file.readlines()

        # Get the basic shapes for the presents
        present_index = 0
        for i in range(0, 30, 5):
            # Each present is 4 lines long including it's index number
            shape = []
            for j in range(1,4):
                # We cycle through the 3 present shape lines and calculate normalized coordinates for positions with a #
                shape_line = lines[i + j].strip()
                for x in range(len(shape_line)):
                    if shape_line[x] == "#":
                        shape.append((x, j-1))

            present_shapes.append({tuple(sorted(shape, key = lambda s: s[1]))})
            present_index += 1

        # Now, let's get the shapes of the available positions under that tree.
        regions = []
        for i in range(30, len(lines)):
            grid_size, present_requirements = lines[i].split(": ")
            grid_size = list(map(int, grid_size.split("x")))
            present_requirements = list(map(int, present_requirements.split(" ")))
            regions.append((grid_size, present_requirements))

        return (present_shapes, regions)



if __name__ == "__main__":
    presents, regions = parse_puzzle_input(SAMPLE_PATH)

    generate_all_pesent_rotations(presents)

    present_index = 0
    for present in presents:
        print(f"present {present_index}")
        for shape in present:
            print(shape)
            print_shape(shape)
        print()
        present_index += 1

    