TREE = '#'

map = []

file = open("input.txt", "r")
for line in file:
    row = [x for x in line.strip()]
    map.append(row)

trees = []

for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] == TREE:
            trees.append((i, j))

def is_square(tree1, tree2):
    x_diff = tree2[1] - tree1[1]
    y_diff = tree2[0] - tree1[0]
    next_tree1 = (tree1[0] + x_diff, tree1[1] - y_diff)
    next_tree2 = (tree2[0] + x_diff, tree2[1] - y_diff)
    return next_tree1 in trees and next_tree2 in trees
    
squares_counter = 0

for i in range(len(trees)):
    for j in range(i + 1, len(trees)):
            if is_square(trees[i], trees[j]):
                 squares_counter += 1

print(int(squares_counter/2))