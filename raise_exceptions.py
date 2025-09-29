
print("Hello raise-exceptions")

class CJCustomException(Exception):
    def __init__(self, m):
        self.msg = m
    def printExceptionMsg(self):
        print("Exception occured and handled by CJCustomException:", self.msg)

try:
    x = 1/0
except Exception as e:
    print("Exception Type:", type(e).__name__)

try:
    raise CJCustomException("M")
except CJCustomException as e:
    e.printExceptionMsg()

try:
    x = 1
    print("Before X:",x)
    y = 1/0
except Exception as e:
    print("Exception Type:", type(e).__name__)
finally:
    x = 0
    print("After X:",x)

