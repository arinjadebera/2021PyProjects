#profit & profit % #
a=54
b=62
c=48
d=69
e=37
total=a+b+c+d+e

if total>100:
    print ("total amount ",total )
    print ("I will increase 50 rupees ")
elif total<100 :
    print ("total amount ",total)
    print ("I will increase 100 rupees")

f=50
amount =total+f
print ("shopkeeper: I tell the total as ",amount)
print ("customer : The customer asks to give the amount as 300")
print ("shopkeeper: ok")

e=amount-20
print ("customer: amount is given by the customer",e)
g=e-total
print ("the amount of profit got by the shopkeeper",g)
h=amount-total
print ("if the customer didn't bargain he would have a profit of",h)
i=g*100/e
print ("the profit % =",i)


#loss & loss % 
print ("There is an item not sold for a long time ")
a=700
print ("it's cost is ",a)
b=250
print (" now the product is for ",b)
if b<700:
    print ("loss")
elif b>700:
    print ("profit")
else :
    print ("the cost remains same")
c=a-b
print ("he has a loss of ",c)
d=c*100/b 
print ("loss percent =",d)


