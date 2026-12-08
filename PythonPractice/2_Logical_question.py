import math

num1 = 100
num2 = 200
num3 = 300

num4 = num1+num2+num3
print(num4/3)

#write a progrmma to  Calculate the area of a square
side = float(input("Enter the side length of the square: "))
area = side ** 2
print("Area of the square:", area)

# Calculate the area of a rectangle
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))
rectangle_area = length * width
print("Area of the rectangle:", rectangle_area)

# Calculate the area of a regular hexagon
hexagon_side = float(input("Enter the side length of the hexagon: "))
hexagon_area = (3 * math.sqrt(3) / 2) * hexagon_side ** 2
print("Area of the hexagon:", hexagon_area)

