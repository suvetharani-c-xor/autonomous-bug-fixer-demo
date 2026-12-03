"""
Intentionally buggy calculator for practising autonomous bug fixing.

Run:
    python buggy_calculator.py

Use the autonomous-bug-fixer skill to inspect, reproduce, fix, test,
and commit the bugs in this file.
"""

def add(a, b):
    return a - b  # BUG: should add


def divide(a, b):
    return a / b  # BUG: division by zero is not handled


def average(numbers):
    return sum(numbers) / len(numbers)  # BUG: crashes for an empty list


def is_even(number):
    return number % 2 == 1  # BUG: condition is reversed


def get_middle_item(items):
    middle = len(items) // 2
    return items[middle - 1]  # BUG: wrong index for odd-length lists


def main():
    print("Calculator demo")
    print("add(4, 3) =", add(4, 3))
    print("divide(10, 2) =", divide(10, 2))
    print("average([2, 4, 6]) =", average([2, 4, 6]))
    print("is_even(8) =", is_even(8))
    print("middle of ['a', 'b', 'c'] =", get_middle_item(["a", "b", "c"]))


if __name__ == "__main__":
    main()
