"""Start the station: python -m outpost"""
from . import VERSION
from .life_support import status
from .storage import load_sectors

print(f"Outpost 9 software {VERSION}")
for row in load_sectors():
    try:
        word = status(float(row["oxygen"]))
    except ValueError:
        word = "SENSOR FAULT"
    print(f"{row['sector']:<11}{word}")