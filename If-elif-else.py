
indian=["Samosa", "Wada Pav"]
italian=["Fried Rice", "Bhel"]
dish=input("Enter dish name: ")
if dish in indian:
    print('Entered dish is indian')
elif dish in italian:
    print('Entered dish is italian')
else:
    print("Don't know")
