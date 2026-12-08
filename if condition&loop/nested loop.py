#nested if
a=int (input ("Enter Value : "))
b=int (input ("Enter Value : "))

if a>b:
    print ("the value is greater")
    if a==b:
        print ("the value is equal ")
        if a<=b :
            print ("the value is less than b")
        
# nested for 
x=int (input ("Enter till which table to be printed : "))
for a in range (1,x):
    print ("________________________________",a)
    if (a>5):
        break
    for b in range (1,11):
            print (a,"x",b,"=",a*b)
       