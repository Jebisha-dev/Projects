
import numpy as np

def addition(a, b):
    return np.add(a, b)

def subtraction(a, b):
    return np.subtract(a, b)

def multiplication(a, b):
    return np.multiply(a, b)

def Division(a, b):
    if b != 0:
        return np.divide(a, b)
    else:
        return "Cannot divide by zero"

def Squareroot(a):
    if a >= 0:
        return np.sqrt(a)
    else:
        return "Invalid input for square root"

def Power(a, b):
    return np.power(a, b)

def square(a):
    return np.square(a)

def sine(a):
    return np.sin(np.radians(a))

def cosine(a):
    return np.cos(np.radians(a))

def tangent(a):
    return np.tan(np.radians(a))


while True:

    print("\nScientific Calculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("6. Square Root")
    print("7. Power")
    print("8. Square")
    print("9. Sine")
    print("10. Cosine")
    print("11. Tangent")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Calculator closed!")
        break

    elif choice in [1, 2, 3, 4, 7]:

        a = float(input("Enter the value of a: "))
        b = float(input("Enter the value of b: "))

        if choice == 1:
            result = addition(a, b)

        elif choice == 2:
            result = subtraction(a, b)

        elif choice == 3:
            result = multiplication(a, b)

        elif choice == 4:
            result = Division(a, b)

        elif choice == 7:
            result = Power(a, b)

    elif choice in [6, 8, 9, 10, 11]:

        c = float(input("Enter the number / angle: "))

        if choice == 6:
            result = Squareroot(c)

        elif choice == 8:
            result = square(c)

        elif choice == 9:
            result = sine(c)

        elif choice == 10:
            result = cosine(c)

        elif choice == 11:
            result = tangent(c)

    else:
        print("Invalid choice!")
        continue

    print("Result:", result)
