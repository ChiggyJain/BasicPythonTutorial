
print("Hello Multiple-Inheritances")

class Father:
    def gardening(self):
        print("Father loves gardening work")
class Mother:
    def cooking(self):
        print("Mother loves cooking work")

class Child(Father, Mother):
    def sports(self):
        print("Child loves sports")

c = Child()
c.gardening()
c.cooking()
c.sports()
