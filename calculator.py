"""A simple command-line calculator."""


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


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": power,
}


def calculate(expression):
    """Evaluate a simple 'a op b' expression string."""
    parts = expression.split()
    if len(parts) != 3:
        raise ValueError("Expression must have the form: <number> <op> <number>")
    a = float(parts[0])
    op = parts[1]
    b = float(parts[2])
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator: {op}")
    return OPERATIONS[op](a, b)


def main():
    print("Scientific Calculator")
    print("Enter expressions like: 5 + 3 or 2 ** 8   (type 'quit' to exit)")
    while True:
        try:
            expr = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if expr.lower() in {"quit", "exit"}:
            break
        try:
            result = calculate(expr)
            print(f"= {result:g}")
        except ValueError as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
