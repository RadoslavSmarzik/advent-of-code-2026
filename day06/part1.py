import math

connections = []
all_ids = set()

file = open("input.txt", "r")
for line in file:
    id1 = int(line[: line.index("-")])
    all_ids.add(id1)
    if "," in line:
        id2 = int(line[line.index("-") + 1 : line.index(",")])
        all_ids.add(id2)
        connections.append((id1, id2))
        connections.append((id2, id1))
        other_ids = [int(x) for x in line[line.index(",") + 1 :].split(",")]
        for id in other_ids:
            all_ids.add(id)
            connections.append((id1, id))
            connections.append((id, id1))
    else:
        id2 = int(line[line.index("-") + 1 :])
        all_ids.add(id2)
        connections.append((id1, id2))
        connections.append((id2, id1))

def find_corners(all_ids, connections):
    corners = set()
    for id in all_ids:
        connections_counter = 0
        for connection in connections:
            if id == connection[0] or id == connection[1]:
                connections_counter += 1
        if connections_counter == 4:
            corners.add(id)
    return corners

def remove_corners(all_ids, connections):
    corners = find_corners(all_ids, connections)
    remove_connections = []
    for corner in corners:
        for connection in connections:
            if corner in connection:
                remove_connections.append(connection)
        all_ids.remove(corner)
    for r_c in remove_connections:
        connections.remove(r_c)

while len(all_ids) > 1:
    remove_corners(all_ids, connections)

print(all_ids[0])