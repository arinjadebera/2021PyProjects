# Tables
num=int(input("Enter Number:"))
for a in range (1,11):
    print (num, "x",a, "=",num*a)


#easy printing tables
for a in range (1,21):
    print (a)
    for b in range (1,11):
        print (a,"x",b,"=",a*b)

    
x=int (input ("Enter till which table to be printed : "))
for a in range (1,x):
    print ("****************",a)
    for b in range (1,11):
        print (a,"x",b,"=",a*b)


# tables 
x=int (input ("Enter till which table to be printed : "))
for a in range (1,x):
    print ("________________________________",a)
    for b in range (1,11):
        print (a,"x",b,"=",a*b)


#skipping value in table
b=int (input("Enter Table to be printed : "))
c=int (input("Enter which number to be skipped : "))
d=int (input("Enter How many multiples to be printed : "))
for a in range (1,11):
    if (a==c):
        continue 
    print (b,"x",a,"=",a*b)

