history = []

# Functions for operations
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return "Error! Division by zero." if b == 0 else a / b


# Dictionary to store operations
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


def perform_calculation():
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if operator not in operations:
            print("Invalid operator!")
            return

        result = operations[operator](num1, num2)

        calculation = f"{num1} {operator} {num2} = {result}"
        print("\nResult:", calculation)

        history.append(calculation)

    except ValueError:
        print("Please enter valid numbers.")


def show_history():
    if not history:
        print("No calculations yet.")
    else:
        print("\n--- Calculation History ---")
        for item in history:
            print(item)


def clear_history():
    history.clear()
    print("History cleared.")


def menu():
    while True:
        print("\n===== CALCULATOR =====")
        print("1. Calculate")
        print("2. View History")
        print("3. Clear History")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            perform_calculation()
        elif choice == "2":
            show_history()
        elif choice == "3":
            clear_history()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


menu()