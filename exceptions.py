
print("Hello Exceptions")

n1=input("Enter number1:")
n2=input("Enter number2:")
try:
    n3 = int (n1)/ int(n2)
    print("N3:", n3)
except Exception as e:
    print("Exception occurred:", e , ", Exception type:", type(e).__name__)