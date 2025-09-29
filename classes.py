
print("Hello classes")

class Human:
     def __init__(self, n,o):
         self.name = n
         self.occupation = o
     def printHumanName(self):
         print("Human-Name:",self.name)


ob1=Human("Chirag", "Ultra-Runner")
ob1.printHumanName()

