Name=str(input("Enter The Name : "))

FindValue=str(input("Enter The Alphabet to be printed : "))

count=0

for a in Name:
    print(a)
    if (a==FindValue):
        count=count+1

print ("The total number of the letters : ",count)

#2nd Way
txt=str(input("Enter a sentence: "))
y=str(input("Enter which letter to count: "))
for a in (txt):
    x = txt.count(y)
    if x==1:
        print("The number of the letter \"{0}\" int the sentence is {1}.".format(y,x))
        break
    else:
        print("The number of the letter \"{0}\" int the sentence are {1}.".format(y,x))
        break

#3rd Way
txt=str(input("Enter a sentence: "))
y=str(input("Enter which letter to count: "))
for a in (txt):
    z = txt.index(y)
    if z==1:
        print("The number of the letter \"{0}\" int the sentence is {1}.".format(y,z))
        break
    else:
        print("The number of the letter \"{0}\" int the sentence are {1}.".format(y,z))
        break