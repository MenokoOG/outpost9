"""Type an order, and the station obeys."""
from pathlib import Path

from .errors import SensorFault
from .life_support import status
from .machines import Drone, Fleet, Rover
from .storage import load_sectors, oxygen_of

LOG = Path("logs") / "orders.txt"


def make_logger(path):
    """Return a function that numbers and saves each order."""
    path.parent.mkdir(exist_ok=True)
    path.write_text("", encoding="utf-8")
    count = 0

    def log(order):
        nonlocal count
        count += 1
        with path.open("a", encoding="utf-8") as f:
            f.write(f"{count}: {order}\n")

    return log


def scan(place):
    """Report one sector, or explain why that isn't possible."""
    for row in load_sectors():
        if row["sector"] == place:
            try:
                return f"{place}: {status(oxygen_of(row))}"
            except SensorFault as fault:
                return f"sensor fault, {fault}"
    else:
        return f"there is no {place}"


def obey(order, fleet):
    match order.lower().split():
        case ["scan", place]:
            return scan(place)
        case ["work"]:
            return "\n".join(fleet.shift())
        case ["cold", limit] if limit.lstrip("-").isdigit():
            rows = load_sectors()
            return ", ".join(r["sector"] for r in rows if float(r["temp_c"]) < int(limit)) or "none"
        case ["quit" | "exit"]:
            return None
        case _:
            return "try: scan <sector>, work, cold <degrees>, quit"


def main():
    fleet = Fleet(Rover("Pebble"), Drone("Kestrel"))
    log = make_logger(LOG)
    while (order := input("> ")) and (answer := obey(order, fleet)) is not None:
        log(order)
        print(answer)
    print("Orders saved to", LOG.as_posix())


if __name__ == "__main__":
    main()