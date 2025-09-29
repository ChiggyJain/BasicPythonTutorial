
import time
import multiprocessing

print("Hello Multi-Processing")

square_result = []
cube_result = []

def calculateSquareNumbers(numbers):
    print("\nInside square numbers functions")
    global square_result
    for eachNumber in numbers:
        time.sleep(0.2)
        print("\nSquare of ",eachNumber,"is:", eachNumber*eachNumber)
        square_result.append(eachNumber*eachNumber)
    print("With in process square_result:", square_result)

def calculateCubeNumbers(numbers):
    print("\nInside cube numbers functions")
    global cube_result
    for eachNumber in numbers:
        time.sleep(0.2)
        print("\nCube of ", eachNumber, "is:", eachNumber * eachNumber * eachNumber)
        cube_result.append(eachNumber*eachNumber*eachNumber)
    print("\nWith in process cube_result:", cube_result)

numbers = range(1, 5)
start = time.time()
t1 = multiprocessing.Process(target=calculateSquareNumbers, args=(numbers,))
t2 = multiprocessing.Process(target=calculateCubeNumbers, args=(numbers,))
t1.start()
t2.start()
t1.join()
t2.join()
end = time.time()
print("\nTotal Time:",str((end-start)*1000))
print("\nMain-Program-Square-Result:",square_result)
print("\nMain-Program-Cube-Result:",cube_result)


