class BMW:
    """BMW car class with specific implementations of methods."""
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "BMW max speed: 250 km/h"


class Ferrari:
    """Ferrari car class with specific implementations of methods."""
    def fuel_type(self):
        return "Petrol (High Octane)"

    def max_speed(self):
        return "Ferrari max speed: 340 km/h"


# Function to demonstrate polymorphism
def car_details(car):
    """
    Accepts any car object that has fuel_type() and max_speed() methods.
    Calls the methods without knowing the exact class type.
    """
    try:
        print(f"Fuel Type: {car.fuel_type()}")
        print(f"Max Speed: {car.max_speed()}")
    except AttributeError:
        print("Error: The object does not have the required methods.")


if __name__ == "__main__":
    # Create objects of BMW and Ferrari
    bmw_car = BMW()
    ferrari_car = Ferrari()

    print("=== BMW Details ===")
    car_details(bmw_car)

    print("\n=== Ferrari Details ===")
    car_details(ferrari_car)