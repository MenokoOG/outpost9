"""Every error the station can raise on purpose."""


class OutpostError(Exception):
    """Base class, so callers can catch all station errors at once."""


class SensorFault(OutpostError):
    """A sensor sent something that isn't a reading."""

    def __init__(self, sector, raw):
        super().__init__(f"{sector}: unreadable value {raw!r}")
        self.sector = sector


class AirlockError(OutpostError):
    """The airlock refused an unsafe action."""