
import time
import multiprocessing

print("Hello Multi-Processing-Shared-Data-Array/Value")

def calculateSquareNumbers(numbers, square_result, total_square_value):
    print("\nInside square numbers functions")
    total_square_value.value = 100
    for eachNumberIndex, eachNumber in enumerate(numbers):
        square_result[eachNumberIndex] = eachNumber*eachNumber

numbers = [2,4]
square_result = multiprocessing.Array('i', 2)
total_square_value = multiprocessing.Value('i', 1)
t1 = multiprocessing.Process(target=calculateSquareNumbers, args=(numbers,square_result,total_square_value))
t1.start()
t1.join()
print("\nMain-Program-Square-Result:",square_result[:])
print("\nMain-Program-Total-Square-Value:",total_square_value.value)

