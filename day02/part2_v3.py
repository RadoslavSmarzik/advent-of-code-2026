file = open("input.txt", "r")
program = file.readline()

program = program.replace('r', '0') # r je na pozicii 0, preto r reprezentujeme ako 0
program = program.replace('o', '1') # o je na pozicii 1, preto o reprezentujeme ako 1
program = program.replace('y', '2') # y je na pozicii 2, preto y reprezentujeme ako 2
program = program.replace('g', '3') # g je na pozicii 3, preto g reprezentujeme ako 3
program = program.replace('b', '4') # b je na pozicii 4, preto b reprezentujeme ako 4
program = program.replace('v', '5') # v je na pozicii 5, preto v reprezentujeme ako 5

#        | r (0) | o (1) | y (2) | g (3) | b (4) | v (5) 
#  r (0) |   6   |   1   |   2   |   3   |   4   |   5
#  o (1) |   5   |   6   |   1   |   2   |   3   |   4
#  y (2) |   4   |   5   |   6   |   1   |   2   |   3
#  g (3) |   3   |   4   |   5   |   6   |   1   |   2
#  b (4) |   2   |   3   |   4   |   5   |   6   |   1
#  v (5) |   1   |   2   |   3   |   4   |   5   |   6
# Matica distances reprezentuje vzdialenosti z jedneho waypointu do druheho.
# Vzdialenost z waypointu x na waypoint y je hodnota v matici na pozicii [x][y].
# Napriklad vzdialesnost z y(2) do r(0) je hodnota na pozicii [2][0], cize 4.

distances = []

for i in range(6):
    row = []
    for j in range(0, 6):
        if i == j:
            row.append(6)
        elif j > i:
            row.append(j - i)
        else:
            row.append(j - i + 6)
    distances.append(row)



counters = [0, 0, 0, 0, 0, 0]

for waypoint in program:
    counters[int(waypoint)] +=1

# Poradie v akom sa maju prejst waypointy aby sa dosiahla co najdlhsia vzdialenost.
waypoints_order = [0, 5, 4, 3, 2, 1]

distance = 0
current = 0

for next in waypoints_order:
    if counters[next] != 0:
        distance += distances[current][next]
        distance += 6 * (counters[next] - 1)
        current = next

print(distance)