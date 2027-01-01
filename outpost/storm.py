"""Storm alarm, grown one failing test at a time."""

STORM_WIND = 90  # km/h


class StormAlarm:
    """One strong gust is a watch. Two in a row are a storm."""

    def __init__(self):
        self._strong_in_a_row = 0

    def update(self, wind_kmh):
        if wind_kmh < STORM_WIND:
            self._strong_in_a_row = 0
            return "calm"
        self._strong_in_a_row += 1
        return "storm" if self._strong_in_a_row >= 2 else "watch"