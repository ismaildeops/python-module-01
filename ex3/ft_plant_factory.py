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
print("=== Plant Factory Output ===")
Plants = [Plant("Rose",25.0,30),Plant("Oak",200.0,365),Plant("Cactus",5.0,90),Plant("Sunflower",80.0,45),Plant("Fern",15.0,120)]
for plan in Plants:
    print("Created: ", end="")
    plan.show()