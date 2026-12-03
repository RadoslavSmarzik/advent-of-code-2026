TREE = '#'

map = []

file = open("input.txt", "r")
for line in file:
    row = [x for x in line.strip()]
    map.append(row)

squares_counter = 0

for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] == TREE:
            if j >= len(map[i]):
                break
            for k in range(j + 1, len(map[i])):
                if map[i][k] == TREE:
                    side = k - j
                    if i + side >= len(map):
                        break 
                    if map[i + side][j] == TREE and map[i + side][k] == TREE:
                        squares_counter += 1

print(squares_counter)