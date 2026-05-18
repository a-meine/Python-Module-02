#!/usr/bin/env python3


"""
ex0 from Python02.
This excersie introduces basic usage of try/except blocks
"""


def input_temperature(temp_str: str) -> int:
    """
    this funciton takes a string a input and uses
    int() (see built-ins) to convert the string to
    an integer.
    It returns the integer after conversion
    """
    print(f"Input data is: '{temp_str}'")
    return int(temp_str)


def test_temperature() -> None:
    """
    The folowing function is for try except clauses
    How to know which except cases to add?
    The are three ways:
    - Manual trial and erro
    - documentation of try/except
    - check source code of simliar projects

    using the base exception calss is good in case you
    don't know what could happen and wanna see everythng logged
    """

    print("=== Garden Temperature Checker ===\n")
    result: int = input_temperature("33")
    print(f"Temperature is now: {result}°C\n")
    try:
        result = input_temperature("too_hot")
        print(f"Temperature is now: {result}°C\n")
    except ValueError as error:
        print(f"Error: {error}.\nPlease enter valid numbers\n")
    print("I still do stuff here despite your stupid input")


if __name__ == "__main__":
    test_temperature()
