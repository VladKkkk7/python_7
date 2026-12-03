import math


def rectangle_area(a, b):
    """Returns the area of a rectangle."""
    return a * b


def triangle_area(base, height):
    """Returns the area of a triangle."""
    return 0.5 * base * height


def circle_area(radius):
    """Returns the area of a circle."""
    return math.pi * radius ** 2


def main():
    print("Choose a shape:")
    print("1 - rectangle")
    print("2 - triangle")
    print("3 - circle")
    choice = input("Your choice: ")

    if choice == "1":
        a = float(input("Side a: "))
        b = float(input("Side b: "))
        print("Rectangle area:", rectangle_area(a, b))
    elif choice == "2":
        base = float(input("Base: "))
        height = float(input("Height: "))
        print("Triangle area:", triangle_area(base, height))
    elif choice == "3":
        radius = float(input("Radius: "))
        print("Circle area:", circle_area(radius))
    else:
        print("Invalid choice")


main()