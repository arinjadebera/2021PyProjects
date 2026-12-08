#1st Way
def bubble_sort(num):
    def swap(a,b):
        num[a], num[b]= num[b], num[a]
    no=len(num)
    swapped=True

    x=-1
    while swapped:
        swapped=False
        x=x+1
        for i in range(1,no-x):
            if num[i-1]>num[i]:
                swap(i-1,i)
                swapped=True
    return num

list=[]
while True:
    p=int(input("Enter Number: "))
    list.append(p)
    q=str(input("Do you want to continue? (Yes/No): "))
    if q in ("Yes","No"):
        if (q=="No"):
            break
        
bubble_sort(list)
print(list)

#Easy Way
def bubbleSort(num):
    swapped=True
    while swapped:
        swapped=False
        for x in range (0,len(num) - 1):
            if num[x]> num[x + 1]:
                num[x], num[x + 1] = num[x + 1], num[x]
                swapped=True
    return num
list=[]
while True:
    p=int(input("Enter Number: "))
    list.append(p)
    q=str(input("Do you want to continue? (Yes/No): "))
    if q in ("Yes","No"):
        if (q=="No"):
            break
    bubbleSort(list)

bubbleSort(list)
print(list)

#easy Way-(next line)
def bubbleSort(arr):
    swapped=True
    while swapped:
        swapped=False
        for a in range(0, len(arr) - 1):
            if arr[a]>arr[a + 1]:
                arr[a], arr[a + 1] = arr[a + 1], arr[a]
                swapped=True
    return arr
list=[]
while True:
    p=int(input("Enter Number: "))
    list.append(p)
    q=str(input("Do you want to continue? (Yes/No): "))
    if q in ("Yes","No"):
        if (q=="No"):
            break

bubble_sort(list)
print("The Ascending Order of the given numbers is:")
for x in list:
    print(x)
print(list)    

#1st Way
def bubble_sort(num):
    def swap(a,b):
        num[a], num[b]= num[b], num[a]
    no=len(num)
    swapped=True

    x=-1
    while swapped:
        swapped=False
        for x in range (0, no-1):
            if num[x]> num[x+1]:
                swap(x+1,x)
                swapped=True
    return num

list=[5,9,6,3,7]
bubble_sort(list)
print (list)