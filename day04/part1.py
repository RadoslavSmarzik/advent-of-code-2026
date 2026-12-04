UNKNOWN = '?'
colors = ['r', 'o', 'y', 'g', 'b', 'v']

barcodes = []

file = open("input.txt", "r")
for line in file:
    barcodes.append(line.strip())

instructions_lens = [100 for x in range(len(barcodes))]

def instruction_covers_barcode(instruction, barcode, index):
    sequence_from_instruction = instruction * 20
    is_covered = True

    if (len(instruction) == 0):
        is_covered = False
    else:
        for i in range(len(barcode)):
            if barcode[i] != UNKNOWN and barcode[i] != sequence_from_instruction[i]:
                is_covered = False

    if is_covered == True:
        global instructions_counter
        if len(instruction) < instructions_lens[index]:
            instructions_lens[index] = len(instruction)
        return

    next_color = barcode[len(instruction)]
    if next_color == UNKNOWN:
        for color in colors:
            instruction_covers_barcode(instruction + color, barcode, index)
    else:
        instruction_covers_barcode(instruction + next_color, barcode, index)
    

for i in range(len(barcodes)):
    instruction_covers_barcode('', barcodes[i], i)

result = 0
for len in instructions_lens:
    result += len

print(result)


