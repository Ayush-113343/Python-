
from abc import ABC, abstractmethod


# Task 1 & 2: Abstract Class and Encapsulation

class Vehicle(ABC):

    def __init__(self, vehicle_id, model, daily_rate):
        self.vehicle_id = vehicle_id
        self.model = model
        self.set_daily_rate(daily_rate)

    @abstractmethod
    def calculate_rental_cost(self, days):
        pass

    # Getter
    def get_daily_rate(self):
        return self.__daily_rate

    # Setter with validation
    def set_daily_rate(self, daily_rate):
        if daily_rate <= 0:
            raise ValueError("Daily rate must be greater than zero.")

        self.__daily_rate = float(daily_rate)

    # Operator overloading
    def __lt__(self, other):
        if not isinstance(other, Vehicle):
            return NotImplemented

        return self.__daily_rate < other.__daily_rate


# Task 3: Passenger Car

class PassengerCar(Vehicle):

    def __init__(self, vehicle_id, model, daily_rate, num_seats):
        super().__init__(vehicle_id, model, daily_rate)

        if not isinstance(num_seats, int) or isinstance(num_seats, bool) or num_seats <= 0:
            raise ValueError("Seats must be a positive integer.")

        self.num_seats = num_seats

    # Task 4: Method overriding
    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")

        return (self.get_daily_rate() * days) + (15.0 * self.num_seats)

    # String operator overloading
    def __str__(self):
        return (
            f"Passenger Car | ID: {self.vehicle_id} | "
            f"Model: {self.model} | Seats: {self.num_seats} | "
            f"Rate: ${self.get_daily_rate():.2f}"
        )


# Task 3: Cargo Truck

class CargoTruck(Vehicle):

    def __init__(self, vehicle_id, model, daily_rate, cargo_capacity_tons):
        super().__init__(vehicle_id, model, daily_rate)

        if cargo_capacity_tons <= 0:
            raise ValueError("Cargo capacity must be greater than zero.")

        self.cargo_capacity_tons = float(cargo_capacity_tons)

    # Task 4: Method overriding
    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")

        return (
            self.get_daily_rate() * days
            + 50.0 * self.cargo_capacity_tons
        )

    # String operator overloading
    def __str__(self):
        return (
            f"Cargo Truck | ID: {self.vehicle_id} | "
            f"Model: {self.model} | "
            f"Capacity: {self.cargo_capacity_tons:.1f} tons | "
            f"Rate: ${self.get_daily_rate():.2f}"
        )


# Task 4: Polymorphic Fleet Processing

def generate_fleet_manifest(fleet_list, days):

    if days <= 0:
        raise ValueError("Rental days must be greater than zero.")

    total_revenue = 0.0

    print("\n========== LOGITRANS FLEET MANIFEST ==========")
    print(f"Rental Duration: {days} days")
    print("---------------------------------------------")

    for vehicle in fleet_list:

        cost = vehicle.calculate_rental_cost(days)

        print(str(vehicle))
        print(f"Rental Cost: ${cost:.2f}")
        print("---------------------------------------------")

        total_revenue += cost

    print(f"Total Fleet Revenue: ${total_revenue:.2f}")
    print("=============================================")


# Main Program

if __name__ == "__main__":

    car1 = PassengerCar("PC101", "Toyota Corolla", 50, 5)
    car2 = PassengerCar("PC102", "Honda Civic", 60, 4)

    truck1 = CargoTruck("CT201", "Volvo FH", 120, 10)
    truck2 = CargoTruck("CT202", "MAN TGX", 150, 15)

    fleet = [car1, car2, truck1, truck2]

    # Generate fleet manifest
    generate_fleet_manifest(fleet, 3)

    # Demonstrate encapsulation
    print("\n--- Encapsulation Test ---")

    car1.set_daily_rate(55)
    print("Updated Rate:", car1.get_daily_rate())

    # Demonstrate operator overloading
    print("\n--- Vehicle Sorting ---")

    for vehicle in sorted(fleet):
        print(vehicle.model, vehicle.get_daily_rate())

    # Demonstrate exception handling
    print("\n--- Validation Test ---")

    try:
        car1.set_daily_rate(-10)
    except ValueError as error:
        print(error)
