num = int(input("Enter a number: "))  

if num>1:
    for x in range (2,num):
        if (num % x ) == 0:
            print ("{0} is Composite Number".format(num))
            break
    else:
        print ("{0} is Prime Number".format(num))
else:
    print ("{0} is Composite Number".format(num))


#Prime Number way 2
a=int(input("Enter till which prime number to be printed: "))
for num in range (1,a+1):
    if num>1:
        for x in range (2,num):
            if (num % x ) == 0:
                print ("{0} is Composite Number".format(num))
                break
        else:
            print ("{0} is Prime Number".format(num))
    else:
        print ("{0} is Composite Number".format(num))