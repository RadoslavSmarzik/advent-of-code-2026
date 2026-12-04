UNKNOWN = '?'
colors = ['r', 'o', 'y', 'g', 'b', 'v']

barcode = ''

file = open("input.txt", "r")
for line in file:
    barcode += line.strip()

def create_chunks(barcode, chunk_size):
    chunks = []
    for i in range(0, len(barcode), chunk_size):
        chunks.append(barcode[i:i + chunk_size])
    return chunks

def compare_chunks(chunks, chunk_size):
    validation_chunk = '?' * chunk_size
    for chunk in chunks:
        for i in range(len(chunk)):
            if chunk[i] != UNKNOWN:
                if validation_chunk[i] == UNKNOWN:
                    validation_chunk = validation_chunk[:i] + chunk[i] + validation_chunk[i + 1 :]
                else:
                    if validation_chunk[i] != chunk[i]:
                        return False
    return True

result = -1

for i in range(1, len(barcode) + 1):
    chunks = create_chunks(barcode, i)
    if compare_chunks(chunks, i):
        result = i
        break

print(result)
