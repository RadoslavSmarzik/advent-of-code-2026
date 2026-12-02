file = open("input.txt", "r")
program = file.readline()

counters = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

for waypoint in program:
    counters[waypoint] +=1

rearranged_program = 'r' * counters['r'] + 'v' * counters['v'] + 'b' * counters['b'] + 'g' * counters['g'] + 'y' * counters['y'] + 'o' * counters['o']

waypoints = "roygbv"

distance = 0
current = 'r'

for next in rearranged_program:
    current_index = waypoints.index(current)
    next_index = waypoints.index(next)
    if next_index > current_index:
        distance += next_index - current_index
    else:
        distance += 6 - current_index + next_index
    current = next

print(distance)