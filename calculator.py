# ============================================================
# Module: Calculator Logic | Code 01
# ============================================================
def calculate(number1, operator, number2):

    if operator == "+":
        return number1 + number2

    elif operator == "-":
        return number1 - number2

    elif operator == "*":
        return number1 * number2

    elif operator == "/":
        if number2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        return number1 / number2

    else:
        raise ValueError("Unsupported operator")
