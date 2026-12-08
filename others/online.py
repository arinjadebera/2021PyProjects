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