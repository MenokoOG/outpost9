# Outpost 9: first boot
STATION = "Outpost 9"
SOL_MINUTES = 24 * 60 + 40  # a Mars day (a sol) is about 40 minutes longer than ours

name = input("Engineer, what's your name? ")
sols = int(input("How many sols is your mission? "))

total_minutes = sols * SOL_MINUTES
earth_days = total_minutes // (24 * 60)
extra_minutes = total_minutes % (24 * 60)

print()
print("=" * 34)
print("Welcome to " + STATION + ", " + name + ".")
print("Mission length:", sols, "sols")
print("On Earth that's", earth_days, "days and", extra_minutes, "minutes.")
print("=" * 34)