def f(fl,ll):
    with open("data.txt","r") as file:
        content=file.read()
        word=content.split()
        licznik=0
        for w in word:
            chuj=0          
            if w[0]==fl:
                chuj+=1
            if w[-1]==ll:
                chuj+=1
            if chuj==2:
                licznik+=1
            
    return licznik

print(f("w","d"))

    