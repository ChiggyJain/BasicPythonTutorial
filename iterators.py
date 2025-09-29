
print("Hello Iterators")

class RemoteControl:
    def __init__(self):
        self.index = -1
        self.chanels = ["Zee", "HBO", "Hotstar"]
    def __iter__(self):
        return self
    def __next__(self):
        self.index+=1
        if self.index == len(self.chanels):
            raise StopIteration
        return self.chanels[self.index]

r = RemoteControl()
itr=iter(r)
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))