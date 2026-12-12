def f(arr):
    all=sum(arr)
    
    unikalna=0
    chwilowa=0
    srednia=all/len(arr)
    for char in arr:
        chwilowa=char-srednia
        if char