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

least_3_ids = []

for i in range(3):
    min_id = -1
    min_counter = 999999999999999
    for id, count in ids_counter.items():
        if count < min_counter:
            min_counter = count
            min_id = id
    least_3_ids.append(min_id)
    ids_counter.pop(min_id)

result = least_3_ids[0] * least_3_ids[1] * least_3_ids[2]

print(result)
