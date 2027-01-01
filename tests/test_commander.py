"""The commander, tested with a fake planet."""
import unittest
from unittest.mock import Mock, patch

from outpost.commander import obey

FAKE_SECTORS = [
    {"sector": "dome", "oxygen": "21", "temp_c": "20"},
    {"sector": "cave", "oxygen": "12", "temp_c": "-40"},
    {"sector": "mast", "oxygen": "???", "temp_c": "-60"},
]


class TestObey(unittest.TestCase):
    def setUp(self):
        self.fleet = Mock()
        swap = patch("outpost.commander.load_sectors", return_value=FAKE_SECTORS)
        self.load = swap.start()
        self.addCleanup(swap.stop)

    def test_scan_answers(self):
        cases = {
            "scan dome": "dome: OK",
            "SCAN CAVE": "cave: EVACUATE",
            "scan moon": "there is no moon",
        }
        for order, expected in cases.items():
            with self.subTest(order=order):
                self.assertEqual(obey(order, self.fleet), expected)

    def test_a_broken_sensor_is_reported_not_raised(self):
        self.assertIn("sensor fault", obey("scan mast", self.fleet))

    def test_cold_lists_only_colder_sectors(self):
        self.assertEqual(obey("cold -30", self.fleet), "cave, mast")

    def test_work_uses_the_fleet_once_and_no_sensors(self):
        self.fleet.shift.return_value = ["dug", "flew"]

        answer = obey("work", self.fleet)

        self.assertEqual(answer, "dug\nflew")
        self.fleet.shift.assert_called_once_with()
        self.load.assert_not_called()

    @unittest.skip("voice orders arrive in version 2")
    def test_voice(self):
        self.fail("not built yet")