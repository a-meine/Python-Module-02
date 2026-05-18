#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    """ raises errors using faulty code on purpose.
    this function performs an error form a lsit of 4"""
    if operation_number == 0:
        print(f"Testing operation {operation_number}...")
        temp: int = int("abc")
        print(f"{temp}")
    elif operation_number == 1:
        print(f"Testing operation {operation_number}...")
        infinite: float = 1/0
        print(f"{infinite}")
    elif operation_number == 2:
        print(f"Testing operation {operation_number}...")
        open("no_file.txt")
    else:
        print(f"Testing operation {operation_number}...")
        a: int = int([1, 3])
        print(f"{a}")


def test_error_types() -> None:
    """ this function shows how to catch different error type
    it uses the error raising funciton garden_operations().

    there are 2 parts:
        - First catching each raised error individually
        - Second showing how multi error in on try blcok work.
            this way the try blcoks will stop as soon as any error
            has been caught.
    """
    print("=== Garden Error Types Demo ===\n")
    for i in [0, 1, 2, 3]:
        try:
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError: bad data provided {e}\n")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: divide by zero {e}\n")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: file not found {e}\n")
        except TypeError as e:
            print(f"Caught TypeError: incompatible types {e}\n")
    try:
        garden_operations(3)
        garden_operations(0)
        garden_operations(1)
        garden_operations(2)
    except ValueError as e:
        print(f"Caught ValueError: bad data provided {e}\n")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: divide by zero {e}\n")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: file not found {e}\n")
    except TypeError as e:
        print(f"Caught TypeError: incompatible types {e}\n")
    print("All operations completed successfully\n")
    print("All error types tested")


if __name__ == "__main__":
    test_error_types()
