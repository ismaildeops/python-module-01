class Plant:
    def __init__(self,name,height,age1):
        self.name = name
        if(height < 0):
            print(f"{name}: Error, height can't be negative")
            self._height = 0
        else:
            self._height = height
        if age1 < 0:
            print(f"{name}: Error, age can't be negative")
            self._age1 = 0
        else:
            self._age1 = age1
    def show(self):
        print(f"{self.name}: {round(self._height + 0.0,1)}cm, {self._age1} days old")
    def grow(self):
        self._height += 0.8
    def age(self):
        self.show()
        for i in range(1,8):
            self._age1 += 1
            print(f"=== Day {i} ===")
            self.grow()
            self.show()
    def set_height(self, new_height):
        if (new_height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {round(new_height,1)}cm")
    def set_age(self, new_age):
        if (new_age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age1 = new_age
            print(f"Age updated: {new_age} days")
    def get_height(self):
        return self._height
    def get_age(self):
        return self._age1

print("=== Garden Security System ===")
Plants = [Plant("Rose", 15.0, 10)]
for plan in Plants:
    print("Plant created: ", end="")
    plan.show()
    plan.set_height(25)
    plan.set_age(30)
    plan.set_height(-2)
    plan.set_age(-3)
    print("Current state: ", end="")
    plan.show()