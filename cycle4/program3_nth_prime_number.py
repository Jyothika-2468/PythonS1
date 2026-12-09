def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


n = int(input("Enter the position of prime number: "))

if n <= 0:
    print("Enter a positive position")
else:
    count = 0
    num = 2

    while count < n:
        if is_prime(num):
            count += 1
        if count < n:
            num += 1

    print("The", n, "th prime number is:", num)
