#divisable by a number or not 
a=int(input("Enter Number :"))
b=int (input ("Enter Number to be divided :"))
c=a/b
if a%b==0:
    print (a,"is divisable by ",b)
    print (a,"when it is divided by",b,"we get",c)
else :
    print (a,"is not divisable by ",b)
    print (a,"when it is divided by",b,"we get",c)

#divisable by a number or not using format
a=int(input("Enter Number :"))
b=int (input ("Enter Number to be divided :"))
c=a/b
if a%b==0:
    print ("{0} is divisable by {1}".format(a,b))
    print ("{0} when it is divided by {1} we get {2}".format(a,b,c))
else :
    print ("{0} is not divisable by {1}".format(a,b))
    print ("{0} when it is divided by {1} we get {2}".format(a,b,c))