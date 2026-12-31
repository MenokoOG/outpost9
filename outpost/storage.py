"""Read the station's data files."""
import csv

from .errors import SensorFault


def load_sectors(path="data/sensors.csv"):
    """Return one dictionary per sector, exactly as it is in the file."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def oxygen_of(row):
    """Oxygen as a number, or a SensorFault that names the sector."""
    try:
        return float(row["oxygen"])
    except ValueError as cause:
        raise SensorFault(row["sector"], row["oxygen"]) from cause