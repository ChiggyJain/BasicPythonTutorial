

import time
import multiprocessing

print("Hello Multi-Processing-Shared-Data-Queue")

def calculateSquareNumbers(numbers, q):
    print("\nInside square numbers functions")
    for eachNumberIndex, eachNumber in enumerate(numbers):
        q.put(eachNumber*eachNumber)

numbers = [2,4]
q  = multiprocessing.Queue()
t1 = multiprocessing.Process(target=calculateSquareNumbers, args=(numbers,q))
t1.start()
t1.join()
while q.empty() is False:
    print("\nMain-Program-Each-Square-Number-Result:",q.get())


