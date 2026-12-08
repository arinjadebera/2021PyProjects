x=int (input("Of what numbers do you want to skip?"))
a=1
b=1
while a<=100:
    if ((b%x)==0):
        b=b+1
    else:
        print (b)
        b=b+1
    a=a+1
