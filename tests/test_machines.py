"""Prove the machines behave, including when things go wrong."""
import unittest

from outpost.airlock import Airlock
from outpost.errors import AirlockError
from outpost.machines import Drone, Fleet, Machine, Rover


class TestMachines(unittest.TestCase):
    def test_rover_work_costs_power(self):
        rover = Rover("Pebble", battery=20)
        self.assertIn("rock-1", rover.work())
        self.assertIn("too low", rover.work())

    def test_rovers_do_not_share_samples(self):
        first, second = Rover("A"), Rover("B")
        first.work()
        self.assertEqual(second.samples, [])

    def test_bad_battery_is_refused(self):
        with self.assertRaises(ValueError):
            Machine("Pump", battery=150)

    def test_fleet_runs_every_machine(self):
        self.assertEqual(len(Fleet(Rover("A"), Drone("B")).shift()), 2)


class TestAirlock(unittest.TestCase):
    def test_outer_door_stays_shut_under_pressure(self):
        with self.assertRaises(AirlockError):
            Airlock(pressure=101).open_outer()

    def test_door_seals_even_after_a_failure(self):
        lock = Airlock()

        def lost():
            raise TimeoutError

        with self.assertRaises(AirlockError):
            lock.spacewalk(lost)
        self.assertTrue(lock.sealed)


if __name__ == "__main__":
    unittest.main()