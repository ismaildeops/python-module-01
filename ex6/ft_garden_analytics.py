class Plant:
    class Stats():
        def __init__(self):
            self._grow = 0
            self._age = 0
            self._show = 0
    def __init__(self,name,height,age1):
        self._Stats = Plant.Stats()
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
        self._age1 += 1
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
    @staticmethod #It tells Python "don't send self to this method"
    def check_age(age2):
        return age2 > 365
    def unknown(cls):
    @classmethod
        return cls("Unknown plant",0.0,0)

class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False
    def bloom(self):
        self._bloomed = True
    def show(self):
        super().show()
        print(f"Color: {self._color}")
        if(self._bloomed == True):
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")
class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
    def produce_shade(self):
        print(f"Tree {self.name} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide.")
    def show(self):
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

class Vegetable(Plant):
    def __init__(self,name, height, age,Harvest_season):
        super().__init__(name, height, age)
        self._Harvest_season = Harvest_season
        self._nutritional_value = 0
    def grow(self):
        self._height += 2.1
    def age(self):
        super().age() 
        self._nutritional_value += 1
    def show(self):
        super().show()
        print(f"Harvest season: {self._Harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")
