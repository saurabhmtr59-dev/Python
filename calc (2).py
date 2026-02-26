import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    return a % b

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if not isinstance(n, int):
        raise ValueError("Factorial requires an integer input")
    return math.factorial(n)

def square_root(n):
    if n < 0:
        raise ValueError("Square root is not defined for negative numbers")
    return math.sqrt(n)

def display_menu():
    print("\n" + "="*40)
    print("           ADVANCED CALCULATOR")
    print("="*40)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Modulus")
    print("7. Factorial")
    print("8. Square Root")
    print("9. Exit")
    print("="*40)

def get_number(prompt, allow_float=True):
    while True:
        try:
            if allow_float:
                return float(input(prompt))
            else:
                return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_integer(prompt):
    return get_number(prompt, allow_float=False)

def main():
    while True:
        display_menu()
        
        try:
            choice = get_integer("Enter choice: ")
            
            if choice == 9:
                print("Program terminated")
                break
                
            if choice == 7:  # Factorial
                num = get_integer("Enter number: ")
                result = factorial(num)
                print(f"Factorial = {result}")
                
            elif choice == 8:  # Square Root
                num = get_number("Enter number: ")
                result = square_root(num)
                print(f"Square Root = {result}")
                
            elif choice in [1, 2, 3, 4, 5, 6]:  # Operations requiring two numbers
                num1 = get_number("Enter first number: ")
                num2 = get_number("Enter second number: ")
                
                if choice == 1:
                    result = add(num1, num2)
                    print(f"Result = {result}")
                elif choice == 2:
                    result = subtract(num1, num2)
                    print(f"Result = {result}")
                elif choice == 3:
                    result = multiply(num1, num2)
                    print(f"Result = {result}")
                elif choice == 4:
                    result = divide(num1, num2)
                    print(f"Result = {result}")
                elif choice == 5:
                    result = power(num1, num2)
                    print(f"Result = {result}")
                elif choice == 6:
                    result = modulus(num1, num2)
                    print(f"Result = {result}")
            else:
                print("Invalid choice. Please select a number between 1 and 9.")
                
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()