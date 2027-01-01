"""Written before outpost/storm.py existed."""
import unittest

from outpost.storm import StormAlarm


class TestStormAlarm(unittest.TestCase):
    def test_calm_wind_stays_calm(self):
        self.assertEqual(StormAlarm().update(10), "calm")

    def test_one_gust_is_not_a_storm(self):
        alarm = StormAlarm()
        alarm.update(20)
        self.assertEqual(alarm.update(95), "watch")

    def test_two_strong_readings_in_a_row_are_a_storm(self):
        # Given a first strong reading
        alarm = StormAlarm()
        alarm.update(95)
        # When a second one arrives
        answer = alarm.update(97)
        # Then the alarm sounds
        self.assertEqual(answer, "storm")

    def test_the_alarm_clears_after_the_wind_drops(self):
        alarm = StormAlarm()
        for wind in (95, 97):
            alarm.update(wind)
        self.assertEqual(alarm.update(30), "calm")