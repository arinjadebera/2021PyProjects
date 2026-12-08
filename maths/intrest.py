principal=5000
rate=25
time=1
print ("amount required as loan",principal)
I=principal*rate*time/100

print ("interset is asked by the bank",I)
A=I+principal

print ("total amount to be paided",A)
if A<5000 :
    print("rate 10%")
elif A>5000 :
    print("rate 25% given")

a=4000
print ("amount paided in 1 year",a)
b=A-a
print ("amount which has to be paided",b)
print ("amount need to be paided is paided late so 5% icrease") 
C=b*100/50
print ("the increased amount that has to be paided",C)

#***************************************************************
principal=int(input ("Enter Principal amount : "))
rate=int(input ("Enter Rate : "))
time=int(input ("Enter Time : "))
print ("amount required as loan",principal)
I=principal*rate*time/100

print ("interset is asked by the bank",I)
A=I+principal

print ("total amount to be paided",A)
if A<5000 :
    print ("rate =",rate+10)
elif A>5000 :
    print("rate =",rate + 25 )

a=int(input ("amount paided in 1 year: "))
b=A-a
print ("amount which has to be paided",b)
print ("amount need to be paided is paided late so 5% icrease") 
C=b*100/50
print ("the increased amount that has to be paided",C)