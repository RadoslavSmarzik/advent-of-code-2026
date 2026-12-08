file = open("input.txt", "r")
seed = file.readline().split(":")[1].strip()
start_index = int(file.readline().split(":")[1])
length = int(file.readline().split(":")[1])

step = 1
while len(seed) < start_index + length:
    seed = seed + seed[step -1 : step -1 + step][::-1]
    step += 1

print(seed[start_index - 1 : start_index + length - 1])