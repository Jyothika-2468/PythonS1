f1 = open("first.txt", "r")
f2 = open("second.txt", "w")

lines = f1.readlines()

for i in range(len(lines)):
    if i % 2 == 0:
        f2.write(lines[i])

f1.close()
f2.close()

print("First File:")
f1 = open("first.txt", "r")
print(f1.read())
f1.close()

print("Second File:")
f2 = open("second.txt", "r")
print(f2.read())
f2.close()

print("Odd lines copied successfully")
