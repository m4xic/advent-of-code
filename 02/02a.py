with open('input') as f:
    program = list(f.read().strip())

print(program)
waypoints = ["r", "o", "y", "g", "b", "v"] * 999
distance_travelled = 0

while program:
    current_search_letter = program[0]
    distance_travelled += 1
    if current_search_letter == waypoints[0]: program.pop(0)
    waypoints.pop(0)

print(distance_travelled-1)