class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days} days old")

    def grow(self) -> None:
        self.height = self.height + 0.8

    def age(self) -> None:
        self.days = self.days + 1


def main() -> None:
    rose = Plant("Rose", 25, 30)

    print("=== Garden Plant Growth ===")
    rose.show()
    growth = 0

    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
        growth = growth + 0.8

    print(f"Growth this week: {round(growth, 1)}cm")


if __name__ == "__main__":
    main()
