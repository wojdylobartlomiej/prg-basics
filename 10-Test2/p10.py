def f(arr):
    najmniejsza=max(arr)m, 
    for i in range(len(arr)):
        
        for j in range(len(arr)):
            if arr[i][j]<arr[i][j+1]:
                najmniejsza=arr[i][j]
            if i==j:
                return True
            else:
                return False
                