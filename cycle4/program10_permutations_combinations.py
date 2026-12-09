def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact


def permutation(n, r):
    return factorial(n) // factorial(n - r)


def combination(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))


n = int(input("Enter n: "))
r = int(input("Enter r: "))

if n >= 0 and r >= 0 and r <= n:
    print("Permutation:", permutation(n, r))
    print("Combination:", combination(n, r))
else:
    print("Invalid input")
