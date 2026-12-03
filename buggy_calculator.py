"""
Intentionally buggy calculator for practising autonomous bug fixing.

Run:
    python buggy_calculator.py

Use the autonomous-bug-fixer skill to inspect, reproduce, fix, test,
and commit the bugs in this file.
"""

def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("Cannot calculate the average of an empty list")
    return sum(numbers) / len(numbers)


def is_even(number):
    return number % 2 == 0


def get_middle_item(items):
    if not items:
        raise ValueError("Cannot get the middle item of an empty list")
    middle = len(items) // 2
    return items[middle]


def main():
    print("Calculator demo")
    print("add(4, 3) =", add(4, 3))
    print("divide(10, 2) =", divide(10, 2))
    print("average([2, 4, 6]) =", average([2, 4, 6]))
    print("is_even(8) =", is_even(8))
    print("middle of ['a', 'b', 'c'] =", get_middle_item(["a", "b", "c"]))


if __name__ == "__main__":
    main()
