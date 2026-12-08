#another Way

def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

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
            print ("The sum of", a,"and",b, "=",a+b) 
        elif Option == "B":
            print ("The difference of", a,"and",b,"=",a-b) 
        elif Option == "C":
            print ("The product of", a,"and",b, "=",a*b) 
        elif Option == "D":
            print ("The quotient of", a,"and",b, "=",a/b) 
        break
    else:
        print ("Wrong Input")



