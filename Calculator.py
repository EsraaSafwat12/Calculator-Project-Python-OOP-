# calculator.py

class BasicCalculator:
    """Basic calculator operations"""
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b


class AdvancedCalculator(BasicCalculator):
    """Advanced calculator operations inheriting BasicCalculator"""
    def modulus(self, a, b):
        if b == 0:
            return "Error: Cannot modulus by zero"
        return a % b

    def power(self, a, b):
        if b < 0:
            return "Error: Power must be non-negative"
        result = 1
        for _ in range(int(b)):
            result *= a
        return result

    def sqrt(self, a):
        if a < 0:
            return "Error: Negative number"
        x = a
        for _ in range(10):
            x = (x + a / x) / 2
        return x
        # main.py
from calculator import AdvancedCalculator

def main():
    calc = AdvancedCalculator()

    while True:
        print("\nCalculator Menu")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Modulus")
        print("6. Power")
        print("7. Square Root")
        print("8. Exit")

        choice = input("Choose operation: ")

        if choice == "8":
            print("Goodbye!")
            break

        try:
            if choice == "7":
                a = float(input("Enter number: "))
                print("Result:", calc.sqrt(a))
            else:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    print("Result:", calc.add(a, b))
                elif choice == "2":
                    print("Result:", calc.subtract(a, b))
                elif choice == "3":
                    print("Result:", calc.multiply(a, b))
                elif choice == "4":
                    print("Result:", calc.divide(a, b))
                elif choice == "5":
                    print("Result:", calc.modulus(a, b))
                elif choice == "6":
                    print("Result:", calc.power(a, b))
                else:
                    print("Invalid choice")
        except ValueError:
            print("Invalid input! Please enter a number.")



