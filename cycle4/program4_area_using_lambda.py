square = lambda a: a * a
rectangle = lambda length, breadth: length * breadth
triangle = lambda base, height: 0.5 * base * height

side = float(input("Enter side of square: "))
print("Area of square:", square(side))

length = float(input("Enter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))
print("Area of rectangle:", rectangle(length, breadth))

base = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))
print("Area of triangle:", triangle(base, height))
