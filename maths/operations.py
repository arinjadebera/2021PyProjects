a=int (input ("Enter 1st value : "))
b=int (input ("Enter 2nd value : "))

if a > b :
    print ("a > b")
elif a < b :
    print ("a < b")
elif a == b:
    print ("a = b")
else :
    print ("a is not equal to be")



#all operations
a=int(input ("Enter first value :"))
b=int (input("Enter secoud  value :"))
c=int (input("enter third value :"))
addition=a+b+c
subtraction=a-b-c
multiplication=a*b*c
division=a/b/c
print ("addition:",addition)
print ("subtraction:",subtraction)
print ("multiplication:",multiplication)
print ("division:",division)    


#checking the correct answer additiom

a=int (input("Enter A Value : "))
b=int (input("Enter B Value : "))
x=int (input("Enter Added Value of A & B :"))

c=a+b

if c==x :
    print ("Excellent, your answer is correct")
elif c!=x:
    print ("Oops! your answer is wrong the correct answer is ",c)


#correct answer or not
a=int(input("the sum of first number "))
b=int(input("the sum of second number "))

total=a+b
print ("if 1 is added to the result then will it be the correct answer")
sum=total+1
if total==sum:
    print ("yes it is the correct answer")
elif total!= sum:
    print ("no it is not the correct answer")


#check whether a number is positive negative or zero
a=int (input("Enter interger number :"))
if a>0:
    print ("postive number")
elif a<0:
    print ("negative number")
else :
    print ("neither postive nor negative ")


#skipping a number
for a in range (1,11):
    if (a==5):
        continue 
    print (a)
