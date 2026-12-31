"""Read the station's data files."""
import csv


def load_sectors(path="data/sensors.csv"):
    """Return one dictionary per sector, exactly as it is in the file."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))