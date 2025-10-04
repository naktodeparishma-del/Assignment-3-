# task2_math_module.py
# Task 2: Using the Math Module for Calculations

import math


def main():
    try:
        num = float(input("Enter a number: "))

        # Square root
        if num >= 0:
            print("Square root:", math.sqrt(num))
        else:
            print("Square root: not defined for negative numbers")

        # Natural logarithm
        if num > 0:
            print("Logarithm:", math.log(num))
        else:
            print("Logarithm: not defined for zero or negative numbers")

        # Sine (in radians)
        print("Sine:", math.sin(num))

    except ValueError:
        print("Invalid input. Please enter a valid number.")


if __name__ == "__main__":
    main()