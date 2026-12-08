print ("This is an online calculator")
print ("A) Addition")
print ("B) Subtraction")
print ("C) Multiplication")
print ("D) Division")

while (True):
    Option=str(input("Select an Arithmetic Operation (A,B,C,D): "))
    if Option in ("A","B","C","D"):
        a=float(input("Enter First Number:"))
        b=float(input("Enter Second Number:"))
        if Option == "A":
            c=a+b
            print ("The sum of {0} and {1} = {2}".format(a,b,c)) 
        elif Option == "B":
            c=a-b
            print ("The difference of {0} and {1} = {2}".format(a,b,c))
        elif Option == "C":
            c=a*b
            print ("The product of {0} and {1} = {2}".format(a,b,c)) 
        elif Option == "D":
            c=a/b
            print ("The quoitent of {0} and {1} = {2}".format(a,b,c)) 
        else:
            print ("Invaild Input")
    ContinueFurther=str(input("Enter whether do you want to continue (Yes/No):"))
    if ContinueFurther in ("Yes","No"):
        if ContinueFurther == "Yes":
            continue 
        elif ContinueFurther == "No":
            break

