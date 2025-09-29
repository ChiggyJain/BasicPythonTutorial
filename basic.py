import copy

print("Hello Inside Basic")

print("type() function and return class object => ", type([12]))
x = 20
print("id() function return memory address in CPythonImplementation => ", id(x))
x = 20
print("bin() function return binary string of given integer number only => ", bin(x))
x = 2
print("pow(baseNum, exponentNum, modulusNum) => ", pow(x,x,6))
print("round(num, digits) => ", round(2.612, 1))
print("abs(num) => ", abs(-10.2))

import builtins
print("dir(builtins) is used to identify all built-in-functions => ", dir(builtins))

x = 10
print("isinstance() => ", isinstance(x, float))

str1 = "Chirag"
print("printing string and string data types is ordered and mutable => ", str1)
print("len(variable_str) => ", len(str1))
print("variable_str[startIndex, endIndex-Optional] => ", str1[1])

list1 = ["Chirag", "Jain", 10, 1.2]
print("printing list and list data types is ordered and mutable => ", list1)
print("len(variable_list) => ", len(list1))
print("variable_list[startIndex, endIndex-Optional] => ", list1[1])

tuple1 = ("Chirag", "Jain", 10, 1.2)
print("printing tuple and tuple data types is ordered and immutable => ", tuple1)
print("len(variable_tuple) => ", len(tuple1))
print("variable_tuple[startIndex, endIndex-Optional] => ", tuple1[1])

dict1 = {"Chirag" : 1000, "Jain" : 2000}
print("printing dict and dict data types is unordered and set of key-values-pairs => ", dict1)
print("accessing specific key from variable_dict[anyKeyName] => ", dict1["Chirag"])

set1 = {1,2, "Chirag", 2, 11, 1}
print("printing set and set data types is unordered and contains unique items with curly {} => ", set1)

r1 = list(range(1, 10))
print("printing range(startNum, endNumber-1, incrementStepByNum) function => ", r1)

none1 = None
print("printing none data types is used and contains nothing value => ", none1)

boolean1 = True
print("printing boolean data types is used and contains True/False value => ", boolean1)

print("printing comma in print() function then commas consider whitespace 1,2", 1,2)

