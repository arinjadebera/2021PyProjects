#grocery store
print ("You are in a fruit store and you want to buy some fruits")
itemsInStore=["apple","banana","cherry","dates","orange","grapes","papaya","strawberry","water melon","pineapple"]
print ("What fruit do you want to purchase ? ")
search=str(input("Enter fruit name :"))
inStock=False 

for x in itemsInStore:
    if x==search :
        inStock=True 
        print ("Yes.the it is stock.")
        break    

if inStock==False:
    print ("Sorry we are out of stock.")
    print ("We have the following items :")
    for x in itemsInStore :
        print (x)
    q=str(input("Do you have any other chooses ? :"))
    print ("Ok")

print ("Here you are. Thank You for shopping with us. Come again soon ")



#while loop
x=int (input("Enter till which number to be printed : "))
i=1
while (i<x):
    print (i)
    i=i+1
    
    
# Skipping multiples of numbers
x=int (input("Of what numbers do you want to skip?"))
a=1
b=1
while a<=100:
    if ((b%x)==0):
        b=b+1
    else:
        print (b)
        b=b+1
    a=a+1