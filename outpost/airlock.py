"""An airlock that refuses unsafe doors and always seals itself."""
from .errors import AirlockError


class Airlock:
    def __init__(self, pressure=101):
        self.pressure = pressure
        self.sealed = True

    def open_outer(self):
        if self.pressure > 5:
            raise AirlockError(f"outer door locked at {self.pressure} kPa")
        self.sealed = False

    def spacewalk(self, job):
        """Run a job outside, then seal the door no matter what happened."""
        self.pressure = 0
        self.open_outer()
        try:
            result = job()
        except TimeoutError as cause:
            raise AirlockError("spacewalk ran out of time") from cause
        else:
            return result
        finally:
            self.sealed = True
            self.pressure = 101


if __name__ == "__main__":
    lock = Airlock()
    try:
        lock.open_outer()
    except AirlockError as error:
        print("Refused:", error)

    print("Result:", lock.spacewalk(lambda: "antenna fixed"))

    def lost():
        raise TimeoutError("tether alarm")

    try:
        lock.spacewalk(lost)
    except AirlockError as error:
        print("Aborted:", error, "| cause:", error.__cause__)
    print("Sealed:", lock.sealed)