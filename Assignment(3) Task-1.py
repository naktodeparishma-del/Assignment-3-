# task1_factorial.py
# Task 1: Calculate Factorial Using a Function

def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact

def main():
    try:
        n = int(input("Enter a number: "))
        if n < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Factorial of", n, "is:", factorial(n))
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()