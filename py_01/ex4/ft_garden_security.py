class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self._height = 0.0
        self._age = 0

        self.set_height(height)
        self.set_age(age)

    def set_height(self, height: float) -> bool:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative\n"
                  "Height update rejected")
            return (False)
        else:
            self._height = height
            return (True)

    def set_age(self, age: int) -> bool:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative\n"
                  "Age update rejected")
            return (False)
        else:
            self._age = age
            return (True)

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age)

    def show(self) -> None:
        print(f"Plant created: {self.name}: {self._height}cm,"
              f" {self._age} days old")

    def current(self) -> None:
        print(f"Current state: {self.name}: {self._height}cm,"
              f" {self._age} days old")


def main() -> None:
    print("=== Garden Security System ===")
    new_plant = Plant("Rose", 15.0, 10)
    new_plant.show()
    print()
    if new_plant.set_height(25.0):
        print(f"Height updated: {int(new_plant.get_height())}cm")
    if new_plant.set_age(30):
        print(f"Age updated: {int(new_plant.get_age())} days")
    print()
    new_plant.set_height(-5)
    new_plant.set_age(-3)
    print()
    new_plant.current()


if __name__ == "__main__":
    main()
