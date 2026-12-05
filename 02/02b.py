with open('input') as f:
    initial_program = list(f.read().strip())

print(initial_program)
waypoints = ["r", "o", "y", "g", "b", "v"] * 9999
distance_travelled = 0

counter = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}
for waypoint in initial_program: counter[waypoint] += 1
print(counter)

program = (["r"] * counter["r"]) + (["v"] * counter["v"]) + (["b"] * counter["b"]) + (["g"] * counter["g"]) + (["y"] * counter["y"]) + (["o"] * counter["o"])
print(program)

while program:
    current_search_letter = program[0]
    distance_travelled += 1
    if current_search_letter == waypoints[0]: program.pop(0)
    waypoints.pop(0)

print(distance_travelled-1)