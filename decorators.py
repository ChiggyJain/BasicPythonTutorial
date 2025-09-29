import time

print("Hello Decorators")

def calculateFunctionExecutionTime(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(func.__name__+" took "+str((end+start)*1000)+" mil sec")
        return result
    return wrapper


@calculateFunctionExecutionTime
def calculateSquareNumbers(numbers):
    result=[]
    for eachNumber in numbers:
        result.append(eachNumber*eachNumber)
    return result

@calculateFunctionExecutionTime
def calculateCubeNumbers(numbers):
    result=[]
    for eachNumber in numbers:
        result.append(eachNumber*eachNumber*eachNumber)
    return result

numbers = range(1, 5)
squareNumbers = calculateSquareNumbers(numbers)
cubeNumbers = calculateCubeNumbers(numbers)
print("Square Numbers:",squareNumbers)
print("Cube Numbers:",cubeNumbers)