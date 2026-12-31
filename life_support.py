# Outpost 9: life support rules
OXYGEN_PER_PERSON_HOUR = 0.035   # kg


def hours_left(oxygen_kg, crew=4, *leaks):
    """Hours of air left. Each extra argument is a leak in kg per hour."""
    use = crew * OXYGEN_PER_PERSON_HOUR + sum(leaks)
    return oxygen_kg / use


def status(percent):
    """Turn an oxygen percentage into a word the crew can act on."""
    if percent < 16:
        return "EVACUATE"
    if percent < 19:
        return "WARNING"
    return "OK"


def parse_reading(text, default=None):
    """Turn sensor text into a number, or give back the default."""
    try:
        return float(text)
    except ValueError:
        return default


if __name__ == "__main__":
    print(f"Normal: {hours_left(14):.0f} hours")
    print(f"With two leaks: {hours_left(14, 4, 0.05, 0.02):.0f} hours")
    for raw in ["20.9", "17.5", "12", "ERR"]:
        value = parse_reading(raw)
        print(raw, "->", "sensor fault" if value is None else status(value))