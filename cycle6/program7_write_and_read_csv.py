import csv

data = [
    {'Name': 'Anu', 'rno': 31, 'Mark': 90},
    {'Name': 'Ammu', 'rno': 32, 'Mark': 85}
]

f = open("file4.csv", "w", newline="")

writer = csv.DictWriter(f, fieldnames=['Name', 'rno', 'Mark'])

writer.writeheader()
writer.writerows(data)

f.close()

f = open("file4.csv", "r")

reader = csv.reader(f)

for row in reader:
    print(row)

f.close()
