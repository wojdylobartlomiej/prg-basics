def f(arr):
    for i in arr:
        licznik=0
        for j in arr:
            if i==j:
                licznik+=1
        if licznik==1:
            return i
                



def f2(arr):
    for i in arr:
        if arr.count(i)==1:
            return i

print(f2([7,7,7,7,2,7,7]))