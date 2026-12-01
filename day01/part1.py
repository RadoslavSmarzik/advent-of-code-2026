ids = []

file = open("input.txt", "r")
for line in file:
    ids.append(int(line.strip()))

ids_counter = {}

for id in ids:
    if not id in ids_counter.keys():
        ids_counter[id] = 1
    else:
        ids_counter[id] = ids_counter[id] + 1

top_3_ids = []

for i in range(3):
    max_id = -1
    max_counter = -1
    for id, count in ids_counter.items():
        if count > max_counter:
            max_counter = count
            max_id = id
    top_3_ids.append(max_id)
    ids_counter.pop(max_id)

result = top_3_ids[0] * top_3_ids[1] * top_3_ids[2]

print(result)
