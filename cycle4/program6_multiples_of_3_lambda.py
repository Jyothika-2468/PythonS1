multiple = lambda x: x * 3

n = int(input("Enter the number of multiples: "))
print(n, "multiples of 3:")

for i in range(1, n + 1):
    print(multiple(i), end=" ")
print()
