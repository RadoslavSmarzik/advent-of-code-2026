file = open("input.txt", "r")
program = file.readline()

waypoints = "roygbv"

distance = 0
current = 'r'

for next in program:
    current_index = waypoints.index(current)
    next_index = waypoints.index(next)
    if next_index > current_index:
        distance += next_index - current_index
    else:
        distance += 6 - current_index + next_index
    current = next

print(distance)