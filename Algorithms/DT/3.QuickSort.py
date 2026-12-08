def partition(num, least, greatest):
    pivot=num[(least+greatest)//2]
    a= least-1
    b=greatest+1
    while True:
        a+=1
        while num[a] < pivot:
            a+=1
        b-=1
        while num[b] > pivot:
            b-=1
        if a >= b:
            return b
        num[a], num[b]=num[b], num[a]

def quickSort(num):
    def quick_sort(numbers, least, greatest):
        if least < greatest:
            splitIndex=partition(numbers, least, greatest)
            quick_sort(numbers, least, splitIndex)
            quick_sort(numbers, splitIndex + 1, greatest)
    quick_sort(num, 0, len(num)-1)

list=[]
while True:
    p=int(input("Enter Number: "))
    list.append(p)
    q=str(input("Do you want to continue? (Yes/No): "))
    if q in ("Yes","No"):
        if (q=="No"):
            break
quickSort(list)
print("The correct Ascending Order:",list)

def quickSort(arr):
   if len(arr)<=1:
       return arr
   pivot=arr[len(arr) // 2]   
   left=[x for x in arr if (x < pivot)]
   middle=[x for x in arr if (x == pivot)]
   right=[x for x in arr if (x > pivot)]
   return quickSort(left) + middle + quickSort(right)
print (quickSort([8,4,7,3,2,5,6,1,9]))
