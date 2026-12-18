# Name: __________  Roll No: __________  Unit: 2  Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin 0.Exit")
    choice = input("Choice: ")
    if choice == "0": break
    try:
        if choice in ("1", "2", "3", "4", "5"):
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1": result = a + b
            elif choice == "2": result = a - b
            elif choice == "3": result = a * b
            elif choice == "4":
                if b == 0: raise ZeroDivisionError("Cannot divide by zero")
                result = a / b
            else: result = a ** b
            expression = f"{a} operation {b}"
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0: raise NegativeSqrtError("Square root of negative number is not real")
            result = math.sqrt(a)
            expression = f"sqrt({a})"
        elif choice == "7":
            a = float(input("Number (must be positive): "))
            result = math.log(a)
            expression = f"log({a})"
        elif choice == "8":
            a = float(input("Angle in degrees: "))
            result = math.sin(math.radians(a))
            expression = f"sin({a} degrees)"
        else:
            print("Invalid choice.")
            continue
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError as e:
        print("Math error:", e)
    except NegativeSqrtError as e:
        print("Custom error:", e)
    except (OverflowError, ValueError) as e:
        print("Calculation error:", e)
    else:
        print("Result:", result)
        history.append((expression, result))
    finally:
        print("Audit: calculator operation checked.")

print("\nValid calculation history:")
for item in history:
    print(item[0], "=", item[1])
