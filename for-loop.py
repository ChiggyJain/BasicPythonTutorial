
print("Hello For-Loop")

allExpensesAmt = [200,300]
totalExpAmt = 0
for eachExpAmt in allExpensesAmt:
    totalExpAmt+= eachExpAmt
print("Total Expenses Amt:", totalExpAmt)

for eachNoInRange in range(1, 11):
    print("Each No in Range:", eachNoInRange)

for eachNoInRange in range(len(allExpensesAmt)):
    print("Month:", (eachNoInRange+1), "Expenses:", allExpensesAmt[eachNoInRange])

searchKeyLocation="chair"
allKeyLocations=["living_room", "garage", "chair", "bedroom"]
print("Key found status via shortcut:", searchKeyLocation in allKeyLocations)
for keyLocationName in allKeyLocations:
    if keyLocationName==searchKeyLocation:
        print("Key is found in", keyLocationName)
        break
    else:
        print("Key is not found in", keyLocationName)

for eachNoInRange in range(1, 6):
    if eachNoInRange%2==0:
        continue
    print("Square of ",eachNoInRange, "number is:", eachNoInRange**2)












