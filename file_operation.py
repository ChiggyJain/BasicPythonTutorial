
print("Hello file-operation")

f_read=open("file_resources/f1.txt", "r")
f_write=open("file_resources/f2.txt", "a+")
# print("File read all content in one-short:", f_read.read())
for fileLine in f_read:
    if fileLine == "":
        continue
    print("File-Line-Content:", str(fileLine))
    print("File-Line-Content Length:", len(fileLine))
    print("File-Line-Content-Word-Count:", len(fileLine.split(" ")))
    f_write.write("\nLine:" + fileLine + ", Word-Count:" + str(len(fileLine.split(" "))))
f_read.close()
f_write.close()
print(f_write.closed)

with open("file_resources/f2.txt", "r") as with_f_open:
    print(with_f_open.read())
print(with_f_open.closed)