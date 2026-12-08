#printing the multiples of numbers
def myNumber(s):
    print (" 1",s*1)
    print (" 2",s*2)
    print (" 3",s*3)
    print (" 4",s*4)
    print (" 5",s*5)
    
a=int(input("Enter Your number :")) 
if a<100:
    myNumber(a)
elif a<75:
    myNumber(a)
elif a<50:
    myNumber(a)
else:
    myNumber(a)