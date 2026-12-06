with open('input') as f:
    input_grid = f.read().split("\n")

print(input_grid)

grid = []

for line in input_grid: grid.append(list(line))

max_length = len(grid[0])
squares_found = 0

for y in range(len(grid)):
    for x in range(len(grid[y])):
        # If it's not a #, we can skip straight away
        if grid[y][x] == '.': continue

        # If it's a #, we need to look through each bit of the rest of the line to identify squares
        # eg if x=0, we need to check x=1, x=2, x=3 and x=4 for 

        for x_2 in range(x+1, max_length):
            current_square_length = x_2 - x
            y_2 = y + current_square_length

            # prevent out of range error
            if y_2 > len(grid)-1: continue

            if grid[y][x] == "#" and grid[y][x_2] == "#" and grid[y_2][x] == "#" and grid[y_2][x_2] == "#":
                squares_found += 1
                print(f"square found! {x=}, {y=}, {x_2=}, {y_2=}")

print(squares_found)