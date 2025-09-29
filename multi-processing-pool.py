
import time
import multiprocessing

print("Hello Multi-Processing-Pool")

def f(n):
    sum = 0
    print("Each-N:", n)
    for x in ([11,12]):
        sum+= x*x
    return sum

numbers = [3,4]
p = multiprocessing.Pool()
result = p.map(f, numbers)
p.close()
p.join()
print("Result:", result)
