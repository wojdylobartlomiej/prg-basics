def f(p1,p2):
    wyn_p1=0
    wyn_p2=0
    for char in p1:
        if char=="A" or char=="K" or char=="Q"or char=="J" or char=="T":
            wyn_p1+=10
        else:
            wyn_p1+=int(char)
    for char in p2:
            if char=="A" or char=="K" or char=="Q"or char=="J" or char=="T":
                wyn_p2+=10
            else:
                wyn_p2+=int(char)
    if wyn_p1>=wyn_p2:
         return True
    else:
         return False 