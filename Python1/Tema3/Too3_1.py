
while True:
    valik=input("Vali ülesanne: ")
    print()
    if valik =="1":
        # Sisestatakse 15 arvu.
        # Määrata, mitu neist on täisarvud.
        N=0
        taisarv=0
        try:
            while N < 15: 
                arv=float(input("Sissesta arv:"))
                if arv.is_integer():
                    taisarv+=1
                N+=1
            print("Täisarve:", taisarv)
        except: print("sissesta ainult arvud")
        print()

    elif valik =="2":
        arv=0
        try:
            while arv <= 0:
                arv=int(input("Sissesta naturaalarv:"))
            summa=0
            for i in range(arv+1):
               summa=summa+i
            print("Summa: ", summa)
        except: print("sissesta ainult taisarvud")
        print()
        
    elif valik == "3":
        korrutis=1
        N = 0
        try:
            while N < 8:
                arv=float(input("Sissesta arv: "))
                if arv > 0:
                    korrutis*=arv
                N+=1
            print("Korrutis:", korrutis)
        except: print("sissesta ainult arvud")
        print()

    elif valik =="4":
        for i in range(10, 21): print(i**2, end =" ")
        print()

    elif valik =="5":
        i=0
        try:
            N=int(input("Sissesta kui palju numbrid sa tahab sissesta: "))
            summa=0
            while i < N:
                arv=float(input(f"Sissesta {i+1}. arv: "))
                if arv < 0:
                    summa+=arv
                i+=1
            print("Negatiiv arvu summa: ", summa)
        except: print("sissesta ainult arvud")

    elif valik=="6":
        while True:
            try:
                N=int(input("Sissesta kui palju numbrid sa tahab sissesta(N > 0): "))
                if N > 0: break
            except: print("sissesta ainult taisarv") 
        i=0
        poskogus=0
        negkogus=0
        nullkogus=0
        while i < N:
            try:
                arv=float(input(f"Sissesta {i+1}. arv: "))
                if arv < 0:
                    negkogus+=1
                elif arv > 0:
                    poskogus+=1
                elif arv == 0:
                    nullkogus+=1
                i+=1
            except: print("sissesta ainult arvud")
        print(f"{negkogus} negatiivne arvud,{poskogus} positiivne arvud, {nullkogus} nullid ")
 
    elif valik== "7":
        while True:
            try:
                A=int(input("Sissesta arv A: "))
                B=int(input("Sissesta arv B: "))
                K=int(input("Sissesta arv K: "))
                while K == 0: 
                    print("K=0 ei sobi")
                    K=int(input("Sissesta arv K: "))
                break
            except: print("sissesta ainult taisarv") 
            if A>B:
                A,B=B,A
                print("A peab olema väiksem või võrdne B, vahetame need")
        print(f"Arvud range on [{A},{B}], mis on jagatud {K}-ga: ")
        for i in range (A, B+1):
            if i % K == 0:
                print(i)

    elif valik =="8":
        for rida in range(1,21):
            print(rida,end=" ")
            print(rida*2.5)

    elif valik == "16":
        for i in range(9):
            print("0 "*i,i+1," 0" * (8-i),sep="")  
            
    elif valik =="17":
        while True:
            try:
                N=int(input("Sissesta arv, millele tahate näe korrutustabeli: "))
                break
            except: print("sissesta ainult täisarv")
        for i in range(1,11):
            print(f"{N} * {i} = {N*i}")

    elif valik == "22":
        for i in range(100,201):
            if i % 17 == 0:
                print(i)

    elif valik == "18":
        for i in range(20,51):
            if i % 3 == 0 and i % 5 != 0:
                print(i)

    else: print("Ülesanne ei leidnud")
                                                           