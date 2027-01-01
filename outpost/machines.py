"""Every machine at Outpost 9."""


class Machine:
    """Anything with a battery and a name."""

    built = 0

    def __init__(self, name, battery=100):
        if not 0 <= battery <= 100:
            raise ValueError("battery must be 0 to 100")
        self.name = name
        self._battery = battery
        Machine.built += 1

    def use(self, amount):
        """Spend power. Return False if there isn't enough."""
        if amount > self._battery:
            return False
        self._battery -= amount
        return True

    def work(self):
        return f"{self.name} hums quietly"

    def __str__(self):
        return f"{type(self).__name__} {self.name} [{self._battery}%]"


class SolarMixin:
    """Adds sunlight charging to any machine."""

    def charge(self, sun_hours):
        self._battery = min(100, self._battery + sun_hours * 8)


class Rover(SolarMixin, Machine):
    def __init__(self, name, battery=100):
        super().__init__(name, battery)
        self.samples = []            # each rover needs its own list

    def work(self):
        if not self.use(15):
            return f"{self.name} is too low on power"
        self.samples.append(f"rock-{len(self.samples) + 1}")
        return f"{self.name} dug up {self.samples[-1]}"


class Drone(Machine):
    def work(self):
        if not self.use(30):
            return f"{self.name} stays on the pad"
        return f"{self.name} mapped the crater"


class Fleet:
    """Composition: a fleet has machines."""

    def __init__(self, *machines):
        self.machines = list(machines)

    def shift(self):
        return [machine.work() for machine in self.machines]


if __name__ == "__main__":
    fleet = Fleet(Rover("Pebble", 40), Drone("Kestrel", 50), Machine("Pump"))
    for n in (1, 2):
        print(f"shift {n}:", *fleet.shift(), sep="\n  ")
    fleet.machines[0].charge(sun_hours=6)
    for machine in fleet.machines:
        print(machine)
    print("Machines built:", Machine.built)
    print("MRO:", [c.__name__ for c in Rover.__mro__])