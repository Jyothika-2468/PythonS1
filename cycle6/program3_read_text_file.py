f = open("file.txt", "r")

lines = []

for line in f:
    lines.append(line)

print(lines)

f.close()
