def number(a,b):
    temp=a
    a=b
    b=temp
    return a,b

p=int(input("Enter 1st number: "))
q=int(input("Enter 2nd number: "))
x=number(p,q)
print ("Swap the places of {0} and {1} gives us {2}".format(p,q,x))

def swap(a,b):
    a, b = b, a
    return a, b
x = swap(5,2)
print(x)