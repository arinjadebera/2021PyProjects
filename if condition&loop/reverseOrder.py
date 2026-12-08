print("Can I show you something fun?")
YESorNO = input("Enter Yes/No : ")
if YESorNO.capitalize() == "Yes":
    var = input("Enter any sentence: ")
    reverseOrder = var[::-1]
    print (reverseOrder)
else:
    print("ok :( ") 