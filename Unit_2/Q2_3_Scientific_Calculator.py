
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 2
# Question: 2.3

import math

history = []

class NegativeSqrtError(Exception):
    pass

def calculator():
    while True:
        print("\n--- SCIENTIFIC CALCULATOR ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Show History")
        print("11. Exit")

        choice = input("Enter choice: ")

        if choice == "11":
            print("Calculator Closed!")
            break

        try:
            if choice == "10":
                print("\nCalculation History:")
                for item in history:
                    print(item)
                continue

            if choice not in [str(i) for i in range(1, 10)]:
                raise ValueError("Invalid choice!")

            if choice in ["6", "7", "8", "9"]:
                a = float(input("Enter number: "))
            else:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
            elif choice == "2":
                result = a - b
            elif choice == "3":
                result = a * b
            elif choice == "4":
                result = a / b
            elif choice == "5":
                result = math.pow(a, b)
            elif choice == "6":
                if a < 0:
                    raise NegativeSqrtError("Cannot find square root of negative number")
                result = math.sqrt(a)
            elif choice == "7":
                result = math.log(a)
            elif choice == "8":
                result = math.sin(math.radians(a))
            elif choice == "9":
                result = math.cos(math.radians(a))

        except ValueError as e:
            print("Value Error:", e)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except OverflowError:
            print("Error: Number is too large!")

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        else:
            history.append({
                "Operation": choice,
                "Result": result
            })
            print("Result:", result)

        finally:
            print("Audit Status: Calculation Attempt Completed")

calculator()
