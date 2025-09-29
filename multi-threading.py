import time
import threading

print("Hello Multi-Threading")

def calculateSquareNumbers(numbers):
    print("Inside square numbers functions")
    result=[]
    for eachNumber in numbers:
        time.sleep(0.2)
        print("Square of ",eachNumber,"is:", eachNumber*eachNumber)
        result.append(eachNumber*eachNumber)
    return result

def calculateCubeNumbers(numbers):
    print("Inside cube numbers functions")
    result=[]
    for eachNumber in numbers:
        time.sleep(0.2)
        print("Cube of ", eachNumber, "is:", eachNumber * eachNumber * eachNumber)
        result.append(eachNumber*eachNumber*eachNumber)
    return result

numbers = range(1, 5)
start = time.time()
t1 = threading.Thread(target=calculateSquareNumbers, args=(numbers,))
t2 = threading.Thread(target=calculateCubeNumbers, args=(numbers,))
t1.start()
t2.start()
t1.join()
t2.join()
end = time.time()
print("Total Time:",str((end-start)*1000))

