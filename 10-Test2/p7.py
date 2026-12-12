

def f(arr):
    ile=0
    for slowo in arr:
        if len(slowo)>=4 and len(slowo)<=12:
            ile_ok=0
            for char in slowo:
                
                if char=="_" or char.islower() or char.isdigit():
                    ile_ok+=1
                if ile_ok==len(slowo):
                     ile+=1   
                
                
            
    return ile


print(f(["uek", "water_7_x", "anna.may","a_b_c_d_e_f"]))