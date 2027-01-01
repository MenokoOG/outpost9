"""These tests were green before the refactor and must stay green after it."""
import unittest

from outpost.signals import crack, shift, valid_call_sign


class TestSignals(unittest.TestCase):
    def test_shift_and_back_gives_the_same_text(self):
        message = "Storm at Dome 9!"

        round_trip = shift(shift(message, 5), -5)

        self.assertEqual(round_trip, message)

    def test_shift_wraps_past_z(self):
        self.assertEqual(shift("xyz", 3), "abc")

    def test_crack_finds_the_message(self):
        secret = shift("rover is home", 11)

        amount, message = crack(secret, "rover")

        self.assertEqual((amount, message), (15, "rover is home"))

    def test_crack_gives_none_when_nothing_fits(self):
        self.assertIsNone(crack("abc", "rover"))

    def test_call_signs(self):
        self.assertTrue(valid_call_sign("RV-07"))
        self.assertFalse(valid_call_sign("rv-07"))