print("Arithmetic Operators")
print("2+2 addition => ", 2+2)
print("2-3 subtract => ", 2-3)
print("4/3 division => ", 4/3)
print("4//6 floor division => ", 4//3)
print("4%3 remainder => ", 4%3)
print("2**2 exponential => ", 2**2)

print("Comparison Operators")
print("2>2 => ", 2>2)
print("2>=2 => ", 2>=2)
print("2<2 => ", 2<2)
print("2<=2 => ", 2<=2)
print("2==2 => ", 2==2)
print("2!=3 => ", 2!=3)

print("Assignment Operators")
print("x=2")

print("Compound Operators")
print("x+=2 is same as x=x+2")

str1 = "Chirag"
print("Membership operator (in) for exists 'Chi' in given string => ", "Chi" in str1)
print("Membership operator (not in) for not-exists 'Chi' in given string => ", "Chi" not in str1)

list1 = ["Chirag", "Jain"]
print("Membership operator (in) for exists 'Chirag' in given list => ", "Chirag" in list1)
print("Membership operator (not in) for not-exists 'Chi' in given list => ", "Chi" not in list1)

tuple1 = ("Chirag", "Jain")
print("Membership operator (in) for exists 'Chirag' in given tuple => ", "Chirag" in tuple1)
print("Membership operator (not in) for not-exists 'Chi' in given tuple => ", "Chi" not in tuple1)

dict1 = {"Chirag" : "12", "Jain" : "14"}
print("Membership operator (in) for exists 'Chirag' in given dict => ", "Chirag" in dict1)
print("Membership operator (not in) for not-exists 'Chi' in given dict => ", "Chi" not in dict1)

a = 100
b = 1000
print("Identity operator (is) for checking id(variable) is same or not. Is operator not work for mutable concepts => ", a is b)
print("Identity operator (is not) for checking id(variable) is same or not for mutable concepts => ", a is not b)

a = [10, 20]
b = [10,20]
print("Identity operator (is), checking whole-list-data with id(var_list) is not same with another same whole-list-data. => ", a is b)
print("Identity operator (is), checking specific-index-value from whole-list-data with id(var_list) is same with another same specific-index-value from whole-list-data. => ", a[0] is b[0])

print("Logical Operators")
print("200>100 and 300>200 => ", 200>100 and 300>200)
print("200>100 or 150>200 => ", 200>100 or 150>200)
print("not 200>100 => ", not 200>100)
print("not 50>100 => ", not 50>100)

print ("Continuation character (\) 122\
       11")

print("Escape Characters")
print("New line characters Hello Chirag\nJain")
print("Tab characters Hello Chirag\tJain")
print("Backslash characters Hello Chirag\bJain")
print("Carriage return characters HelloChirag\rJain123")
print("Chirag\\Jain")
print("Chirag\\\\Jain")
print("Hello, Chirag\\n,Jai\\tn")
print(r"Raw string concept using r characters Hello, Chirag\n,Jai\tn")

print("Python module")
print("from file-name-without-extension(addition) import func/variable/class-anything")
print("from file-name-without-extension(addition) import func/variable/class-anything as aliasName")
print("from file-name-without-extension(addition) import *. * means include all")
print("from file-name-without-extension(addition) import func/variable/class-anything, func/variable/class-anything")
print("python load modules onl once times. Instead of multiple wrote import statement")

print("dir(var/func/module-name/class etc). Its show normal-method and normal-attributes. Its show special-method and special-attributes. Special things denoted by __")
x = "Chirag"
print(type(x))
print(dir(x))
print(x.upper())

print("help(\"modules\") => Display all modules names")
print("__all__")

print("Explicit Conversion")
print("Int to Float 12 to 12.0 => ", float(12))
print("Float to Int 12.22 to 12 => ", int(12.22))
print("Int to String 12 to '12' => ", str(12))
print("String to Int '12' to 12 => ", int('12'))
print("String to List 'Jain' to ['J', 'a', 'i', 'n'] => ", list('Jain'))
print("String to List 'Jain' to ['J', 'a', 'i', 'n'] => ", tuple('Jain'))
print("List to String ['J', 'a', 'i', 'n'] to "'J', 'a', 'i', 'n'" => ", str(['J', 'a', 'i', 'n']))

print("print() function")
print("Hello","Chirag", sep="@", end="aa")
print("Hello1","Chirag1", sep="@")
print("input() function")
#x = input("Enter Number")
#print("X => ", x)

print("Types of errors in python")
print("index error a=[1,2,3] => a[4]")
print("type error (a=10, b='CJ') => c=a+b")
print("name error (a=10 => c=a+b)")
print("syntax error print('Chirag'")
print("indentation error")

print("Shorthand if else")
print("Chirag") if 20>10 else print("J")

print("While loops")
x = 1
while x<=10:
    print(x*5)
    x+=1

x = 1
while x<=10:
    print(x*2)
    x+=1
else:
    print("while loop else block executed")

print("Nested while loops")
x = 1
while x<=10:
    print("x=>",x)
    y=1
    while y<=10:
        if y==2:
            break
        print("y=>", y)
        y+=1
    x+=1

print("range() function")
print("Range positive 1 to 10 => ", list(range(1,10, 2)))
print(list(range(5)))
#print(list(range()))
print("range() does stored values in memory")

print("for loops")
str1 = "Chirag"
for eachCharacters in str1:
    print(eachCharacters)

list1 = ["Chirag", "Jain"]
for eachStr in list1:
    print(eachStr)

list1 = ["Chirag", "Jain"]
for eachStrIndx, eachStr in enumerate(list1, start=0):
    print(eachStrIndx, eachStr)

print("match case statement not available in python3.9")

print("Program to find complement number")
def findComplementNum(gvnNum):
    gvnNumToBinNumBit = bin(gvnNum)[2:]
    complementNum = ""
    for eachBit in gvnNumToBinNumBit:
        if eachBit == "1":
            complementNum+= "0"
        else:
            complementNum+= "1"
    return int(complementNum, 2)
print("Complement Num of 5 => ", findComplementNum(5))

print("Binary number of 5 => ", bin(5))
print("Octal number of 5 => ", oct(5))
print("Hexadecimal number of 5 => ", hex(5))
print("Num 2e3 => ", 2e3)
print("Num 2.2e3 => ", 2.2e3)
print("float(1.82e308) is infinity number => ", float(1.82e308))
print("float('nan') => ", float('nan'))
print("float('inf') => ", float('inf'))
print("float('infinity') => ", float('infinity'))
print("integer ratio of float number 7.5 => ", (7.5).as_integer_ratio())
print("float to hex nunber of 1.5 => ", (1.5).hex())
print("bool(-9) => ", bool(-9))

print("Complex number")
n1 = 2+3j
print('N1 2+3j as real part => ', n1.real)
print('N1 2+3j as imaginary part => ', n1.imag)
print('complex(real, imag) => ', complex(1,2))
print("In complex(real, imag) if given real is number string then imaginary cant be number string")
print('ord(single-character) => ', ord('A'))
print('chr(single-number) => ', chr(100))
print("Access single-character via given index on given-string => ", ("Chirag")[-1])
print("Slicing string var_string[startIndex:stopIndex-1,stepIncrement] => ", ("ChiragJain")[1:6:2])
print("Access single-character via given index on given-string => ", ("Chirag")[0:-3:1])
print("Concatenation in string eg1 => ", ("Chirag" + "Jain"))
print("Multiplication in string eg1 => ", ("Chirag")*3)
str1 = "Chirag"
print(str1)
del str1
str1 = "Chirag""Jain""Hell"
print(str1)
str1 = "ChiragJain"
for eachCharacters in str1:
    print(eachCharacters, end=" ")
print("length of string eg1 => ", len(str1))
print("check substring is exists in given string eg1 => ", "rag" in str1)
print("check substring is not exists in given string eg1 => ", "1rag" not in str1)
print("count substring in given string eg1 => ", "ChiragChirag".count("ra", 0, 100))
str1 = "ChiragJain"
for eachCharIndx, eachCharacters in list(enumerate(str1)):
    print(eachCharIndx, eachCharacters)
str1 = "ChiragJain"
print("startswith return True if exists else False => ", str1.startswith("Ch", 0, 100))
print("startswith return True if exists else False => ", str1.startswith(("Ch1", "C"), 0, 100))
print("endswith return True if exists else False => ", str1.endswith("ain", 0, 100))
print("lstrip eg1 => ", ",,Chirag".lstrip(","))
print("rstrip eg1 => ", "Chirag,".rstrip(","))
print("strip eg1 => ", "Chirag".strip("Ca"))
print("Reverse string Chirag=>garihc => ", "Chirag"[::-1])
print("st1>str2 => ", "Ch" > "C")
print("string replace eg1 => ", "ChiragChirag".replace("ag", "1"))
print("string find() return index of first-occurrence else -1 eg1 => ", "ChiragChirag".find("a", 0))
print("string rfind() return index of last-occurrence else -1 eg1 => ", "ChiragChirag".rfind("a", 0))
print("string index() return index of first-occurrence else -1 eg1 => ", "ChiragChirag".index("a", 0))
print("string rindex() return index of first-occurrence else -1 eg1 => ", "ChiragChirag".rindex("a", 0))

name = 'Chirag'
age = 34
print(f"Entered name is {name} and age is {age}")
print(f"Entered name is {name+' Jain'} and age is {age+1}")
def returnFString(name):
    return "Hello " + name
print(f"{returnFString('Chirag')}")

str1 = "Hello Chirag"
print(str1.center(30, "*"))

str1 = "Hello Chirag"
print("split(var_str, maxSplitCnt) string to list eg1 => ", str1.split('o'))
str1 = "Hello,Chirag,Jain,34"
print("split(var_str, maxSplitCnt) string to list eg1 => ", str1.split(',', 1))
list1 = ["Hello","Chirag","Jain","34"]
print("'separatorChar'.join(var_str) list to string eg1 => ", '-'.join(list1))
dic1 = {"Chirag":"1", "Jain":"2"}
print("'separatorChar'.join(var_str) dict[on-keys-only] to string eg1 => ", '-'.join(dic1))
print("string upper() case eg1 => ", "chirag".upper())
print("string lower() case eg1 => ", "Chirag".lower())
print("string swapcase() case eg1 => ", "ChiRag".swapcase())
print("string title() case. First-char will be upper in each word of given string eg1 => ", "chirag jain".title())
print("string capitalize() case. First-char will be upper and rest will be in lower of given string eg1 => ", "chiraG Jain".capitalize())
print("string isalphnum() eg1 => ", " chiraG".isalnum())
print("string isalpha() eg1 => ", "chiraG".isalpha())
print("string isdigit() eg1 => ", "12".isdigit())
print("string isupper() eg1 => ", "CJ".isupper())
print("string islower() eg1 => ", "cj".islower())
print("string islower() eg1 => ", "Cj Jain".istitle())

n1 = 2
for eachIndx in range(1, 11):
    print(n1,"*", eachIndx, "=", n1*eachIndx)

print("Concatenation of lists => ", [1,2,3]+[1,2,4])
print("Multiplication of lists => ", [1,2,3]*2)
print("Max from numeric lists => ", max([1,2,3]))
print("Max from string lists => ", max(['CJ', 'JJJ'], key=len))
print("Max from numeric empty lists => ", max([], default=0))
print("Min from numeric lists => ", min([1,2,3]))
print("Min from string lists => ", min(['CJ', 'JJJ'], key=len))
print("Min from numeric empty lists => ", min([], default=0))
print("Sum of numeric lists => ", sum([1,2,3.2]))
list1 = [1,2,3]
print("Append in lists eg1 list1 and append() add at a time single element => ", list1.append(4))
print("Appended in list1 => ", list1)

list1 = [1,2,3]
print("Extend in lists eg1 list1 and append() add at a multiple elements => ", list1.extend([4,5,6,7,8]))
print("Extend in list1 => ", list1)

list1 = [1,2,3]
print("Insert in lists eg1 list1 and add a single element at specific index => ", list1.insert(0,100))
print("Insert in list1 => ", list1)

list1 = [1,2,3,2]
print("Remove in lists eg1 list1 and remove a first-occurrence-single element  => ", list1.remove(2))
print("Remove in list1 => ", list1)

list1 = [1,(1,2),3,(1,2)]
print("Remove in lists eg1 list1 and remove a first-occurrence-single element  => ", list1.remove((1,2)))
print("Remove in list1 => ", list1)

list1 = [1,2,3,4,5]
print("Pop in lists eg1 list1 and remove at a time single element of given index  => ", list1.pop(1))
print("Pop in list1 => ", list1)

list1 = [1,2,3,4,5]
print("Clear in lists eg1 list1 and remove all elements and make list empty only  => ", list1.clear())
print("Clear in list1 => ", list1)

list1 = [1,2,3,4,5,1,2]
visitedEle = []
[visitedEle.append(ele) for ele in list1 if ele not in visitedEle]
print("Unique element in list via comprehensive technique => ", visitedEle)

list1 = [1,2,3,4,5,1,2]
visitedEle = []
for eleIndx, ele in list(enumerate(list1)):
    if ele not in list1[:eleIndx]:
        visitedEle.append(ele)
print("Unique element in list via enumerate technique => ", visitedEle)

list1 = [1,2,3,4,5,1,2]
visitedEle = []
[visitedEle.append(ele) for eleIndx, ele in list(enumerate(list1)) if ele not in list1[:eleIndx]]
print("Unique element in list via enumerate + comprehensive technique => ", visitedEle)

list1 = [1,2,3,4,5,1,2]
visitedEle = list(dict.fromkeys(list1))
print("Unique element in list via dict technique => ", visitedEle)

print("Tuple Details")
tuple1 = ("Chirag", "Jain", 34)
print("Tuple Data1 => ", tuple1)
tuple1 = ("Chirag",)
print("Tuple Data2 => ", tuple1)
tuple3 = tuple()
print("Tuple Data3 empty => ", tuple3)
tuple4 = "Chirag","Jain", 34, (12.5,12)
print("Tuple Data4 => ", tuple4)
tuple5 = tuple("Chirag")
print("Tuple Data5 => ", tuple5)
tuple6 = tuple(["Chirag", "Jain"])
print("Tuple Data6 => ", tuple6)
firstName, lastName = tuple(["Chirag", "Jain"])
print("Tuple Unpacking Data => ", firstName, lastName)
tuple1 = tuple(["Chirag", "Jain"])
tuple2 = tuple(["34", "9975967186"])
tuple3 = tuple1 + tuple2
print("Two tuple concatenation => ", tuple3)
print("Length of tuple => ", len(tuple3))
print("Checking specific element exists in given tuple => ", "Chirag" in tuple3)
for eachEle in tuple3:
    print("Each element iterating in tuple: ", eachEle)
del tuple3
print("Deleting entire tuple variable by del keyword")
tuple3 = tuple1 + tuple2
tuple4 = tuple3*2
print("Repeatation of tuple => ", tuple4)
tuple5 = ("Chirag", "Jain", "34", "9975967186", "cjain9975@gmail.com", "Bhiwandi", "SE", "Jain")
print("Tuple Data5 => ", tuple5)
print("Accessing[0:1] elem from tuple => ", tuple5[0:1])
print("Accessing[0:4,2] elem from tuple => ", tuple5[0:4:2])
print("Accessing[:2:-1] elem from tuple => ", tuple5[:2:-1])
print("Accessing[0:2:-1] elem from tuple => ", tuple5[0:2:-1])
print("Accessing[2:0:-1] elem from tuple => ", tuple5[2:0:-1])
print("Searching by item in tuple and return first-occurrence-indexes => ", tuple5.index("Jain", 0, 3))
print("Occurrence-count of given item in tuple and return count => ", tuple5.count("Jain"))
tuple5 = (10, 20, 30, 40, 50)
print("Max number in tuple => ", max(tuple5))
print("Min number in tuple => ", min(tuple5))
print("Sum of number in tuple => ", sum(tuple5))
tuple5 = (10, 20, 30, 40, 50)
print("Tuple all() => ", all(tuple5))
tuple5 = (10, 20, 30, 40, 0)
print("Tuple any() => ", any(tuple5))
tuple5 = (50, 40, 30, 20, 10)
print("Tuple sorted() => ", sorted(tuple5))
tuple5 = (10, 20, 30, 40, 50, [1,2,3,4,5])
tuple5[5][0] = 11
tuple5[5][1] = 22
print("List data is changing in Tuple via assignment=operator => ", tuple5)

x = ['a', 'b', 'c', 'd']
for x[-1] in x:
    print(x[-1], end="")

a = 10
print("a=>", a)
print("id(a)=>", id(a))
a+=10
print("a=>", a)
print("id(a)=>", id(a))

a = [10,20]
print("a=>", a)
print("id(a)=>", id(a))
a+=[30,40]
print("a=>", a)
print("id(a)=>", id(a))

print("Whenever we do add operator then python call __add__ function")
print("Whenever we do compound add operator then python call __iadd__ function")

print("Set concept")
set1 = {"10", "10", "20"}
print("Set1 => ", set1)
set1 = {"Chirag", "Jain", 34}
print("Set1 => ", set1)
set1 = set(["Chirag", "Jain", 34])
print("Set1 => ", set1)
set1 = set("Chirag")
print("Set1 => ", set1)
set1.add("Jain34")
print("Set1 => ", set1)
print("In set data type list concept cannot be have")
print("In list data type set concept cannot be have")
set1 = set()
print("Empty set1 => ", set1)
set1 = {100}
print("Creating set with single item only => ", set1)
set1 = {"Chirag", "Jain"}
set1.add(34)
print("Added single element in Set1 => ", set1)
set1.update([11,12,13,14,15])
print("Added multiple element in Set1 => ", set1)
set1.remove(11)
print("Remove given single element from Set1 and remove method throw error if removing element is not exists => ", set1)
set1.discard(12)
print("Discard given single element from Set1 and discard method not throw any error if removing element is not exists => ", set1)
set1.pop()
print("Pop remove random element from Set1 and return removed element => ", set1)
set1.clear()
print("Clear remove all element and make empty Set1 => ", set1)
set1 = {1,2,3,4,5}
set2 = {6,7,8,9,10,1,2,3}
set3 = set1.union(set2)
print("Union of sets and return all elements from given sets => ", set3)
print("Intersection of sets and return unique element from given sets => ", set1.intersection(set2))
print("Difference of sets and return those elements which are not present in destination sets => ", set1.difference(set2))
print("Symmetric differences/Remove-Common-Element of sets and return those elements which are not present in source + destination sets => ", set1.symmetric_difference(set2))

print("Frozen set concept")
st1 = {"10", 20}
set1 = frozenset(st1)
print("Set1 => ", set1)
set1 = frozenset()
print("Empty set1 => ", set1)

print(type({}) is dict)
nums = set([11,22,22,22,33,33,4,4])
print(len(nums))
set1 = set()
print("Empty set => ", set1)

print("Dictionary Concept")
dict1 = {"name" : "Chirag Jain"}
print("Data in Dict1 => ", dict1)
dict1 = dict([("name", "Chirag Jain"), ("age", "34"), (("age", "age2"), ["34", "35"])])
print("Data in Dict1 => ", dict1)
print("Len in Dict1 => ", len(dict1))
print("Accessing key-value in Dict1 by [] and if key not exists then its throw any error=> ", dict1[("age", "age2")])
dict1["name"] = "CJ"
dict1["address"] = "Bhwd"
print("Data in Dict1 => ", dict1)
print("Accessing key-value in Dict1 by get-method and if key not exists then its not throw any error => ", dict1.get("name1"))
print("Accessing key-value in Dict1 by get-method and if key not exists then its not throw any error => ", dict1.get("name1", "Not Found"))
del dict1['age']
print("Delete specific given key from Dict1 and if key not exists then throw error => ", dict1)
dict1.clear()
print("Clear all keys-values from Dict1 and return empty dictionary => ", dict1)
dict1 = dict([("name", "Chirag Jain"), ("age", "34"), (("age", "age2"), ["34", "35"])])
# dict1.pop("name", "Key Not Found")
print("pop() remove given specific key-value from Dict1 and if key not exists then its throw any error. If key exists then return value of removed key => ", dict1.pop("name", "Key Not Found"))
#dict1.popitem()
print("popitem() remove single any random key-value from Dict1 and return removed key-value data in tuple form ", dict1.popitem())
dict1.update({"city":"Bhiwandi", "mobile":9975967186})
print("Multiple key-value added via update() in Dict1 => ", dict1)
dict2 = dict1.copy()
print("copy() dictionary from other dictionary => ", dict2)
for eachItem in dict2:
    print("Item:",eachItem,", Value:",dict2[eachItem])

print("Zip/Unzip function concepts")
fnameList = ["CJ","DAD"]
lnameList = ["Jain", "Dholiya"]
nameTuples = zip(fnameList, lnameList)
print("names tuples by zip and use/consumed once times only => ", tuple(nameTuples))
print("names list by zip and use/consumed once times only => ", list(nameTuples))
print("names dict by zip and use/consumed once times only => ", dict(nameTuples))
fnameList = ["CJ","DAD"]
lnameList = ["Jain", "Dholiya"]
nameTuples = zip(fnameList, lnameList)
fnameList, lnameList = zip(*nameTuples)
print("unzip by * with zip-object-variable => ", fnameList)
print("unzip by * with zip-object-variable => ", lnameList)

dict1 = dict([("name", "Chirag Jain"), ("age", "34"), (("age", "age2"), ["34", "35"])])
print("Get all keys from dict and return list => ", dict1.keys())
print("Get all values from dict and return list => ", dict1.values())
print("Get all key-with-value from dict and return list => ", dict1.items())

dict1 = dict([("name", "Chirag Jain"), ("age", "34"), (("age", "age2"), ["34", "35"])])
s = dict1.setdefault("address", "Bhwd")
print(s)
print("setdefault() method on dict => ", dict1)
dict1 = {"Chirag" : [1,2,3], "Jain":(4,5,6)}
for eachEle in dict1:
    if isinstance(dict1[eachEle], list):
        print("true")

print("Bytes and BytesArray Concept")
data1 = [10,20]
bytesData = bytes(data1)
print("Bytes data using bytes(variable) and bytes range is 0-256 only and mutable =>", bytesData)
del data1
for ele in bytesData:
    print(ele)

data1 = [10,20]
bytesData = bytearray(data1)
bytesData[0] = 100
bytesData.append(200)
print(bytesData)
print("ByteArray data using bytearray(variable) and ismutable =>", bytesData)
del data1
for ele in bytesData:
    print(ele)
str1 = "Chirag"
bytesStr = bytes(str1, "utf-8")
print(bytesStr)
print(bytesStr.split(b"i"))
print(bytesStr.index(b"a"))
print(bytesStr.find(b"h"))
bytes_to_decode = bytesStr.decode()
print(bytes_to_decode)
print(bytes_to_decode.encode())

list1 = [11, 12, 13]
for indxEle, ele in enumerate(list1, start=100):
    print(indxEle)

list1 = []
[list1.append(ele*2) if ele==1 else list1.append(ele*3) if ele==2 else list1.append("CJ") for ele in range(10)]
print(list1)

list1 = [2,4,6,9,9]
dict1 = {num:num*2 if num%2==0 else num*3 for num in list1}
print(dict1)

set1 = {num*2 if num%2==0 else num*3 for num in list1}
print(set1)

n1 = 10
n2 = n1
print(n1)
print(n2)
n2=100
print(n1)
print(n2)

print("copy()/shallow-copy concept")
list1 = [[10]]
list2 = copy.copy(list1)
print(id(list1))
print(list1)
print(id(list2))
print(list2)
list2[0][0] = 100
print(list1)
print(list2)

print("deepcopy() concept")
list1 = [[101]]
list2 = copy.deepcopy(list1)
print(id(list1))
print(list1)
print(id(list2))
print(list2)
list2[0][0] = 102
print(list1)
print(list2)


def displayData1(funcLocalParam1):
    funcLocalVariable1 = 10
    print("Function displayData1: funcLocalVariable1 => ", funcLocalVariable1, ", funcLocalParam1 => ", funcLocalParam1)
    print("locals() inbuilt function is display locals variable and return dict output => ", locals())

displayData1("Chirag")

globalVariable1 = 100
def displayData2(funcLocalParam1):
    global globalVariable1
    funcLocalVariable1 = 10
    print("Function displayData2: globalVariable1 => ", globalVariable1)
    print("Function displayData2: funcLocalVariable1 => ", funcLocalVariable1, ", funcLocalParam1 => ", funcLocalParam1)
    print("locals() inbuilt function is display locals variable and return dict output => ", locals())

displayData2("Chirag")
print("globals() inbuilt function is display globals variable and return dict output => ", globals())

def calci(a,b):
    add = a + b
    sub = a - b
    return add,sub

add1, sub1 = calci(10,30)
print(add1,",",sub1)

print("If any user defined function does not have return keyword then return as None default value")



def calci1(a,b):
    add = a + b
    return add

calculator = calci1
add1 = calculator(10,30)
print(add1)

def outer1():
    print("Hello outer1")
    def inner1():
        print("Hello inner1")
        def inner2():
            print("Hello inner2")
        inner2()
    inner1()

outer1()


def display(fName, age):
    print("Fname => ", fName, ", age => ", age)

display(age='34', fName='CJ')
display('CJ1',  age=34)
print("Default func arguments must be last in func definition")


def addItem1(name, tmpList1=[]):
    tmpList1.append(name)
    print("TmpList1 and if passed mutable data-types as parameter into function with empty[] then its not initialize again => ", tmpList1)

addItem1("CJ1")
addItem1("CJ2")

def addItem2(name, tmpList1=None):
    if tmpList1 is None:
        tmpList1 = []
    tmpList1.append(name)
    print("TmpList1 and if passed mutable data-types as parameter into function with None for re-initialize => ", tmpList1)

addItem2("CJ11")
addItem2("CJ22")

def addNumsWithNVaribleLengthPositionalArguments(*nums):
    print(nums)

addNumsWithNVaribleLengthPositionalArguments(10, 20)
addNumsWithNVaribleLengthPositionalArguments(10, 20, 30)

def addNumsWithNVaribleLengthKeywordsArguments(**nums):
    print(nums)

addNumsWithNVaribleLengthKeywordsArguments(n1=10, n2=20)
addNumsWithNVaribleLengthKeywordsArguments(n1=10, n2=20, n3=30)


def addNumsWithNVaribleLengthPositionalAndKeywordsArguments(*nums1, **nums2):
    print(nums1)
    print(nums2)

addNumsWithNVaribleLengthPositionalAndKeywordsArguments(100, n1=10, n2=20)
addNumsWithNVaribleLengthPositionalAndKeywordsArguments(1000, n1=10, n2=20, n3=30)

add = lambda n1,n2: n1+n2
print(add(10,20))

print("Lambda function cannot return multiple values")

namesList1 = ["Jain Chirag", "Jain Dharmilal", "Jain Rekha", "Jain Mona", "Jain Shakuntala"]
print(sorted(namesList1, key=lambda nm:nm.split()[1]))

### lambda function concept nested
def outer11():
    return lambda n1,n2: n1+n2
add = outer11()
print(type(add))
print(add(10,20))

### lambda function concept nested
outer11 = lambda: lambda n1,n2: n1+n2
add1 = outer11()
print(type(outer11))
print(add1(100,200))

### lambda function concept using if-else short-hand
n1 = 10
n2 = 20
print(n1) if n1>n2 else print(n2)
maxNum = lambda n1,n2: n1 if n1<n2 else n2
print(maxNum(10,20))

### lambda function concept using list comprension
nums = [2,4,6]
squareOfNums = lambda data: [eachNum * eachNum for eachNum in data]
print(squareOfNums(nums))

### lambda function concept using IIFE [Imediate Invoked Function Expression]
result = (lambda n1,n2:n1+n2)(100,200)
print(result)

### python function called as first class function
def demo1(msg):
    print('Hello Demo1', msg)

def demo2(param1):
    param1('CJ')
    pass
demo2(demo1)


def demo11():
    print('Hello Welcome')
    def demo12():
        print('CJ')
    return demo12

d = demo11()
d()

print("filter() is higher order inbuilt function and once used then it becomes empty")
def isEvenNum(num):
    if num%2==0:
       return True
    else:
        return False

evenNumList = filter(isEvenNum, [10, 11, 12, 15])
print(list(evenNumList))

evenNumList = filter(lambda num:num%2==0, [10, 11, 12, 15])
print(list(evenNumList))

print("map() is higher order inbuilt function and once used then it becomes empty")
def squareOfNum(num):
    return num*num

squareOfNumList = map(squareOfNum, [2,4,6])
print(list(squareOfNumList))

squareOfNumList = map(lambda num:num*num, [10,20])
print(list(squareOfNumList))


print("reduce() is higher order inbuilt function and its part of functools module and return a single-value")
import functools as fl

def sumOfNum(n1,n2):
    return n1+n2
sum = fl.reduce(sumOfNum, [2,4,6])
print(sum)

print("partial is inbuilt function and its part of functools module and we can fix certain numbers of arguments and return new generated function and always use keyword argument concept")
from functools import partial

def addNums(n1,n2,n3,n4):
    return n1+n2+n3+n4

g = partial(addNums,2,3)
print(g(4,5))

print("Normal recursion function is direct recursion function")

def num1(n):
    if n<=0:
        return
    print(n, end=" ")
    num(n-1)

def num(n):
    print(n, end=" ")
    num1(n-1)

num(10)

print(end="\n")

print("Built-In namespaces. Its executes on when interpreter starts")
print(dir())

print("Module/Global level namespaces. Its executes on when module/script starts")
print("Four types of namespaces: built-in, global, local, enclosed")

print("LEGB [Local, Enclosed, Global, Built-In] scope Rules")

gX = 101
def displayNum1():
    #global gX
    gX = 102
    print("Local Variable gX:", gX)
    def displayNum2():
        #global gX
        nonlocal gX
        gX = 103
        print("Enclosed Variable gX:", gX)
    displayNum2()
displayNum1()
print("Global Variable gX:", gX)

print("closures function is a concept which is written in nested function and it must return function object")

print("decorator concept which takes other functions as input parameter, add additional functionalities and return it modified function")
print("Two types of decorator: Function and Class")

print("Decorator without parameter")
def decoratorFunc1(additionOfNums):
    def addingNNums(*args, **kwargs):
        sum = additionOfNums(*args, **kwargs) + 2
        return sum
    return addingNNums

@decoratorFunc1
def additionOfNums(n1, n2):
    return n1+n2

print(additionOfNums(1,2))


print("Decorator with own parameter")
def decoratorFunc11(extraNums):
    def actual_decoratorFunc1(additionOfNums11):
        def addingNNums11(*args, **kwargs):
            sum = additionOfNums11(*args, **kwargs) + extraNums
            return sum
        return addingNNums11
    return actual_decoratorFunc1

@decoratorFunc11(5)
def additionOfNums11(n1, n2):
    return n1+n2

print(additionOfNums11(1,2))

def decorUppercase(funcParam1):
    def innerFunc1():
        return funcParam1().upper()
    return innerFunc1

def decorSplitString(funcParam1):
    def innerFunc1():
        return funcParam1().split()
    return innerFunc1


@decorSplitString
@decorUppercase
def displayString():
    return "chirag jain"

print(displayString())

print(globals())

print("eval is built-in function and takes string expression")
num = 3
print(eval('num*num'))
print(eval('displayString()'))

print(eval('displayString()', {'num':num, 'displayString':displayString}))

import sys
print(sys.argv)

print("if name=='__main__' is used to execute some code only if the file was run directly and not imported")

print("Types of program paradigms")
print("Procedural means line-by-line code")
print("Function oriented")
print("OOP oriented")
print("OOP has two properties: Attributes/Variables and Methods/Behaviours/Functions")
print("OOP provides some features: Inheritance means reusable coding, Encapsulation means data security, Abstraction means data hiding")
print("Class is a template/blueprint/prototype for creating objects")
print("Every object is belong to certain class")
print("Two types of class: built-in class, user-define class datatype")
print("Object is instances of respective class")
print("Three types of constructor: Non-Parameter, Parameter, Default")
print("Without constructor object cannot be create of any class")
print("self contains memory address of class-object")
print("memory allocation for object")
print("memory referenced return to object")
print("memory referenced automatically passed inside constructor")
print("constructor create/initialize variables at that memory references")
print("Two types of variables in class: Instances-Variable, Class-Variable")
print("Instances-Variable is created for every object")
print("Class-Variable is created for one-time for all object and its copied")
print("Two types of instances method: setter, getter")
print("Three types class related method: Instances-method, Class-Method, Static-Method")
print("Object is created using __new__ special method")
print("Object is initialize using __int__ special method")

class ClassTest1:
    n1 = 10
    ### inbuilt-constructor, special-method, first-argument: self
    ### non-parameterized constructor
    def __init__(self):
        self.n1 = 100
    ### user-defined functions, actions
    def displayNum(self):
        print("N1:",self.n1)
classTest1Obj1 = ClassTest1()
classTest1Obj1.displayNum()
print(classTest1Obj1.__dict__)


class ClassTest2:
    '''Representation of ClassTest2'''
    #n1 = 10
    ### inbuilt-constructor, special-method, first-argument: self
    ### parameterized constructor
    def __init__(self, gvnNum):
        self.n1 = gvnNum
    ### user-defined functions, actions
    def displayNum(self):
        print("N1:",self.n1)
classTest2Obj1 = ClassTest2(100)
classTest2Obj2 = ClassTest2(200)
classTest2Obj1.displayNum()
print(classTest2Obj1.__dict__)
classTest2Obj2.displayNum()
print(classTest2Obj2.__dict__)
print(getattr(classTest2Obj2, 'n1'))
setattr(classTest2Obj2, 'n1', 300)
print(getattr(classTest2Obj2, 'n1'))
delattr(classTest2Obj2, 'n1')
classTest2Obj2.n2 = 1000
print(classTest2Obj2.__dict__)
print(ClassTest2.__dict__)
print(ClassTest2.__doc__)
print(ClassTest2.__name__)
print(ClassTest2.__module__)
print(type(classTest2Obj2))
print(isinstance(classTest2Obj2, ClassTest2))

class ClassTest3:
    n1 = 1000
    def __init__(self, gvnNum):
        self.n2 = gvnNum
    @classmethod
    def displayNum1(cls):
        print("N1:",cls.n1)
    def displayNum2(self):
        print("N2:",self.n2)

classTest3Obj1 = ClassTest3(2000)
ClassTest3.displayNum1()
classTest3Obj1.displayNum2()


class ClassTest4:
    def __init__(self, fName, age):
        self.fName = fName
        self.age = age
    def setFname(self, fName):
        self.fName = fName
    def getFname(self):
        return self.fName

classTest4Obj1 = ClassTest4("Chirag", "34")
print(classTest4Obj1.__dict__)
classTest4Obj1.setFname("Jain")
print(classTest4Obj1.__dict__)
print(classTest4Obj1.getFname())


class ClassTest5:
    n1 = 100
    n2 = 200
    @staticmethod
    def additionOfTwoNums():
        return ClassTest5.n1+ClassTest5.n2

print(ClassTest5.additionOfTwoNums())

class Employee1:
    eBonus = 1000
    def displayEmpInfo(self):
        print("This is employee class method")

class Manager1(Employee1):
    mBonus = 2000
    def displayMgInfo(self):
        print("This is manager class method")

e1 = Employee1()
print(e1.eBonus)
m1 = Manager1()
print(m1.mBonus)
print(m1.eBonus)

### overriding parent-class-constructor if child class have constructor with super() concept
class Father:
    def __init__(self):
        print("Father constructor is called")
        self.vehicle1 = "Maruti"

class Son(Father):
    def __init__(self):
        super().__init__()
        print("Son constructor is called")
        self.vehicle2 = "Jaquar"

s1 = Son()
print(s1.__dict__)



print("Multi-level inheritances")
class GrandFather(object):
    def __init__(self):
        print("Grand-Father constructor is called")
        self.vehicle1 = "Motilal"
class Father(GrandFather):
    def __init__(self):
        print("Father constructor is called")
        self.vehicle1 = "Dharmilal"

class Son(Father):
    def __init__(self):
        print("Son constructor is called")
        self.vehicle2 = "Chirag"

s1 = Son()
print(s1.__dict__)

print("Hierarchical Inheritances")
class Father(object):
    def __init__(self):
        print("Father constructor is called")
        self.vehicle1 = "Motilal"
class Son1(Father):
    def __init__(self):
        super().__init__()
        print("Son1 constructor is called")
        self.vehicle2 = "Dharmilal"

class Son2(Father):
    def __init__(self):
        print("Son2 constructor is called")
        self.vehicle3 = "Chirag"

s1 = Son1()
print(s1.__dict__)

print("Multiple Inheritances. Single-Child-class-derived from multiple parent classes")
class Contry(object):
    def __init__(self):
        print("Conter constructor is called")
        self.vehicle = "Motilal"
class State(object):
    def __init__(self):
        super().__init__()
        print("State constructor is called")
        self.vehicle = "Dharmilal"
class District(State, Contry):
    def __init__(self):
        super().__init__()
        print("District constructor is called")
        self.vehicle = "Chirag"

d = District()
print(d.__dict__)

print("mro() is method resolution order. Depth first left to the right towards")

class A:
    pass
class B:
    pass
class C:
    pass
class X(A,B,C):
    pass
class Y(B,C):
    pass
class P(X,Y):
    pass

print(P.mro())

print('Encapsulation concept')
print("Public-members declare as: self.variable_name")
print("Private-members declare as: self.__variable_name")
print("Protected-members declare as: self._variable_name")
print("Public-menthod declare as: def funcName")
print("Private-menthod declare as: def __funcName")


class Finance:
    def __init__(self):
        self.__revenue = 1000 # declared private variable
    # declared private method/function
    def __displayRevenue(self):
        print("Finance-Revenue:", self.__revenue)
    # declared public method/function
    def displayFinanceInfo(self):
        self.__displayRevenue()

f = Finance()
f.displayFinanceInfo()
print(f._Finance__revenue) # indirectly accessing the private variable of respective class
print(f.__dict__)

print("Polymorphism concept. Means having numbers of form. Poly means many and form means forms")
print("Polymorphism in python is an ability of python object to take many forms")
print("Python-Inbuilt-Object as polymorphism: len(), + , reversed()")

class Veh():
    def __init__(self, name, color, price):
        self.name=name
        self.color=color
        self.price=price
    def getDetails(self):
        print(f"Name:{self.name},Price:{self.price},Color:{self.color}")
    def getMaxSpeed(self):
        print(f"Max speed of {self.name}: 100")

class Car(Veh):
    def getMaxSpeed(self):
        print(f"Max speed of {self.name}: 200")

v1 = Veh("Truck", "Black", "20Lakh")
c1 = Car("Maruti", "White", "5Lakh")
v1.getDetails()
c1.getDetails()
v1.getMaxSpeed()
c1.getMaxSpeed()

print("Over-riding built-in functions / Magic methods(__methodName__)")
print("Each built-in functions have magic-method so we can overwite functionality as per our choices")

class Cart:
    def __init__(self, basket1, basket2):
        self.clothes = basket1
        self.grocery= basket2
    def __str__(self):
        return "This is CART class object"
    def __len__(self):
        return len(self.clothes) + len(self.grocery)

c1 = Cart(["Jeans", "Tshirt"], ["Dal", "Rice"])
print(c1)
print(len(c1))

print("Polymorphism in user-defined Function and OOP-Object")

class BMW:
    def getFuelType(self):
        print("Bmw fuel type is: diesel")

class Ferrari:
    def getFuelType(self):
        print("Ferrari fuel type is: petrol")

def displayCarDetails(classObj):
    classObj.getFuelType()

bmwObj = BMW()
ferrariObj = Ferrari()
displayCarDetails(bmwObj)
displayCarDetails(ferrariObj)

print("General Operator overloading Coding")
n1 = 10
n2 = 20
print(dir(int))
print(n1+n2)
print(n1.__add__(n2))
print(int.__add__(n1, n2))


print("General Operator overloading In OOPs")
class Book:
    def __init__(self, pages):
        self.pages = pages
    def __add__(self, other):
        return (self.pages + other.pages)

b1 = Book(100)
b2 = Book(200)
print(b1+b2)

class Book:
    def __init__(self, pages):
        self.pages = pages
    def __add__(self, other):
        return Book((self.pages + other.pages))
    def __str__(self):
        return str(self.pages)

b1 = Book(100)
b2 = Book(200)
b3 = Book(300)
b4 = Book(400)
print(b1+b2+b3+b4)

print("Comparison > Operator overloading In OOPs")
class Book:
    def __init__(self, pages):
        self.pages = pages
    def __gt__(self, other):
        return (self.pages > other.pages)

b1 = Book(300)
b2 = Book(200)
print(b1>b2)

print("Method overloading concept in OOP concept means. Multiple same name method defined with n+ arguments")
print("Pure method overloading concept does not exists in python. If same method is defined then last defined method will be called in python")


print("Inner/Nested class OOPs")
class Student:
    def __init__(self, fName, rollNo, dateOfBirth):
        self.fName = fName
        self.rollNo = rollNo
        self.dobObj = self.DOB(dateOfBirth)
    def displayStudDetails(self):
        print(f"First-Name:{self.fName}, Roll-No:{self.rollNo}, Date-Of-Birth:{self.dobObj.dateOfBirth}")
    class DOB:
        def __init__(self, dateOfBirth):
            self.dateOfBirth = dateOfBirth
        def displayDateOBirthDetails(self):
            print("Student Date-Of-Birth:", self.dateOfBirth)


s1 = Student("Chirag", "100", "1stJan2025")
s1.displayStudDetails()
s1.DOB("1stJan2025").displayDateOBirthDetails()

print("Destructor concept")
class Emp:
    def __del__(self):
        print("Destructor is called")
e1 = Emp()
e2 = e1
#del e2

print("Storing class-objects in list")

class Movie:
    def __init__(self, title, hero):
        self.title = title
        self.hero = hero
    def displayMovieDetails(self):
        print(f"Title:{self.title},Hero:{self.hero}")

listOfMoviesObj = [
    Movie("T1", "CJ1"), Movie("T2", "CJ2")
]
for eachMovieObj in listOfMoviesObj:
    eachMovieObj.displayMovieDetails()

print("Two types decorators: Function, Class")

class Decorator:
    def __init__(self, funcParam1):
        self.funcParam1 = funcParam1

    ### defined this magic method bcz to make class-object as callable function
    ### By default is not defined
    ### its magic/special method
    def __call__(self, *args, **kwargs):
        sumOfGvnNums = self.funcParam1(*args)
        squareOfNums = sumOfGvnNums*sumOfGvnNums
        return squareOfNums

def additionOfTwoNums(*args):
    sumOfNums = 0
    for eachNum in args:
        sumOfNums+= eachNum
    return sumOfNums

decObj = Decorator(additionOfTwoNums)
print(decObj(3,3))

print("@property decorator is used to treat class-user-defined method as class-variable")
print("@property decorator is used to treat class-user-defined method as getter, setter, deleter")

class Emp:
    def __init__(self, fName, lName):
        self.fName = fName
        self.lName = lName

    @property
    def fullName(self):
        return f"{self.fName} {self.lName}"

    @fullName.setter
    def fullName(self, fullName):
        self.fName = fullName.split()[0]
        self.lName = fullName.split()[1]

    @fullName.deleter
    def fullName(self, fullName):
        self.fName = None
        self.lName = None

    @property
    def mail(self):
        return f"{self.fName}{self.lName}@gmail.com"

e1 = Emp("Chirag", "Jain")
print(e1.fullName)
print(e1.mail)
e1.fullName = "Dharmilal Jain"
print(e1.fullName)
print(e1.mail)

print("Abstract class concept")
print("Abstract class is created from ABC module only. Its inheritance from ABC class")
print("Abstract class object cannot be created")
print("Abstract class must have one abstract method")
print("Abstract class can have concrete/normal method")
print("Child class of Abstract class must have implementation of abstract method")
print("Abstract class abstract method just define signature not implementation details")


from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def mileage(self):
        pass
    def color(self):
        print("Color is white")

class Tata(Vehicle):
    def mileage(self):
        print("Tata mileage is 50km")

class Maruti(Vehicle):
    def mileage(self):
        print("Maruti mileage is 100km")

t1 = Tata()
t1.mileage()
t1.color()
m1 = Maruti()
m1.mileage()
m1.color()

print("Two types of data-types: inbuilt: list,str,int,float,boolean, user-defined: class, structure, union")

print("Top 21 magics methods concept")
print("Magic method also called as dunder method")
print(10+20)
print((10).__add__(20))

### __init__(self) magic method
### self is reference of respective class-object
### constructor/special/magic method is called automatically when class-object is created
class Bank:
    def __init__(self, personName):
        print("Init special method is called automatically")
b1 = Bank("CJ")
b2 = Bank("DJ")

### __dict__ magic method
### It gives instances variable with values (userCreatedClassOb1.__dict__)
### It gives class0variable with values, class-defined-method (userCreatedClassName.__dict__)
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
b1 = Bank("CJ")
b2 = Bank("DJ")
print(b2.__dict__)
print(Bank.__dict__)

### __new__ magic method
### __new__ method is auto called when object instantiation process is start.
### __new__ its the first step and allocated memory to class-object
### __init__ its the second step to assign variable/method of class into object
### __new__ => __init__
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
b1 = Bank("CJ")
b2 = Bank("DJ")


### __str__ magic method
### to define a string representation of class-object and always return a string
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __str__(self):
        return (f"__str__ magic method is implemented as per user choice in user-define class: Bank and PersonName: {self.personName}")
b1 = Bank("CJ")
b2 = Bank("DJ")
print(b2)

### __repr__ magic method
### its totally same as __str__ magic method
### If __str__ and __repr__ is defined class then __str__ will be called only.
### to define a string representation of class-object and always return a string
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __repr__(self):
        return (f"__repr__ magic method is implemented as per user choice in user-define class: Bank and PersonName: {self.personName}")
b1 = Bank("CJ")
b2 = Bank("DJ")
print(b2)

### __len__ magic method
### return len of an python-object
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __len__(self):
        return len(self.personName)
b1 = Bank("CJ")
b2 = Bank("DJ")
print(len(b1))

### __getitem__ magic method
### return item of given index of python object [string, list, tuple, class-object]
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __getitem__(self, instancesVarName):
        return self.__dict__[instancesVarName]
b1 = Bank("CJ")
b2 = Bank("DJ")
print(b1['personName'])

### __setitem__ magic method
### add given item on given index of python object [string, list, tuple, class-object] using assignment operator (=)
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __setitem__(self, instancesVarName, instancesVarValue):
        self.__dict__[instancesVarName] = instancesVarValue
b1 = Bank("CJ")
b2 = Bank("DJ")
print(b2.__dict__)
b2['personName'] = "Dharmilal Jain"
print(b2.__dict__)


### __delitem__ magic method
### delete item of given key-name of python object [string, list, tuple, class-object] using del-keyword
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __delitem__(self, instancesVarName):
        del self.__dict__[instancesVarName]
b1 = Bank("CJ")
b2 = Bank("DJ")
print(b2.__dict__)
del b2['personName']
print(b2.__dict__)

### __contains__ magic method
### check data exists in python object [string, list, tuple, class-object] using membership operator (in, not in)
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
    def __contains__(self, instancesVarName):
        return (instancesVarName in self.__dict__)
b1 = Bank("CJ")
b2 = Bank("DJ")
print('personName' in b2)
print('personName1' in b2)


### __call__ magic method
### allow an python-object to be called as function like normal functions
class Bank:
    bankName = ""
    def __init__(self, personName, funcParam1):
        print("Init special method is called automatically")
        self.personName = personName
        self.funcParam1 = funcParam1
    def displayBankDetails(self):
        pass
    def __call__(self, *args):
        return self.funcParam1(*args)

def additionOfNums(*args):
    sum = 0
    for eachNum in args:
        sum+= eachNum
    return sum
b1 = Bank("CJ", additionOfNums)
print(b1.__dict__)
print(b1(4,4))


### __module__ magic attribute
### Its represent the name of the module/file-name in which class was defined
class Bank:
    bankName = ""
    def __init__(self, personName):
        print("Init special method is called automatically")
        self.personName = personName
    def displayBankDetails(self):
        pass
b1 = Bank("CJ")
print(b1.__module__)


### __bases__ magic attribute
### Its returns tuple containing the base/parent classes of the given respective child-class
class Parent:
    pass
class Child(Parent):
    pass
class GrandChild(Child, Parent):
    pass
print(GrandChild.__bases__)


### __defaults__ magic attribute
### Its returns tuple containing the default argument values of the function
def displayDetails(param1, param2=None, Param3=300):
    pass
print(displayDetails.__defaults__)

### __name__ magic attribute
### when the code is executed from the module where its presents: __name__ value is __main__
### when the code is executed when the imported in other module: __name__ value is modulename
print(__name__)

### __doc__ magic attribute
### Its return a docstring of a function
### Its return a docstring of a class
def displayDetails(param1, param2=None, Param3=300):
    '''Displaying the details of function displayDetails()'''
    def displayDetails(self):
        pass
    pass
print(displayDetails.__doc__)

print("Exception can be handle in program/script/application")
print("Error cannot be handle in program/script/application because we are using rule of python language to writing the script/program/application")
print("Python provides four blocks to handle the exception: try,except,else,finally. Compulsory block are: try,except. Optional block are: else,finally")

import sys
try:
    n1 = 10
    n2 = 0
    resultOfDiv = n1/n2
# except Exception as e:
#    print("Exception is occurred:",e, ", exception name is:",e.__class__)
except:
    print("Exception is occurred:", sys.exc_info())
else:
    print("Else block part is executed")
finally:
    print("Finally block part is executed")


try:
    n1 = 10
    if n1<=10:
        raise ValueError
except ValueError:
    print("Exception is occurred and Entered number is less than 10")
finally:
    print("Finally block part is executed")


class InvalidNumberException(Exception):
    def __init__(self, msg):
        print("User define class Exception is occurred")

try:
    n1 = 1
    if n1==1:
        raise InvalidNumberException("Msg")
    else:
        print("Valid number")
except Exception as e:
    print("Exception is occurred and Entered number is less than 10: ", e)
finally:
    print("Finally block part is executed")

attempted = 0
class BalanceExceptionOccurred(Exception):
    def __init__(self, msg):
        print("User defined class: BalanceExceptionOccurred occurred")
class AttemptExceptionOccurred(Exception):
    def __init__(self, msg):
        print("User defined class: AttemptExceptionOccurred occurred")
def withdrawMoneyFrmAtmMachine():
    global attempted
    usrAtmCardPinFrmDB = 123456
    usrBalanceFrmDB = 10000
    usrEnteredAtmPin = int(input("Enter your card pin-number"))
    try:
        if usrEnteredAtmPin == usrAtmCardPinFrmDB:
            usrEnteredFloatAmt = float(input("Enter withdrawal amount-number"))
            if usrEnteredFloatAmt>0:
                tmpBalAmt = usrBalanceFrmDB - usrEnteredFloatAmt
                if tmpBalAmt>0 and tmpBalAmt>1000:
                    attempted = attempted + 1
                    usrBalanceFrmDB = usrBalanceFrmDB - usrEnteredFloatAmt
                    print(f"Amount Rs:{usrEnteredFloatAmt} is withdrawn successfully and Current-Balance:{usrBalanceFrmDB}")
                    isUsrWishToContinue = str(input("Do you wish to continue Y/N?"))
                    if isUsrWishToContinue == "Y":
                        withdrawMoneyFrmAtmMachine()
                    else:
                        print("Thanks for visiting ATM")
                else:
                    raise BalanceExceptionOccurred("Insufficient Balance in Bank")
            else:
                print("Invalid amount is entered")
                withdrawMoneyFrmAtmMachine()
        else:
            print("Entered pin is wrong.")
            withdrawMoneyFrmAtmMachine()
    except Exception as e:
        print("Exception is occurred in function withdrawMoneyFrmAtmMachine and error-msg:", e)

# withdrawMoneyFrmAtmMachine()

print("Assert exception/statement")

assert 100>20, "Assert exception occurred"

print("File Handling Concept")
print("open() return file-handler/file-pointer")
print("Default mode is read()")
print("After program execution, python garbage collector automatically destroy opened file object from memory")
print("If opened file work is done then must be closed by program itself")

#f = open("file_resources/f1.txt", "w")
#f.write("Hello Chirag")
#f.close()

f = open("file_resources/test1.txt", mode='r', buffering=10, encoding="utf-8")
print("File-Inbuilt-Attributes are as follows:")
print("File-Name:", f.name)
print("File-Mode:", f.mode)
print("File-Encoding:", f.encoding)
print("File-Buffering:", f.buffer)
print("File-Size:", f.__sizeof__())
print("Is File-Closed:", f.closed)
print("File-Inbuilt-Methods are as follows:")
print("Is File-Readable:", f.readable())
print("Is File-Writeable:", f.writable())
import os
print("Is File-Exists:", os.path.isfile("file_resources/test1.txt"))
print("os.path.isfile(gvnFilePathWithNameVariable) method belong to path module and path module is part of os module")
print("Three ways of file-closing concepts are: Normal, Exception-Handling, With statement")
print("Two types of modes: text and binary mode")
print("Three types of read method in file are: read(), readline(), readlines()")
print("f.read() return all file-data at once into string format of text file")
print("f.read(2/3/5/10) return characters of file-data of given size of text file")
print("f.readline() read a line of string from the file-data and return the string")
print("f.readline(2/3/4/6) read a given-character-size of string from the file-data and return the string")
print("f.readlines() return a list[] of file-read-eachlinestring from the file-data")
print("read file-data using for-loop. Example: list[openFileObj]")
print("f.tell() return the current-cursor-current-position of the file")
print("f.seek(gvnCursorPosition) this method set the cursor-position in the file")
print('mode=w means remove existing-file-all-data and overwrite the new-file-data from the beginning position')
print('mode=w means file not exists then its create new one')
print("f.write(user-given-string-data) writing-data into the file")
print("f.writelines()")
with open("file_resources/test1.txt", mode="w") as fileObj:
    fileObj.write("Hello ChiragTest1\n")
    fileObj.write("Hello ChiragTest2\n")
    fileObj.write("Hello ChiragTest3\n")
    fileObj.writelines(["Hello ChiragTest4\n", "Hello ChiragTest5\n"])
with open("file_resources/f1.txt", mode="r") as fileObj:
    #print(list(fileObj))
    #listOfLines = fileObj.readlines()
    #print(listOfLines)
    #print(fileObj.readline(), end="")
    #print(fileObj.readline())
    print(fileObj.read(3))
    print(fileObj.tell())
    print(fileObj.seek(1))
    print(fileObj.tell())
    #print(fileObj.read())
if f:
    print("File is opened")
f.close()

print("any(), all() concept")
list1 = [-1,'311', "hello"]
print(all(list1))

print("Logging concept")
print("There six level of loggings module are: debug:10, info:20, warning:30, error:40, critical:50, notset:0")
print("Functions in loggings module are: debug(), info(), warning(), error(), error(), critical(), exception()")
print("Logger default filemode=a means append-mode")
import logging as log
log.basicConfig(filename='file_resources/loggerTest1.txt',
                level=10,
                filemode='w',
                format="%(asctime)s:%(name)s:%(levelname)s:%(message)s:%(process)s:%(lineno)s",
                datefmt="%d/%m/%Y %H:%M:%S")
#log.basicConfig(level=20)
loggerObj = log.getLogger()
### logger-level-name:logger-name:logger-messages
log.debug("This is a debug messaging log")
log.info("This is a info messaging log")
log.warning("This is a warning messaging log")
log.error("This is a error messaging log")
log.critical("This is a critical messaging log")
log.exception("This is a exception messaging log")

# loggerObj = log.getLogger("Chirag")
# loggerObj = log.getLogger(sys.argv[0])
loggerObj = log.getLogger(__name__)
loggerObj.setLevel(10)
loggerObj.debug("This is a debug messaging log")
loggerObj.info("This is a info messaging log")

print("Pickling/Unpickling concept")
print("Pickling is also known as: Serialization,Marshalling,Flattening")
print("Pickling is used to transfer python objects from one-server into another")
print("Pickling file has any extension")
print("Pickling: Python-objects => Bytes-Streams")
print("Unpickling is also known as: Deserialization")
print("Unpickling: Bytes-Streams => Python-objects")
print("Python have inbuilt pickle module")
print("In pickle module have 4 functions")
print("dump(): py-object -> byte-streams (store into the file)")
print("dumps(): py-object -> byte-streams")
print("load(): byte-streams -> py-object (read from file)")
print("loads(): byte-streams -> py-object")
import pickle
list1 = ["Chirag", "Jain", 34]
bytesData1 = pickle.dumps(list1)
print(bytesData1)
dataPyObj = pickle.loads(bytesData1)
print(dataPyObj)
with open("file_resources/pickleTest1.xyz", "wb") as f:
    pickle.dump(list1, f)

with open("file_resources/pickleTest1.xyz", "rb") as f:
    dataPyObj = pickle.load(f)
    print("Data read from file:", dataPyObj)

import json
print("json module concept")
print("dumps(): no file creation. Convert into json-string")
print("dump(): create file. Convert into json-string")
print("loads(): does not read from file. json-string convert into dict")
print("load(): read from file. json-string convert into dict")
tmpJsonFormatStr1 = '{"name":"Chirag"}'
print(type(tmpJsonFormatStr1))
pyDictData1 = {"name":"Chirag", "age":None, 'isMarried':False}
jsonData1 = json.dumps(pyDictData1)
print("Py-Dict into Json-String:", jsonData1)
print("Json-String into Py-Dict:", json.loads(jsonData1))

print("Memory Management")
print("Two types of memory mgmt are: Allocation and De-allocation")
print("In python memory mgmt is totally internal automatically handled")
print("In python memory mgmt two scripts are there: Python Memory Manager (Allocating Memory), Python Garbage Collector (De-allocating Memory)")
print("Two types of memory allocation: Stack/Static, Heap/Dynamic")
print("Stack memory allocation can be accessed directly, it is slow, allocation memory at a compiler time")
print("In stack memory allocation doing for: global references, variable-name, function-name, func-call()")
print("In heap memory allocation doing for: actual-values, objects")
print("Stack memory allocation can be accessed in-directly means references, it is fast, allocation memory at a interpreter time")
print("Garbage collection automatically remove those objects having no references/tag")
print("Garbage collection use two algorithm internally for removing objects: Reference Counting, Tracing")
print("Reference Counting Algorithm: Python keep tracking of references-name by incrementing/decrementing value into key[ref-count]. If key[ref-count]=0 then remove from memory allocation")
print("Example1:")
x = 10
y = 10
print("Traces Algorithm: No need to read about this concept")

print("Iterator Concept:")
print("Iteration means its a process visiting each element in the container")
print("Iterator means a pointer for picking a element for further processing from the container")
print("Iterable means container")
print("range() use internally iter concept")
list1 = [10,20,30] # have only __iter__
# iter_obj = list1.__iter__()
iter_obj = iter(list1) # iter_obj always remember prev-element and iter_obj have __iter__ and __next__
print(iter_obj)
print(type(iter_obj))
print(next(iter_obj))
# print(iter_obj.__next())
for eachEle in iter_obj:
    print("Each Ele:", eachEle)

def meraCustomForLoop(iterable):
    iter_obj = iter(iterable)
    try:
        while True:
            print(next(iter_obj))
    except Exception as e:
        print("Exception occurred")
list1 = [10, 20, 30]
meraCustomForLoop(list1)

class PowerOfTwo():
    def __init__(self, maxLimit):
        self.maxLimit = maxLimit
        self.currentValue = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.currentValue < self.maxLimit:
            result = self.currentValue
            self.currentValue = self.currentValue*2
            return result
        else:
            #raise StopIteration
            return 0
iter_obj = PowerOfTwo(16)
print(next(iter_obj))
print(next(iter_obj))
print(next(iter_obj))
print(next(iter_obj))

print("Generator concept:")
print("Simple ways of creating iterators")
print("Generator: input-parameter is not mandatory and return generator-object and produce one-value at a time")
print("yield keyword is known as generator function")

def myOwnGenerator():
    yield "Hello Generator Msg1"
    yield "Hello Generator Msg2"
    yield "Hello Generator Msg3"
genObj = myOwnGenerator()
#print(next(genObj))
#print(next(genObj))
for eachEle in genObj:
    print(eachEle)

def countDownTime(num):
    print("Countdown started...")
    while num>0:
        yield num
        num = num -1
genObj = countDownTime(5)
for eachEle in genObj:
    print(eachEle)

genObj = (i*i for i in range(1,6))
print(type(genObj))
for eachEle in genObj:
    print(eachEle)

def filteredEvnNum(numList):
    for eachNum in numList:
        if eachNum%2==0:
            yield eachNum

def squaredEvnNum(numList):
    for eachNum in numList:
        yield eachNum*eachNum

def summationNum(numList):
    total = 0
    for eachNum in numList:
        total = total + eachNum
    yield total

numList = [1,2,3,4]
filteredEvnNumGenObj = filteredEvnNum(numList)
squaredEvnNumGenObj = squaredEvnNum(filteredEvnNumGenObj)
summationNumGenObj = summationNum(squaredEvnNumGenObj)
print("Sum:", next(summationNumGenObj))

print("Multithreading and Multitasking concept:")
print("Multitasking means executing multiple tasks at a same time")
print("Two types of multitasking are: Process based, Thread based")
print("Process based multitask means each task is an independent program/process/application/software. Used in OS level")
print("Thread based multitask means each task is an independent thread (Separate part of single program/application/software). Used in programmatic level")
print("What is Thread?")
print("A thread is an operating system object that executes instruction/program")
print("A thread is a separate flow of execution in program")
print("Thread: Represent task/sub-program")
print("Each program have main-thread object that is OS-Object")
print("Python provides built-in threading module")
print("What is Main-Thread?")
print("When the run button clicks, Python interpreter starts and request OS for creating one-thread called as Main-Thread. Main-Thread is created by PVM(Python Virtual Machine)")
import threading
print(threading.current_thread())
print(threading.current_thread().name)
print(threading.current_thread().ident)
print(threading.current_thread().is_alive())
print("Two ways to create thread: using thread-class, by extending thread-class (Parent-Child-Class concept)")
from threading import Thread, current_thread
def display(n, msg):
    print("T1 thread details:", current_thread().ident)
    for i in range(1, n):
        print(f"Current-I: {i}, Msg:{msg}")
# t1 = Thread(target=display, args=(5, "Hello Thread")) # If non-keyword-args is there then must be passed in tuple
t1 = Thread(target=display, kwargs={"n" : 6, "msg" : "Hello Thread"}) # If keyword-args is there then must be passed in dict
#t1.start()

# Below given code is executing by main-thread
print()
for i in range(1, 5):
    print(f"Current-I: {i}, Msg:Welcome")


class Example:
    def display(self, n):
        for i in range(n):
            print(f"Current-I: {i}, Msg:Class-Example-DisplayFunc()")
e1 = Example()
t1 = Thread(target=e1.display, args=(11,))
#t1.start()

for i in range(1, 5):
    print(f"Current-I: {i}, Msg-Main-Thread:Welcome")


from time import sleep
videos = ["Python", "C++", "Java"]
class MyThread(Thread):
    def __init__(self, serverType):
        print("MyThread class constructor is called")
        self.serverType = serverType
        self.countOfVideoUploaded = 0
        super().__init__()
    def run(self):
        for vId in videos:
            print(f"Videos:{vId} is uploading on server:{self.serverType}")
            #sleep(1)
            print(f"Videos:{vId} is uploaded on server:{self.serverType}")
            self.countOfVideoUploaded = self.countOfVideoUploaded + 1
myT1 = MyThread("AWS")
#myT1.start()
print("Count of total video uploaded by thread:", myT1.countOfVideoUploaded)

for i in range(1, 5):
    print(f"Current-I: {i}, Msg-Main-Thread:Welcome")

from threading import Thread
def display():
    for i in range(6):
        print(f"Display i:{i}")
def show():
    for i in range(6):
        print(f"Show i:{i}")
t1 = Thread(target=display)
t2 = Thread(target=show)
t1.name = "CJ-Thread-1"
t1.setName("CJ-Thread-1")
# print(t1.name)

#sleep(5)
print("Two types of thread identifiers:")
print("Thread identifier is allocated at the time of python-process")
print("Thread identifier is allocated by the python interpreter")
print("Thread identifier is read-only positive integer and unique in python-process")
print("Thread identifier is assigned after starting(start()) the thread")
print("Thread identifier is stored into the instances variable of thread-object. Key: ident")
print("Native identifier is allocated from the OS")
print("Native identifier is assigned after starting(start()) the thread")
print("Native identifier is stored into the instances variable of thread-object. Key: native_id")
print("Native identifier is allocated by the python interpreter")
print("Native identifier is read-only positive integer and unique in python-process")
print("Inbuilt thread functions:")
from threading import Thread, main_thread, active_count, enumerate, get_native_id
def display():
    print("Main-Thread-Details-Inside-DisplayFun: ", main_thread())
    print("Native-ID-Of-T1-Thread-Inside-DisplayFun: ", get_native_id())
    for i in range(3):
        print(f"Display-I:{i}")
t1 = Thread(target=display)
print(t1.is_alive())
#t1.start()
print(t1.is_alive())
print(active_count())
print("Active-Running-Thread-Lists:", enumerate())
print("Native-ID-Of-Main-Thread-Inside: ", get_native_id())

print("join() thread concepts:")
print("If a thread wants to wait for some other thread, then we should go for join method")
print("Race condition: a bug in concurrency programming")
print("Race condition is a bug generated when you do multithreading. It occurs because two or more threads tries to update the same variable and result is unreliable output")
print("Thread synchronization techniques: Locks, R-Locks, Semaphores")
print("Locking in Thread concept:")
print("Lock class is available in threading module and return lock class object")
print("Lock class have two methods: acquire(blocking=True, timeout=-1), release()")
from threading import *
from time import sleep
myLockObj = Lock()
def task(myLockObj):
    print('Lock() object details:', myLockObj)
    myLockObj.acquire()
    for i in range(6):
        curThreadName = current_thread().name
        print(f"Thread-Name:{curThreadName}, I:{i}")
    sleep(3)
    myLockObj.release()

t1 = Thread(target=task, args=(myLockObj,))
t2 = Thread(target=task, args=(myLockObj,))
#t1.start()
#t2.start()

print("R-Lock is modified version of Lock()")
print("R-Lock object can be create from RLock class")
print("Can acquire() lock multiple times")
from threading import *
from time import sleep
myLockObj = RLock()
def task(myLockObj):
    print('RLock() object details:', myLockObj)
    myLockObj.acquire()
    myLockObj.acquire()
    for i in range(6):
        curThreadName = current_thread().name
        print(f"RLock-Concept-Thread-Name:{curThreadName}, I:{i}")
    sleep(3)
    myLockObj.release()
    myLockObj.release()

t1 = Thread(target=task, args=(myLockObj,))
t2 = Thread(target=task, args=(myLockObj,))
#t1.start()
#t2.start()

print("Semaphore thread allow execute at at time max-3-thread")
print("Semaphore can be used to limit the access to the shared resources with limited capacity")
print("Create an object from Semaphore class")
from threading import *
from time import sleep
myLockObj = Semaphore(3)
#myLockObj = Semaphore(1) ## default value=1
def task(myLockObj):
    print('Semaphore() object details:', myLockObj)
    myLockObj.acquire()
    for i in range(6):
        curThreadName = current_thread().name
        print(f"SemaphoreLock-Concept-Thread-Name:{curThreadName}, I:{i}")
    sleep(3)
    myLockObj.release()

t1 = Thread(target=task, args=(myLockObj,))
t2 = Thread(target=task, args=(myLockObj,))
t3 = Thread(target=task, args=(myLockObj,))
t4 = Thread(target=task, args=(myLockObj,))
t5 = Thread(target=task, args=(myLockObj,))
#t1.start()
#t2.start()
#t3.start()
#t4.start()
#t5.start()

print("If exception is occurred in one custom-thread then not impact on main-thread and other threads. Its just impact on current-running-thread")
print("If exception is occurred in any custom-thread then the interpreter call threading.excepthook() with one-argument i.e tuple with 4-arguments: exception-class-name, exception-msg, trace-object, thread-name")
print("If exception is occurred in main-thread then the interpreter call sys.excepthook() with one-argument i.e tuple with 4-arguments: exception-class-name, exception-msg, trace-object, thread-name")
from threading import *
from time import sleep
myLockObj = Semaphore(1)
def customExceptionHandlingForAnyTypeOfLockThread(argsTuple):
    print("Exception handled by customExceptionHandlingForAnyTypeOfLockThread:", argsTuple)
def task(myLockObj):
    print('Semaphore() object details:', myLockObj)
    myLockObj.acquire()
    for i in range(6):
        curThreadName = current_thread().name1
        print(f"SemaphoreLock-Concept-Thread-Name:{curThreadName}, I:{i}")
    sleep(3)
    myLockObj.release()

threading.excepthook=customExceptionHandlingForAnyTypeOfLockThread
t1 = Thread(target=task, args=(myLockObj,))
#t1.start()

print("Lifecycle of thread in python")
print("Main-Thread work is to create custom-thread if user specify in program")
print("Thread communication in python")
print("Thread communicate with each other via signals")
print("Three ways: event-object, condition-object, queue-module")
print("Thread communication via event-objects can be two between two thread only via event-object of Event-Class")
print("key: flag=False/True")
print("set() method of event-class. Its use to set the value of key: flag")
print("reset() method of event-class. Its use to reset the value of key: flag")
print("is_set() method of event-class. Its return True if key:Flag=True only else False")
print("wait([timeout=-1]) is method of event-class")
from threading import *
from time import sleep
evntObj = threading.Event()
def startGameTask():
    print("Game is started...")
    sleep(3)
    evntObj.set()
def endGameTask():
    evntObj.wait()
    if evntObj.is_set():
        print("Game is ended...")
t1 = Thread(target=startGameTask)
t2 = Thread(target=endGameTask)
#t1.start()
#t2.start()

#sleep(5)
from threading import *
from time import sleep
evntObj = threading.Event()
def lightSwitch():
    while True:
        print("Light is green...")
        evntObj.set()
        sleep(5)
        print("Light is red...")
        evntObj.clear()
        sleep(5)
def trafficMsg():
    evntObj.wait()
    while evntObj.is_set():
        print("You can go...")
        sleep(0.5)
        evntObj.wait()
t1 = Thread(target=lightSwitch)
t2 = Thread(target=trafficMsg)
#t1.start()
#t2.start()

#sleep(5)
print("Thread communication via condition-objects can be between two+ thread only via condition-object of Condition-Class")
print("key: flag=False/True")
print("acquire(), release(), wait(), notify(), notify_all()")
from threading import *
from time import sleep
def writeTemperatureInTxtFile():
    con.acquire()
    with open("file_resources/temperatureDataTest1.txt", "w") as fileObj:
        daysList =  ["Monday", "Tuesday"]
        for eachDay in daysList:
            tempStr = input(f"Enter temperature for {eachDay}: ")
            fileObj.write(tempStr+"\n")
    con.notify_all()
    con.release()
def getMaxTemperatureFrmTxtFile():
    con.acquire()
    con.wait(timeout=0)
    with open("file_resources/temperatureDataTest1.txt", "r") as fileObj:
        allTempDataList = fileObj.readlines()
        print(allTempDataList30)
        maxTempStr = allTempDataList[0]
    print(f"Max-Temperature:{maxTempStr}")
    con.release()

con = threading.Condition()
t1 = Thread(target=writeTemperatureInTxtFile)
t2 = Thread(target=getMaxTemperatureFrmTxtFile)
#t3 = Thread(target=getAvgTemperatureFrmTxtFile)
#t1.start()
#t2.start()
#t3.start()

#sleep(5)
print("Queue concept in threading:")
print("Create queue object from Queue class")
print("put(item, block=True), get()")
from threading import *
from queue import Queue
from time import sleep
def produceData(myQue):
    numOfStud = int(input("Enter number of students: "))
    for eachStudIndx in range(numOfStud):
        eachStudMarks = input("Enter student-marks: ")
        myQue.put(eachStudMarks)
    myQue.put(None)
def consumeData(myQue):
    while True:
        eachStudMarks = myQue.get()
        if eachStudMarks == None:
            break
        print("Got Student Marks:", eachStudMarks)

myQue = Queue()
t1 = Thread(target=produceData, args=(myQue,))
t2 = Thread(target=consumeData, args=(myQue,))
#t1.start()
#t2.start()

print("dameon thread is supportive threads for non-dameon thread. Thread can be identify as daemon by key: damenon=true")
print("If all non-dameon thread is work done then dameon thread auto closed/destroy")
print("Dameon thread config can be done before starting thread only")
print("Main-Thread is non-dameon thread")

print("Timer object concept:")
print("Timer object can be created of Timer class from threading module")
print("Timer object")
import threading
def timerTask1():
    for i in range(1,5):
        print(f"Timer Task I:{i}")
timerObj = threading.Timer(10, timerTask1)
#timerObj.start()

print("Barrier Object Concept:")
print("Allow threads to wait for each other at a specific point in their execution before proceeding further")
import threading
numOfPlayers = 2
barrierObj = threading.Barrier(numOfPlayers)
def playerTask(name):
    print(f"{name} is started..")
    for i in range(5):
        sleep(1)
        print(f"{name} is playing..")
    barrierObj.wait()
    print(f"Sending winning amount to {name}..")

playersList = ["CJ", "DJ"]
for eachPlayerName in playersList:
    t1 = threading.Thread(target=playerTask, args=(eachPlayerName,))
    #t1.start()

print("Time Module Concept:")
print("Epoch: Is often used as reference starting point to calculate time-interval OR timestamps")
import time
print("time(no-arg): return current-time in seconds/timestamps")
print("time(no-args):", time.time())
print("sleep(num-of-seconds): suspends the execution of the current-thread for specified number of seconds")
#print("sleep(num-of-seconds):", time.sleep(2))
print("ctime(timestamp-optional-args): converts a timestamp into human-readable representing the local time")
print("ctime(timestamp-optional-args):", time.ctime(time.time()))
print("gmtime(timestamp-optional-args): converts a timestamp into struct-time object representing UTC time and local time respectively")
print("gmtime(timestamp-optional-args):", time.gmtime(time.time()))
print("gmtime(timestamp-optional-args):", time.gmtime(time.time()).tm_year)
print("localtime(timestamp-optional-args): converts a timestamp into struct-time object representing UTC time and local time respectively")
print("localtime(timestamp-optional-args):", time.localtime(time.time()))
print("localtime(timestamp-optional-args):", time.localtime(time.time()).tm_year)
print("strftime(format-code, struct-time-object): converts struct-time object into format string")
print("strftime(format-code, struct-time-object):", time.strftime("%Y-%m-%d %H:%M:%S %p", time.localtime()))
print("strptime(human-readable-time-string, format-string): converts format-time-string into struct-time object")
print("strptime(human-readable-time-string, format-string):", time.strptime("2025-06-05 13:10:10 PM","%Y-%m-%d %H:%M:%S %p"))
print("monotonic(): to get correct time")
print("monotonic():", time.monotonic())

print("Datetime Module Concept:")
print("Datetime module has multiple classes and main-classes are: datetime, timedelta, date, time")
import datetime
dateTimeObj = datetime.datetime(2025, 6, 6, 17, 0, 0) # year, month, day, hour, minute, seconds
print(type(dateTimeObj))
print(dateTimeObj)
print("Current-Date-Time datetime.datetime.now():", datetime.datetime.now())
print("Get-Year from Date-Time datetime.datetime.now().year:", datetime.datetime.now().year)
print("Get-Month from Date-Time datetime.datetime.now().month:", datetime.datetime.now().month)
print("Date-Time-Object to String-DateTime, (datetime.datetime.now()).strftime('%Y-%m-%d'):", (datetime.datetime.now()).strftime("%m-%Y-%d"))
print("String-DateTime to Date-Time-Object, (datetime.datetime.now()).strptime('%Y-%m-%d'):", (datetime.datetime.now()).strptime("2025-06-06", "%Y-%m-%d"))
print("Get-Date from date-time:", datetime.datetime.now().date())
print("Get-Time from date-time:", datetime.datetime.now().time())
print("Date-Class concept:")
print("Current-Date from date-class:", datetime.date.today())
print("Date from date-class:", datetime.date(2025, 6, 1))
print("Year from date-class:", datetime.date(2025, 6, 1).year)
print("Date-Object to String-Date, (datetime.date.today()).strftime('%Y-%m-%d'):", (datetime.date.today()).strftime("%m-%Y-%d"))

print("Timedelta-Class concept:")
print("datetime.timedelta(): ", datetime.timedelta())
print("datetime.timedelta(days=4): ", datetime.timedelta(days=4))
dateTimeObj = datetime.datetime(2025,6,6,18,0,0)
print("Datetime: ", dateTimeObj)
print("Adding two days into date-time-obj:", dateTimeObj+datetime.timedelta(days=2))
print("Subtract two days into date-time-obj:", dateTimeObj-datetime.timedelta(days=2))
print("Subtract two days into date-time-obj:", dateTimeObj+datetime.timedelta(days=-2))
print("Adding 25hours into date-time-obj:", dateTimeObj+datetime.timedelta(hours=25))

print("PDBC: Python Database Connectivity")
print("mysql.connector: mysql is module and connector is submodule")
import mysql.connector
dbConfigObj = {
    "user" :"dgdb", "password" : "c",
    "host" : "localhost", "port" : 3306,
    "database" : "BASIC_PYTHON_TUTORIAL"
}
dbConObj = False
try:

    dbConObj = mysql.connector.connect(**dbConfigObj)
    print("DbConObj:", dbConObj)
    print("Is DB-Connected:", dbConObj.is_connected())

    cursorObj = dbConObj.cursor(prepared=True)

    #creating db query
    # cursorObj.execute("CREATE DATABASE BASIC_PYTHON_TUTORIAL")

    #showing db query
    # cursorObj.execute("SHOW DATABASES")
    # for eachRowTuple in cursorObj:
    #    print(f"Each-Db-Name:{eachRowTuple[0]}")

    # cursorObj.execute("USE BASIC_PYTHON_TUTORIAL")

    # creating table query
    # cursorObj.execute("CREATE TABLE IF NOT EXISTS TUTORIAL1 (id INT PRIMARY KEY, name VARCHAR(200) NOT NULL)")

    # describe table query
    # cursorObj.execute("DESC TUTORIAL1")
    # for eachRowTuple in cursorObj:
    #    print(eachRowTuple)

    # inserting record into table query
    #cursorObj.execute("INSERT INTO TUTORIAL1 (name) VALUES ('test1')")
    #print(f"Total rows inserted into table: TUTORIAL1 is: {cursorObj.rowcount}")
    #dbConObj.commit()

    # inserting record into table query
    # don't use prepared-statement when keyword-argument is use
    # use prepare-statement when positional-argument is use
    #cursorObj.execute("INSERT INTO TUTORIAL1 (name) VALUES (%(name)s)", {'name' : "CJ101"})
    #print(f"Total rows inserted into table: TUTORIAL1 is: {cursorObj.rowcount}")
    #dbConObj.commit()

    # updating record into table query
    #cursorObj.execute("UPDATE TUTORIAL1 SET name='test111' WHERE 1 AND name='test1'")
    #print(f"Total rows updated into table: TUTORIAL1 is: {cursorObj.rowcount}")
    #dbConObj.commit()

    # updating record into table query
    # don't use prepared-statement when keyword-argument is use
    # use prepare-statement when positional-argument is use
    #cursorObj.execute("UPDATE TUTORIAL1 SET name=%s WHERE 1 AND name=%s", ('test1000', 'test111'))
    #print(f"Total rows updated into table: TUTORIAL1 is: {cursorObj.rowcount}")
    #dbConObj.commit()

    # deleting record from table query
    #cursorObj.execute("DELETE FROM TUTORIAL1 WHERE 1 AND name='test2'")
    #print(f"Total rows removed from table: TUTORIAL1 is: {cursorObj.rowcount}")

    # fetchall() record from table query
    cursorObj.execute("SELECT * FROM TUTORIAL1 WHERE 1")
    allRowTupleInList1 = cursorObj.fetchall()
    for eachRowTuple in allRowTupleInList1:
        print("Each-Row-Record-Via-fetchall()-Method:", eachRowTuple)

    # fetchone() record from table query
    #cursorObj.execute("SELECT * FROM TUTORIAL1 WHERE 1")
    #fetchedSingleRowTupleAtTime = cursorObj.fetchone()
    #print("Single-Row-Record-allRowTupleInList1-Via-fetchone()-Method:", fetchedSingleRowTupleAtTime)

    # fetchmany(numberOfRecordToFetch) record from table query
    cursorObj.execute("SELECT * FROM TUTORIAL1 WHERE 1")
    allRowTupleInList2 = cursorObj.fetchmany(2)
    for eachRowTuple in allRowTupleInList2:
        print("Each-Row-Record-Via-fetchmany(numberOfRecordToFetch)-Method:", eachRowTuple)


    cursorObj.close()
    dbConObj.commit()

except Exception as e:
    print("Exception occurred while connecting to db:", e)
    dbConObj.rollback()

print("Package concept in python:")
print("Package is a way to organize related modules into a directory hierarchy")
print("Package directory name must be first letter capital for convinence purpose only and its not strict rule")
print("module file name must be lowercase for convinence purpose only and its not strict rule")
print("__init__.py this file make directory as package")
print("This file: __init__.py make distinguish between a package directory and a regular directory")
print("This file: __init__.py can be empty OR you can write some initialization code as per your choice")
print("Creating python package steps:")
print("Step1: create the directory structure")
print("Step2: define the module")
print("Step3: import module in your code")

#import my_package.sub_package.math_operations as e
#print(e.add(2,2))
#print(e.subtract(5,2))

#from my_package.sub_package.math_operations import *
#print("statsX:", statsX)
#print("Addition:", add(2,2))
#print("Subtraction:", subtract(5,2))

#from my_package.sub_package import *
#print("Subtraction:", math_operations.subtract(5,2))

print("No constant variable concept in python")
print("Four ways to define constant variable in python indirectly")
print("variable UPPERCASE convention E.g: BASESITEPATH")
print("Using a module-level-file variable. Means define all constant variable in .py-file")
print("Using the enum module")
from enum import Enum
class MyConstantVariable(Enum):
    PI = 3.14
    WEBPATH = "http"
print(MyConstantVariable.PI.value)
print(MyConstantVariable.WEBPATH.value)
print("Using private class-member")
class MyConstantVariable():
    __PI = 3.14
#print(MyConstantVariable.__PI)

print("Python Interview Question Answer")
data = {}
print(type(data))
print("Create empty dict eg data = {} : ", type({}))
print("Create empty set eg data = set() : ", type(set()))
print("Floor-Division eg 10//3 :", 10//3)
print("Floor-Division eg -10//3 :", -10//3)
print("Floor-Division eg 10.0//3 :", 10.0//3)
print("""Chirag, Jain\`s, \"Test1\" """)
print("Exponential eg 2**3**2 and same exponential is there than right to left association: ", 2**3**2)
print('"Python uses for \\n" newline"')
print("/\\/\\")
print("name=shantanu, print(name[2:8;-2): ", name[2:8:-2])
dict1 = {"CJ" : 1, "Jain" : 2, "CJ" : 1,}
print(len(dict1))
list1 = [1,2]
list2 = [3,4]
list3 = [5,6]
print(list(zip(list1, list2, list3)))
print("data = 2E3: ", 2E3)
print("data = 2e3: ", 2e3)

print("Regex in python")
print("Regex means regular-expression")
import re

print("There are many inbuilt-functions in re-module like: search(), match(), findall(), finditer(), split() etc...")

print("re.findall(pattern, data, flags=0), If matched is found then return list else None.")
text1 =  "The 2025-01-13 and 2025-06-08"
regexSearchStrPattern = r"\d{4}-\d{2}-\d{2}"
matchedAllList1 = re.findall(regexSearchStrPattern, text1)
print("matchedAllList1:", matchedAllList1)

print("re.search(pattern, data, flags=0), If matched is found then return match-object else None. Always search for first occurrence string in given string")
regexSearchStrPattern = r"pythoN"
text1 =  "The python and is-python"
matchedObj = re.search(regexSearchStrPattern, text1, re.IGNORECASE)
print(matchedObj)
if matchedObj:
    print("Match found via search()-method")
    print(matchedObj.group())
else:
    print("No match found via search()-method")


print("re.match(pattern, data, flags=0), If matched is found then return match-object else None. Always search for first occurrence string in given string at a begining level only")
regexSearchStrPattern = r"pythoN"
text1 =  "The python and is-python"
matchedObj = re.match(regexSearchStrPattern, text1, re.IGNORECASE)
print(matchedObj)
if matchedObj:
    print("Match found via match()-method")
    print(matchedObj.group())
else:
    print("No match found via match()-found")

print("re.compile(pattern, flag=0). It convert into regular expression object")
print("re.match(pattern, data, flags=0), If matched is found then return match-object else None. Always search for first occurrence string in given string at a begining level only")
regexSearchStrPattern = re.compile(r"pythoN", re.IGNORECASE)
text1 =  "python and is-python"
matchedObj = re.match(regexSearchStrPattern, text1)
print(matchedObj)
if matchedObj:
    print("Match found via match()-method")
    print(matchedObj.group())
else:
    print("No match found via match()-found")


print("re.finditer(pattern, data, flags=0), If matched is found then return iterator-object else None")
regexSearchStrPattern = re.compile(r"ab", re.IGNORECASE)
text1 =  "abaabaab"
iteratorObj = re.finditer(regexSearchStrPattern, text1)
print(iteratorObj)
if iteratorObj:
    print("Match found via finditer()-method")
    for eachMatchedObj in iteratorObj:
        print(eachMatchedObj)
        print(f"Match-String:{eachMatchedObj.group()}, at start-index:{eachMatchedObj.start()}, and ending-index:{eachMatchedObj.end()}")
else:
    print("No match found via finditer()-found")

print("Characters class concept in python")
print("Characters class means refer to set of characters")
print("^ means excluding when it use in character classes concept")
#regexSearchStrPattern = re.compile(r"[0-9]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"\d", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[a-z]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[tp]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[#$]", re.IGNORECASE)
regexSearchStrPattern = re.compile(r"[^a-z0-9]")
text1 =  "The price is $100."
matchedAllList1 = re.findall(regexSearchStrPattern, text1)
print(matchedAllList1)

print("Special sequences to represent common class character like as follows below")
print("[0-9] => \d means match any digits characters")
print("\D means match non-digits characters")
print("\w means match any word character (alphanumberic + underscore)")
print("\W means match any non-word")
print("\s means match any white-space-character (spaces, newlines, tab etc.)")
print("\S means match any non-white-space-character")
print("\\b means match a word boundary. To search any specific word in given string")
print("\\A means startswith")
print("\\Z means endswith")
print(". dot means match every character")
#regexSearchStrPattern = re.compile(r"[\d]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[\D]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[\w]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[\W]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[\s]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[\S]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"[\bprice\b]", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"\AThe", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"456.\Z", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r".", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"\.", re.IGNORECASE)
#regexSearchStrPattern = re.compile(r"\\w", re.IGNORECASE)
regexSearchStrPattern = re.compile(r"\\", re.IGNORECASE)
text1 =  "The .# \w 899 price122_22 is 123456."
matchedAllList1 = re.findall(regexSearchStrPattern, text1)
print(matchedAllList1)

print("Metacharacter/Symbol in python")
print(".(dot), + (plus), *")
print(".(dot): means match any character except new-line")
print(" +(plus): means character should repeat atleast one or more times")
print(" *(asterick): means character should repeat zero or more times")
#regexSearchStrPattern = re.compile(r".", re.IGNORECASE)
#text1 =  "i am shantanu"
#regexSearchStrPattern = re.compile(r".", re.IGNORECASE)
#text1 =  "hello\nworld"
#regexSearchStrPattern = re.compile(r"l+", re.IGNORECASE)
#text1 =  "hello\nworld"
#regexSearchStrPattern = re.compile(r"(ll+)", re.IGNORECASE)
#text1 =  "hello\nworld"
#regexSearchStrPattern = re.compile(r"\d{3}", re.IGNORECASE)
#text1 =  "90,20,34,333"
#regexSearchStrPattern = re.compile(r"\d+", re.IGNORECASE)
#text1 =  "90,20,34,ww333CC"
regexSearchStrPattern = re.compile(r"\w+@\w+\.\w+", re.IGNORECASE)
text1 =  "CJ email is: cjain9975@gmail.com"
matchedAllList1 = re.findall(regexSearchStrPattern, text1)
print(matchedAllList1)

print("^ symbol check only matches when it appears in beginning of given text. If not used in character classes concept")
print("$ symbol check only matches when it endswith in the given string")
print("? symbol specifies that the preceding character or group is optional")
print("| symbol allowing you to specify multiple patterns and matching anyone of them")
#regexSearchStrPattern = re.compile(r"\d{3}", re.MULTILINE)
#text1 =  """CJ 4222 sss 689"""
#regexSearchStrPattern = re.compile(r"colou?r", re.IGNORECASE)
#text1 =  "Colour is color text"
#regexSearchStrPattern = re.compile(r"\d{3}-?\d{3}-?\d{4}", re.IGNORECASE)
#text1 =  "997-596-7186, 9975967186"
regexSearchStrPattern = re.compile(r"cat|dog", re.IGNORECASE)
text1 =  "I love cat and dog"
matchedAllList1 = re.findall(regexSearchStrPattern, text1)
print(matchedAllList1)

print("flags in regex")
print("re.IGNORECASE, re.MULTILINE, re.DOTALL/re.S (including \\n), re.VERBOSE, re.ASCII")
print("re.VERBOSE/re.X:  means adding comment only in regex-expression-pattern and not used in searching. Syntax: (?#yourcomment)")
print("re.ASCII/re.A:  means return those characters who have ascii-numbers")
#regexSearchStrPattern = re.compile(r"cat|dog#addingCJComment", re.VERBOSE)
#text1 =  "I love cat and dog"
regexSearchStrPattern = re.compile(r"\b\w+\b", re.ASCII)
text1 =  "I love cat and dog, ~ % &"
matchedAllList1 = re.findall(regexSearchStrPattern, text1)
print(matchedAllList1)

print("Quantifiers means determines how often a preceeding regex can occur")
print('[^"] means non-empty characters finding')

#regexSearchStrPattern = re.compile(r"(\w+)@(\w+)\.(\w+)", re.IGNORECASE)
#text1 =  "CJ, cjain9975@gmail1.com, cjain9975@gmail2.com"
#regexSearchStrPattern = re.compile(r"https?://(?:www\.)?\w+\.\w+", re.IGNORECASE)
#text1 =  "https://www.e1.com, http://e2.com"
#regexSearchStrPattern = re.compile(r"^[a-zA-Z_][\w+_\.]+@[a-zA-Z]+\.\w+", re.IGNORECASE)
#text1 =  "cjain99752@gmail.com, cjain99751@gmail.com"
regexSearchStrPattern = re.compile(r"\s+", re.IGNORECASE)
text1 =  "cjain99752@gmail.com,   cjain99751@gmail.com  c  j d"
matchedAllList1 = re.sub(regexSearchStrPattern, ' ', text1)
print(matchedAllList1)

print("csv file concept")
import csv

with open("file_resources/test.csv", "r") as fileHandlerObj:

    #csvReaderDataObj = csv.reader(fileHandlerObj, delimiter=",")
    #print("csvReaderDataObj:", csvReaderDataObj)
    #for eachCsvRowDataAsList in csvReaderDataObj:
    #    print(eachCsvRowDataAsList)

    csvReaderDataObj = csv.DictReader(fileHandlerObj, delimiter=",")
    print("csvReaderDataObj:", csvReaderDataObj)
    for eachCsvRowDataAsDict in csvReaderDataObj:
        print(eachCsvRowDataAsDict)


print("Practice questions/quiz")
aTuple = (1, 'John', 1+3j, 14, "CJ")
print((aTuple[2:10]))
print(type(aTuple[2:10]))










































































































































































































































































































































































































































































































































































































































































































































