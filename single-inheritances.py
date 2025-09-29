
print("Hello Single-Inheritances")

class Vehicle:
    def generalUsage(self):
        print("General use: transportation")

class Car(Vehicle):
    def specifiUsage(self):
        self.generalUsage()
        print("Specific usage: work|vacation|trip")

c = Car()
c.generalUsage()