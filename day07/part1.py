locations = {}
instructions = []

file = open("input.txt", "r")
for line in file:
    locations[line.split()[0]] = (-1, -1)
    instructions.append(line)

while locations["SHOVEL"] == (-1, -1):
    delete_instructions = []
    for instruction in instructions:
        if "is at" in instruction:
            split = instruction.split()
            locations[split[0]] = (int(split[3].split(",")[0]), int(split[3].split(",")[1]))
            delete_instructions.append(instruction)
        elif "is between" in instruction:
            split = instruction.split()
            if split[3] in locations.keys() and locations[split[3]] != (-1, -1) and split[5] in locations.keys() and locations[split[5]] != (-1, -1):
                t1 = locations[split[3]]
                t2 = locations[split[5]]
                t3 = tuple((max(a, b) - min(a,b)) // 2 for a, b in zip(t1, t2))
                t4 = tuple(min(a, b) for a, b in zip(t1, t2))
                locations[split[0]] = tuple(a + b for a, b in zip(t4, t3))
                delete_instructions.append(instruction)
        elif "from" in instruction:
            split = instruction.split()
            if split[4] in locations.keys() and locations[split[4]] != (-1, -1):
                t1 = locations[split[4]]
                t2 = (int(split[2].split(",")[0]), int(split[2].split(",")[1]))
                locations[split[0]] = tuple(a + b for a, b in zip(t1, t2))
                delete_instructions.append(instruction)

result = str(locations["SHOVEL"][0]) + "," + str(locations["SHOVEL"][1])
print(result)