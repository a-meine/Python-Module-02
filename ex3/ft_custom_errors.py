#!/usr/bin/env python3


class GardenError(Exception):
    def __init__(self, error_message: str = "Unknown plant error"):
        self.error_message = error_message
        super().__init__(self.error_message)


class WaterError(GardenError):
    def __init__(self, error_message: str = "Unknown water error"):
        super().__init__(error_message=error_message)


class PlantError(GardenError):
    def __init__(self, error_message: str = "Unknown plant error"):
        super().__init__(error_message=error_message)


class TemperatureRangeError(PlantError):
    def __init__(
        self, temp: int,
        error_message:  str = "Temperature range error"
    ):
        super().__init__(error_message=error_message)
        self.temp = temp
        if (temp < 0):
            self.error_message = f"input temp {self.temp}°C is too low"
        if temp > 40:
            self.error_message = f"input temp {self.temp}°C is too high"


def ft_raise_temp_range(temp: int) -> None:
    if temp < 0:
        raise TemperatureRangeError(temp=temp)
    if temp > 40:
        raise TemperatureRangeError(temp=temp)


def ft_raise_temp_error(temp: int) -> None:
    if temp < 0 or temp > 40:
        raise PlantError("temperature error")
    print(f"Temperatre is now: {temp}°C")


def ft_rasie_water_error(water_flow: int) -> None:
    if water_flow > 50:
        raise WaterError("Too much water")


def ft_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")
    print("Testing PlantError...")
    try:
        # ft_raise_temp_error(10)
        ft_raise_temp_error(41)
    except PlantError as e:
        print(f"Caught PlantError: {e.error_message}")
    try:
        # ft_raise_temp_error(10)
        ft_raise_temp_range(41)
    except TemperatureRangeError as e:
        print(f"Caught TemperatureRangeError: {e.error_message}")
    print("\n")
    print("Testing WaterError...")
    try:
        ft_rasie_water_error(100)
    except WaterError as e:
        print(f"Caught PlantError: {e.error_message}")
    print("\n")
    print("Testing GardenError as parent class...")
    try:
        # ft_raise_temp_error(10)
        ft_raise_temp_error(41)
    except GardenError as e:
        print(f"Caught GardenError: {e.error_message}")
    try:
        # ft_raise_temp_error(10)
        ft_raise_temp_range(41)
    except GardenError as e:
        print(f"Caught GardenError: {e.error_message}")
    try:
        ft_rasie_water_error(100)
    except GardenError as e:
        print(f"Caught GardenError: {e.error_message}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_errors()


"""
custom vs buitl-in exceptions:
    - Built-in: ValueError, ZeroDivisionErro etc..
        they are raised automatically but can also be
        raised manually (see ex1)
    - Custom error can only be raising by calling
        a raising function
    If an exception is uncaught the progra mexits
"""
