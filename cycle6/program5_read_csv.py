import csv

f = open("file2.csv", "r")

reader = csv.reader(f)

for row in reader:
    print(row)

f.close()
