
import time
import multiprocessing

print("Hello Multi-Processing-Shared-Data-Lock")

def deposit(balance, lock):
    lock.acquire()
    balance.value = balance.value+1
    lock.release()

def withdraw(balance, lock):
    lock.acquire()
    balance.value = balance.value-1
    lock.release()

balance = multiprocessing.Value('i', 200)
l  = multiprocessing.Lock()
t1 = multiprocessing.Process(target=deposit, args=(balance,l))
t2 = multiprocessing.Process(target=withdraw, args=(balance,l))
t1.start()
t2.start()
t1.join()
t2.join()
print("Balance:",balance.value)

