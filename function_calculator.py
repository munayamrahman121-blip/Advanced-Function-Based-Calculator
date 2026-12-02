
# =====================================================
#          ADVANCED FUNCTION BASED CALCULATOR
# =====================================================

# ------------------ BASIC OPERATIONS ------------------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        return "Error: Cannot use zero as divisor!"
    return a % b


def floor_division(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a // b


# ------------------ OPERATION DICTIONARY ------------------

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "^": power,
    "%": modulus,
    "//": floor_division
}


# ------------------ CALCULATION HISTORY ------------------

history = []


# ------------------ CALCULATE FUNCTION ------------------

def calculate(operator, a, b):

    if operator not in operations:
        result = f"Error: Unsupported operator '{operator}'"

    else:
        try:
            result = operations[operator](a, b)

        except OverflowError:
            result = "Error: Result is too large!"

        except (ValueError, TypeError):
            result = "Error: Invalid mathematical operation!"

    history.append({
        "a": a,
        "b": b,
        "operator": operator,
        "result": result
    })

    return result


# ------------------ SHOW HISTORY ------------------

def show_history():

    if not history:
        print("\nNo calculation history found!")
        return

    print("\n========== CALCULATION HISTORY ==========")

    for idx, record in enumerate(history, start=1):

        print(
            f"{idx}. {record['a']} "
            f"{record['operator']} "
            f"{record['b']} = {record['result']}"
        )


# ------------------ CLEAR HISTORY ------------------

def clear_history():

    if not history:
        print("\nHistory is already empty!")
        return

    history.clear()
    print("\nHistory cleared successfully!")


# ------------------ SHOW ERROR HISTORY ------------------

def show_errors_only():

    error_records = list(
        filter(
            lambda r: isinstance(r["result"], str)
            and r["result"].startswith("Error"),
            history
        )
    )

    if not error_records:
        print("\nNo errors found!")
        return

    print("\n========== ERROR HISTORY ==========")

    for idx, record in enumerate(error_records, start=1):

        print(
            f"{idx}. {record['a']} "
            f"{record['operator']} "
            f"{record['b']} ==> {record['result']}"
        )


# ------------------ DISPLAY MENU ------------------

def show_menu():

    print("\n" + "=" * 45)
    print("          ADVANCED CALCULATOR")
    print("=" * 45)

    print("""
    [1] Addition             (+)
    [2] Subtraction          (-)
    [3] Multiplication       (*)
    [4] Division             (/)
    [5] Power                (^)
    [6] Modulus              (%)
    [7] Floor Division       (//)

    [8] Show History
    [9] Show Error History
    [10] Clear History
    [0] Exit
    """)

    print("=" * 45)


# ------------------ MAIN PROGRAM ------------------

def main():

    print("\nWelcome to Advanced Python Calculator!")

    while True:

        show_menu()

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("\nInvalid input! Please enter a number.")
            continue

        if choice == 0:

            print("\nThank you for using Calculator!")
            print("Program terminated successfully.")
            break

        elif choice == 8:
            show_history()
            continue

        elif choice == 9:
            show_errors_only()
            continue

        elif choice == 10:
            clear_history()
            continue

        elif choice not in range(1, 8):

            print("\nInvalid choice! Please try again.")
            continue

        operator_list = ["+", "-", "*", "/", "^", "%", "//"]

        operator = operator_list[choice - 1]

        try:
            a = float(input("\nEnter first number: "))
            b = float(input("Enter second number: "))

        except ValueError:
            print("\nInvalid number! Please enter numeric values.")
            continue

        result = calculate(operator, a, b)

        print("\n----------- RESULT -----------")
        print(f"Calculation: {a} {operator} {b}")
        print(f"Result: {result}")
        print("------------------------------")


# ------------------ PROGRAM START ------------------

if __name__ == "__main__":
    main()
