class Plant:
    def __init__(self,name,height,age1):
        self.name = name
        self.height = height
        self.age1 = age1
    def show(self):
        print(f"{self.name}: {round(self.height,1)}cm, {self.age1} days old")
    def grow(self):
        self.height += 0.8
    def age(self):
        self.show()
        for i in range(1,8):
            self.age1 += 1
            print(f"=== Day {i} ===")
            self.grow()
            self.show()
print("=== Garden Plant Growth ===")
rose = Plant("Rose", 25.0, 30)
before = rose.height
rose.age()
after = rose.height
res = after - before
print(f"Growth this week: {round(res,1)}cm")