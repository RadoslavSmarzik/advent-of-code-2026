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
    corner_connections = set()
    for id in all_ids:
        connections_counter = 0
        id_connections = []
        for connection in connections:
            if connection[0] == id or connection[1] == id:
                connections_counter += 1
                id_connections.append(connection)
        if connections_counter == 4 or connections_counter == 2:
            corners.add(id)
            corner_connections.update(id_connections)
    return (corners, corner_connections)

while len(all_ids) > 1:
    corners = find_corners(all_ids, connections)
    for corner in corners[0]:
        all_ids.remove(corner)
    for corner_connection in corners[1]:
        connections.remove(corner_connection)

print(list(all_ids)[0])
