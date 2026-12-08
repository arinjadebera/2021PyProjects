#nested loop discount 

print ("You are in a store purchasing some items... ")

a=int(input("Enter the 1st value : "))
b=int(input("Enter the 2nd value : "))
c=int(input("Enter the 3rd value : "))

totalAmount=a+b+c+d+e
if totalAmount>1000:
    print ("I will give 5% discount")
    discountAmount=totalAmount*5/100
    print ("the discount amount :",discountAmount)
    amountGiven=totalAmount-discountAmount
    print ("Amount Given : ",amountGiven)
    if totalAmount>1500:
        print ("I will give 10% discount")
        discountAmount=totalAmount*10/100
        print ("the discount amount :",discountAmount)
        amountGiven=totalAmount-discountAmount
        print ("Amount Given : ",amountGiven)
        if totalAmount>2000:
            print ("I will give 15% discount")
            discountAmount=totalAmount*15/100
            print ("the discount amount :",discountAmount)
            amountGiven=totalAmount-discountAmount
            print ("Amount Given : ",amountGiven)
else :
    print ("Sorry No discount")
      
print ("thank you for shoping")
#***************************************************************