def compare(arr1,arr2):
    sprawdzacz=0
    i=0
    for i in range(len(arr1)):
        if arr1[i] != arr2[i]:
            return False 
    return True


arr12=[1,2,3,2]
arr13=[1,2,2,2]
print(compare(arr12,arr13))
            
    