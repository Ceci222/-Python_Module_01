#!/usr/bin/env python3

class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls_count: int = 0
            self._age_calls_count: int = 0
            self._show_calls_count: int = 0

        def show_stats(self) -> None:
            print(f"Stats: {self._grow_calls_count} grow, {self._age_calls_count} age, "
                  f"{self._show_calls_count} show")

        def increment_grow(self) -> None:
            self._grow_calls_count += 1
        
        def increment_age(self) -> None:
            self._age_calls_count += 1
        
        def increment_show(self) -> None:
            self._show_calls_count += 1

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.days = days
        self.stats = Plant.Stats()

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    @staticmethod
    def is_year(days: int) -> bool:
        if (days <= 365):
            return (False)
        else:
            return (True)

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days} days old")
        self.stats.increment_show()

    def age(self) -> None:
        self.days = self.days + 1
        self.stats.increment_age()

    def grow(self) -> None:
        self.height = self.height + 0.8
        self.stats.increment_grow()


class Flower(Plant):
    def __init__(self, name: str, height: float, days: int,
                 color: str) -> None:
        super().__init__(name, height, days)  # initialize plant
        self.color = color
        self.bloomed = False
        # not data that the user provides but a default setting, not a param
    
    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if (self.bloomed):
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def grow(self) -> None:
        self.height += 8  # can't call super here or it will grow twice
        self.stats.increment_grow()


class Seed(Flower):
    def __init__(self, name: str, height: float, days: int,
                 color: str) -> None:
        super().__init__(name, height, days, color)
        self.num_of_seeds = 0

    def bloom(self, num_of_seeds: int) -> None:
        self.bloomed = True
        self.num_of_seeds += num_of_seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.num_of_seeds}")
    
    def grow(self) -> None:
        self.height += 30
        self.stats.increment_grow()

    def age(self) -> None:
        self.days += 20
        self.stats.increment_age()

class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count = 0
    
        def show_stats(self) -> None:
            print(f"Stats: {self._grow_calls_count} grow, {self._age_calls_count} age, "
                f"{self._show_calls_count} show")
            print(f" {self._shade_count} shade")

        def increment_shade(self) -> None:
            self._shade_count += 1

    def __init__(self, name: str, height: float, days: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, days)  # tree already inherits from plant stats
        self.stats = Tree.Stats()  # to use this stats and not the one from Plant
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.height:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide.")
        self.stats.increment_shade()


def display_stats(plant: Plant) -> None:
    plant.stats.show_stats()  # minus for class instance mayus for @classmethod


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_year(400)}")
    print()
    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    rose.bloom()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print()
    print("=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    print("[statistics for Oak]")
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_stats(oak)
    print()
    
    print("=== Seed")
    sunflower = Seed("sunflower", 80, 45, "yellow")
    sunflower.show()
    sunflower.bloom(42)
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_stats(sunflower)
    print()
    print("=== Anonymous")
    anon = Plant.create_anonymous()
    anon.show()
    print("[statistics for Unknown plant]")
    display_stats(anon)


if __name__ == "__main__":
    main()
