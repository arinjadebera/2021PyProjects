print("test")
#Display the square of the number up to a given integer
a=int(input("Enter till which square to be printed: "))
for x in range (1,a+1):
    square=(x**2)
    print ("The square of {0} is {1}".format(x,square))
#Display the cube of the number up to a given integer
a=int(input("Enter till which cube to be printed: "))
for x in range (1,a+1):
    cube=x**3
    print ("The cube of {0} is {1}".format(x,cube))
#Display a message “Done” after successful execution of for loop
for a in range (1,10):
    print (a)
print ("Done")
#Display numbers from -10 to -1 using for loop
for a in range (-10,0):
    print (a)
#Given a list, iterate it, and display numbers divisible by five, and if you find a number greater than 150, stop the loop iteration.
a=[]
while(True):
    c=int (input("Enter Value : "))
    ab=str(input ("Do you want to continue? "))
    a.append(c)
    if (ab=="n"):
        break
for x in a:
    if (x>150):
        break
    if (x%5==0):
        print (x)

#Print multiplication table of a given number
x=2
for a in range (1,11):
    print (a*x)
# Print First 10 natural numbers using while loop
a=0
while a <= 10:
    print (a)
    a += 1