arr=["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
aktulane=""
for slowo in arr:
    if len(slowo)>len(aktulane):
        aktulane=slowo

print(aktulane)