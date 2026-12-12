arr1=[4,36,12,28,9,44,5]
arr2=[5,1,36]

for znak in range(len(arr1)):
    for znak2 in range(len(arr2)):
        if arr1[znak]!=arr2[znak2]:
            print(arr1[znak])