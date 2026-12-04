"""A simple command-line calculator."""


def add(first: float, second: float) -> float:
    return first + second


def subtract(first: float, second: float) -> float:
    return first - second


def multiply(first: float, second: float) -> float:
    return first * second


def divide(first: float, second: float) -> float:
    if second == 0:
        raise ValueError("Cannot divide by zero.")
    return first / second


def read_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    operations = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide),
    }

    print("Python Calculator")

    while True:
        print("\n1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Choose an operation (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid choice. Please select 1, 2, 3, 4, or 5.")
            continue

        first = read_number("Enter the first number: ")
        second = read_number("Enter the second number: ")

        name, operation = operations[choice]
        try:
            result = operation(first, second)
            print(f"{name} result: {result}")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
