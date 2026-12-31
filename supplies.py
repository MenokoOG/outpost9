# Outpost 9: supply check
supplies = {
    "oxygen": {"amount": 420, "daily_use": 3.4, "unit": "kg"},
    "water": {"amount": 900, "daily_use": 11.0, "unit": "L"},
    "food": {"amount": 310, "daily_use": 7.2, "unit": "kg"},
}
crew = ["Amara", "Teo", "Lin", "Sol"]
grid = [["O2", "H2O", "--"],
        ["FOOD", "--", "O2"]]          # what's stored in each bay

print(f"Crew of {len(crew)}: {', '.join(crew)}")
print(f"{'item':<8}{'amount':>8}{'sols left':>11}")

shortest = None
for item, info in supplies.items():
    sols_left = info["amount"] / info["daily_use"]
    print(f"{item:<8}{info['amount']:>6}{info['unit']:>2}{sols_left:>11.1f}")
    if shortest is None or sols_left < shortest[1]:
        shortest = (item, sols_left)

print(f"First to run out: {shortest[0]}, in {shortest[1]:.0f} sols")

for r, row in enumerate(grid):
    for c, box in enumerate(row):
        if box == "O2":
            print(f"Oxygen in row {r}, bay {c}")