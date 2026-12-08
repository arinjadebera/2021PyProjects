# 1. Python Program to Print Hello world!
print('Hello world!')
# 2. Python Program to Add Two Numbers
m,n=2,3
print('Sum:', m + n)
# 3. Python Program to Find the Square Root
num = 4
print('Sqrt: ',num**0.5)
# 4. Python Program to Calculate the Area of a Triangle
base = 12
height = 24
print('Area: ', 0.5*base*height)
# 5. Python Program to Solve Quadratic Equation ax**2+bx+c=0
a = 1
b = 6
c = 8
print('Roots of Quadratic Equation:', (-b + (b**2 - 4*a*c)**0.5 )/2*a)
print('Roots of Quadratic Equation:', (-b - (b**2 - 4*a*c)**0.5 )/2*a)
# 6. Python Program to Swap Two Variables
q = 3
r = 2
swap = q
q = r
r = swap
print(q,r)

# 7. Python Program to Generate a Random Number
import random
print(random.randint(0,9))
# 8. Python Program to Convert Kilometers to Miles
km = 1
miles = 0.621371 * km
print('Miles:',miles)
# 9. Python Program to Convert Celsius To Fahrenheit
f = 112
c = (f-32)*5/9
print('celcius:',c)
# 10. Python Program to Check if a Number is Positive, Negative or 0
if num>0:
    print('Positive')
elif num<0:
    print('Negative')
else:
    print('Zero')