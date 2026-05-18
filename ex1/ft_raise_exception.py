#!/usr/bin/env python3


"""
ex1 from Python02.
This excersie shows ...
"""


def input_temperature(temp_str: str) -> int:
    """
    this funciton convert the input string to int
    using int(). if the value is a specific range
    it return the value. otherwise it raises a custom
    error type.
    some notes:
        what is the benefit of the error (since the message would)
        printed anyways)? The error type serves the Except block
        in the calling function, so you can do:
        Except Exceptiontyep1
            do so stuff
        Except Exceptiontyep2
            do another stuff
    """
    print(f"Input data is: '{temp_str}'")
    tmp: int = int(temp_str)
    if tmp < 0:
        raise ValueError(f"{tmp}°C is too cold for plants (min 0°C)")
    elif tmp > 40:
        raise ValueError(f"{tmp}°C is too hot for plants (max 40°C)")
    return tmp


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

    print("=== Garden Temperature ===\n")
    result: int = input_temperature("33")
    print(f"Temperature is now: {result}°C\n")
    try:
        result = input_temperature("too_hot")
        print(f"Temperature is now: {result}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}.\n")
    try:
        result = input_temperature("41")
        print(f"Temperature is now: {result}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}.\n")
    try:
        result = input_temperature("-10")
        print(f"Temperature is now: {result}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}.\n")
    print("I still do stuff here despite your stupid input")


if __name__ == "__main__":
    test_temperature()
