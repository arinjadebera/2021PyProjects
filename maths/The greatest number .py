#The greatest number among the 3
print ("How many numbers do you want to compare ? ")
compare=str(input("Enter the numbers you want to compare (2,3): "))
if compare in ("2","3"):
    if compare=="2":
        a=float(input("Enter First Number:"))
        b=float(input("Enter Second Number:"))
        if a>b:
            print ("The number {0} is greater than {1}".format(a,b))
        elif a<b:
            print ("The number {0} is less than {1}".format(a,b))
        else:
            print ("The number {0} is equal to {1}").format(a,b)
    elif compare=="3":
        a=float(input("Enter First Number:"))
        b=float(input("Enter Second Number:"))
        c=float(input("Enter Third Number : "))
        if a>b and a>c:
            print ("The number {0} is greater than {1} and {2}".format(a,b,c))
        elif b>a and c>b:
            print ("The number {0} is greater than {1} and {2}".format(b,a,c))
        elif c>a and c>b:
            print ("The number {0} is greater than {1} and {2}".format(c,a,b))
        else:
            print ("The number {0} is equal to {1} and {2}").format(a,b,c)



numbers=[]
d=0
while(True):
    if(d==numbers):
        print(" ")
    c=int(input("Enter value:"))
    nd=str(input("do you to add any number?"))
    numbers.append(c)
    if(nd=="n"):
        break

b=0
for a in numbers:
    if(a>b):
        b=a
    print("Max value:",b)
    break
