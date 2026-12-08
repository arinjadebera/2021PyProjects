#Python Program to Check if a Number is Odd or Even
num = 3
if num%2 == 0:
    print('Even')
else:
    print('Odd')

#Python Program to Check Leap Year
year = 2022
if year%4 == 0:
    print('Leap year')
else:
    print('Not leap year')

#Python Program to Find the Largest Among Three Numbers
a = 5
b = 9
c = 3
if a>b and a>c:
    print(a,'is the greatest')
elif b>c and b>a:
    print(b,'is greatest')
else:
    print(c,'is the greatest')

#Python Program to Check Prime Number

if a >= 2:
    for i in range(2,a):
        if (a%i)==0:
            print(a,'is not a prime number')
            break
    else:
        print(a,'is a prime number')

#Python Program to Find the Factorial of a Number
num = 5
f = 1
for y in range(1, num+1):
    f = f*y
print(f)

#Python Program to Display the multiplication Table
num = 5
for x in range(1,11):
    print(num,'x', x,'=', num*x)

#Python Program to Check Armstrong Number
