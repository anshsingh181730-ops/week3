
class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return a / b

# Main Program
calc = Calculator()

while True:
    print("\n----- CALCULATOR -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Calculator closed.")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = calc.add(num1, num2)

        elif choice == "2":
            result = calc.subtract(num1, num2)

        elif choice == "3":
            result = calc.multiply(num1, num2)

        elif choice == "4":
            result = calc.divide(num1, num2)

        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numbers!")

    except ZeroDivisionError as e:
        print("Error:", e)

    except Exception as e:
        print("Unexpected error:", e)