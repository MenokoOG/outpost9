"""Life support rules: how long the air lasts, and how worried to be."""

OXYGEN_PER_PERSON_HOUR = 0.035  # kg


def hours_left(oxygen_kg, crew=4, *leaks):
    """Hours of air left. Each extra argument is a leak in kg per hour."""
    return oxygen_kg / (crew * OXYGEN_PER_PERSON_HOUR + sum(leaks))


def status(percent):
    """Turn an oxygen percentage into a word the crew can act on."""
    if percent < 16:
        return "EVACUATE"
    if percent < 19:
        return "WARNING"
    return "OK"