# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

import math

class NegativeSqrtError(Exception):
    pass

history = []
print("Scientific Calculator: +, -, *, /, power, sqrt, log, sin, cos, tan")
while True:
    op = input("\\nOperation (or q to quit): ").lower()
    if op == "q":
        break
    try:
        if op in ("sqrt", "log", "sin", "cos", "tan"):
            x = float(input("Enter value: "))
            if op == "sqrt":
                if x < 0:
                    raise NegativeSqrtError("Square root of a negative number is not real.")
                result = math.sqrt(x)
            elif op == "log":
                result = math.log(x)
            elif op == "sin":
                result = math.sin(math.radians(x))
            elif op == "cos":
                result = math.cos(math.radians(x))
            else:
                result = math.tan(math.radians(x))
            expression = f"{op}({x})"
        elif op in ("+", "-", "*", "/", "power"):
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if op == "+": result = a + b
            elif op == "-": result = a - b
            elif op == "*": result = a * b
            elif op == "/": result = a / b
            else: result = a ** b
            expression = f"{a} {op} {b}"
        else:
            print("Unknown operation")
            continue
    except ValueError:
        print("Invalid numeric input.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError:
        print("Result is too large.")
    except (NegativeSqrtError, ValueError) as error:
        print("Calculation error:", error)
    else:
        history.append((expression, result))
        print("Result:", result)
    finally:
        print("Audit: calculation attempt completed.")

print("\\nValid calculation history:")
for item in history:
    print(item)
