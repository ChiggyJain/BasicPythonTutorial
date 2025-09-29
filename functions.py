
print("Hello functions")

totalSum = 0
def sumOfTwoNumbers(n1, n2=0):
    print("N1:", n1)
    print("N2:", n2)
    totalSum = n1+n2
    print("N1+N2:", totalSum)
    return totalSum

print("Sum of 11, 12:", sumOfTwoNumbers(11))
print("Total sum outside functions:", totalSum)