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


def water_plant(plant_name: str) -> bool:
    if plant_name == str.capitalize(plant_name):
        return True
    else:
        raise PlantError(" Invalid plant name to water: 'lettuce'")


def test_watering_system() -> None:
    print("Testing valid plants...\n")
    print("Opening watering system")

    try:
        for i in ["Cactus", "Tomato", "Apples", "Celleray"]:
            water_plant(i)
            print(f"Watering {i}: [OK]")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print("Closing watering system")
    print("\nTesting invalid plants...")
    print("Opening watering system")
    try:
        for i in ["Cactus", "Tomato", "apples", "Celleray"]:
            water_plant(i)
            print(f"Watering {i}: [OK]")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print("Closing watering system")
    print("\ncleanup happens always despite errors")


if __name__ == "__main__":
    test_watering_system()


"""
| Resource             |
| Database connections |
| Network sockets      |
| Memory               |
| Locks                |
"""
