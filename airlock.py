# Outpost 9: airlock control
TARGET = 101   # kPa, normal pressure inside
PUMP_RATE = 23

pressure = 0
cycle = 0

while pressure < TARGET:
    cycle += 1
    pressure += PUMP_RATE
    if pressure > TARGET:
        pressure = TARGET      # never over-fill

    if pressure < 40:
        light = "RED"
    elif pressure < TARGET:
        light = "AMBER"
    else:
        light = "GREEN"

    bar = "#" * (pressure // 10)
    print(f"cycle {cycle}: {pressure:3} kPa {light:5} {bar}")

for n in range(3, 0, -1):
    print(n, end="... ")
print("door open. Welcome inside.")