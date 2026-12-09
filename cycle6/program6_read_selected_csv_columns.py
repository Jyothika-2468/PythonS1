import csv

f = open("file3.csv", "r")

reader = csv.reader(f)

for row in reader:
    print(row[0], row[2])

f.close()
