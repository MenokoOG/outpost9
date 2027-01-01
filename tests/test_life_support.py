"""How the oxygen rules behave, written so the crew could read it."""
import unittest

from outpost.life_support import hours_left, status


class TestStatus(unittest.TestCase):
    def test_edges_of_each_band(self):
        self.assertEqual(status(15.9), "EVACUATE")
        self.assertEqual(status(16), "WARNING")
        self.assertEqual(status(18.9), "WARNING")
        self.assertEqual(status(19), "OK")


class TestHoursLeft(unittest.TestCase):
    def setUp(self):
        self.tank_kg = 14

    def test_a_full_tank_lasts_four_people_100_hours(self):
        self.assertAlmostEqual(hours_left(self.tank_kg), 100)

    def test_a_leak_shortens_the_time(self):
        self.assertLess(hours_left(self.tank_kg, 4, 0.05), hours_left(self.tank_kg))

    def test_fewer_people_last_longer(self):
        self.assertGreater(hours_left(self.tank_kg, crew=2), hours_left(self.tank_kg, crew=4))

    def test_an_empty_tank_means_zero(self):
        self.assertEqual(hours_left(0), 0)

    def test_empty_station_is_an_error(self):
        with self.assertRaises(ZeroDivisionError):
            hours_left(self.tank_kg, crew=0)