def bubbleSort(array):
   for i in range(len(array)):
        for j in range(0, len(array)-i-1):
            if array[j] > array[j+1] :
                array[j], array[j+1] = array[j+1], array[j]

array = ['t','u','t','o','r','i','a','l']
bubbleSort(array)
print ("Sorted arrayray is:",array)