
arr=[2, 3, 2, 5, 8, 1, 9, 8]

for i in arr:
    is_uniqe=True
    for j in arr:
        if i != j:
            is_uniqe=False
            break
    if is_uniqe== True:
        print(arr[i])
            



