def add(*args):
    """Returns the sum of a variable number of integer arguments."""
    total = 0
    for num in args:
        total += num
    return total


print("Arguments 1: ", 10, 20)
print("Sum:", add(10, 20))

print("Arguments 2: ", 10, 20, 30)
print("Sum:", add(10, 20, 30))

print("Arguments 3: ", 10, 20, 30, 40)
print("Sum:", add(10, 20, 30, 40))

print("Docstring:", add.__doc__)
