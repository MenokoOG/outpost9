"""Small tools for watching the station: count, retry, and quiet zones."""
from contextlib import contextmanager
from functools import wraps


def counted(func):
    """Remember how many times a function ran."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def retry(times, on=Exception):
    """Try again when a flaky part fails. The last failure is passed on."""

    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except on:
                    if attempt == times:
                        raise

        return wrapper

    return decorate


@contextmanager
def low_power(machine, floor=20):
    """Warn if the work inside drains a machine below the floor."""
    before = machine._battery
    try:
        yield machine
    finally:
        after = machine._battery
        print(f"{machine.name}: {before}% -> {after}%", "LOW" if after < floor else "fine")


if __name__ == "__main__":
    from .machines import Drone

    answers = iter([TimeoutError(), TimeoutError(), "signal locked"])

    @retry(3, on=TimeoutError)
    @counted
    def call_earth():
        answer = next(answers)
        if isinstance(answer, Exception):
            raise answer
        return answer

    print(call_earth(), "after", call_earth.__wrapped__.calls, "tries")
    with low_power(Drone("Kestrel", 40)) as drone:
        print(drone.work())