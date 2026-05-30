import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def sine(x):
    return math.sin(math.radians(x))

def cosine(x):
    return math.cos(math.radians(x))

def tangent(x):
    return math.tan(math.radians(x))

def deg_to_rad(x):
    return math.radians(x)

def rad_to_deg(x):
    return math.degrees(x)

def calculator():
    while True:  
        print("\n--- Scientific Calculator ---")
        print("Select operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Sine (sin)")
        print("6. Cosine (cos)")
        print("7. Tangent (tan)")
        print("8. Degree to Radian")
        print("9. Radian to Degree")
        print("10. Pi (π)")
        print("11. Exit")

        choice = int(input("Enter choice (1-11): "))

        if choice == 11:
            print("End")
            break  

        if choice in [1, 2, 3, 4]:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            if choice == 1:
                print("Result:", add(x, y))
            elif choice == 2:
                print("Result:", subtract(x, y))
            elif choice == 3:
                print("Result:", multiply(x, y))
            elif choice == 4:
                print("Result:", divide(x, y))

        elif choice in [5, 6, 7]:
            angle = float(input("Enter angle in degrees: "))
            if choice == 5:
                print("sin(", angle, ") =", sine(angle))
            elif choice == 6:
                print("cos(", angle, ") =", cosine(angle))
            elif choice == 7:
                print("tan(", angle, ") =", tangent(angle))

        elif choice == 8:
            deg = float(input("Enter degrees: "))
            print("Radians:", deg_to_rad(deg))

        elif choice == 9:
            rad = float(input("Enter radians: "))
            print("Degrees:", rad_to_deg(rad))

        elif choice == 10:
            print("Pi (π) =", math.pi)

        else:
            print("Invalid choice! Please try again.")

calculator()
