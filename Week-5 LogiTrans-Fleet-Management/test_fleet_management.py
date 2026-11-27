
import unittest

from fleet_management import (
    Vehicle,
    PassengerCar,
    CargoTruck,
    generate_fleet_manifest
)

from io import StringIO
from contextlib import redirect_stdout


class TestFleetManagement(unittest.TestCase):

    def setUp(self):
        self.car = PassengerCar(
            "PC101", "Toyota Corolla", 50.0, 5
        )

        self.truck = CargoTruck(
            "CT201", "Volvo FH", 120.0, 10.0
        )

    # TC01: Passenger car creation
    def test_passenger_car_creation(self):
        self.assertEqual(self.car.vehicle_id, "PC101")
        self.assertEqual(self.car.num_seats, 5)

    # TC02: Cargo truck creation
    def test_cargo_truck_creation(self):
        self.assertEqual(self.truck.model, "Volvo FH")
        self.assertEqual(self.truck.cargo_capacity_tons, 10.0)

    # TC03: Abstract class restriction
    def test_abstract_vehicle(self):
        with self.assertRaises(TypeError):
            Vehicle("V001", "Generic", 100)

    # TC04: Getter method
    def test_get_daily_rate(self):
        self.assertEqual(self.car.get_daily_rate(), 50.0)

    # TC05: Valid setter
    def test_set_daily_rate(self):
        self.car.set_daily_rate(55.0)
        self.assertEqual(self.car.get_daily_rate(), 55.0)

    # TC06: Invalid daily rate
    def test_invalid_daily_rate(self):
        with self.assertRaises(ValueError):
            self.car.set_daily_rate(0)

    # TC07: Passenger car rental calculation
    def test_car_rental_cost(self):
        self.assertEqual(
            self.car.calculate_rental_cost(3), 225.0
        )

    # TC08: Cargo truck rental calculation
    def test_truck_rental_cost(self):
        self.assertEqual(
            self.truck.calculate_rental_cost(3), 860.0
        )

    # TC09: Invalid rental duration
    def test_invalid_rental_days(self):
        with self.assertRaises(ValueError):
            self.car.calculate_rental_cost(0)

    # TC10: Vehicle comparison
    def test_vehicle_comparison(self):
        self.assertTrue(self.car < self.truck)

    # TC11: Vehicle sorting
    def test_vehicle_sorting(self):
        fleet = [self.truck, self.car]
        result = sorted(fleet)

        self.assertEqual(result, [self.car, self.truck])

    # TC12: Polymorphic fleet manifest
    def test_fleet_manifest(self):
        fleet = [self.car, self.truck]
        output = StringIO()

        with redirect_stdout(output):
            generate_fleet_manifest(fleet, 3)

        result = output.getvalue()

        self.assertIn("Toyota Corolla", result)
        self.assertIn("Volvo FH", result)
        self.assertIn("Total Fleet Revenue: $1085.00", result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
