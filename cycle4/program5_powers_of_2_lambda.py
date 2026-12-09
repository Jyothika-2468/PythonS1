power = lambda x: 2 ** x

n = int(input("Enter the number of terms: "))

for i in range(n):
    print(power(i), end=" ")
print()
