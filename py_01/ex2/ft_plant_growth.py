class Plant:
    def show(self):
        print(f"{self.name}: {self.height}cm, {self.days} days old")
    def grow(self):
        self.height = self.height + 0.8
    def age(self):
        self.days = self.days + 1

if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.height = 30
    rose.days = 30

    print("=== Garden Plant Growth ===")
    rose.show()
    age = 0

    for i in range (1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
        age = age + 0.8

    print(f"Growth this week: {round(age, 1)}cm")