

def f(array2D):
    return [sum(row) for row in array2D] == [sum(col) for col in zip(*array2D)]



print(f([[3, 7, 2], [4, 2, 5], [5, 2, 1]]))