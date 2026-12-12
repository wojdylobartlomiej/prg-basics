def bubblesort(arr):
    n=len(arr)
    n=int(n)
    i=0
    j=0
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp

    return arr
print(bubblesort([1,3,2,4,5,9,6,7]))