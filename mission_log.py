# Outpost 9: read the sensors, write the black box
import csv
import math

from life_support import parse_reading, status

alerts = []
temps = []

with open("data/sensors.csv", newline="", encoding="utf-8") as f:
    rows = csv.reader(f)
    next(rows)                       # skip the header
    for sector, oxygen, temp, _pressure in rows:
        temps.append(float(temp))
        level = parse_reading(oxygen)
        word = "SENSOR FAULT" if level is None else status(level)
        print(f"{sector:<11}{oxygen:>6}  {word}")
        if word != "OK":
            alerts.append(f"{sector}: {word}")

with open("blackbox.txt", "w", encoding="utf-8") as log:
    log.write(f"{len(alerts)} alerts\n")
    for alert in alerts:
        log.write(alert + "\n")

average = sum(temps) / len(temps)
print(f"Average {average:.2f} C, rounded down {math.floor(average)}")
print(open("blackbox.txt", encoding="utf-8").read())