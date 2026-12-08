# Swap Algorithm
def swapalgoithm (a,b):
    temp = a
    a = b 
    b = temp
    return a,b

NumA = int(input("Enter Number: "))
NumB = int(input("Enter Number: "))
output = swapalgoithm(NumA,NumB)
print(output)

# BubbleSort ALgorithm
def BubbleSort(num):
    swapped = True
    while swapped:
        swapped = False
        for x in range(0, len(num) - 1):
            if num[x] > num[x + 1]:
                num[x], num[x + 1] = num[x + 1], num[x] 
                swapped = True
    return num
list = []
while True:
    Value1 = int(input("Enter Number: "))
    list.append(Value1)
    Option = str.capitalize(input("Do you want to continue? (Yes/No): "))
    if Option in ("Yes", "No"):
        if (Option == "No"):
            break
    BubbleSort(list)
BubbleSort(list)
print (list)