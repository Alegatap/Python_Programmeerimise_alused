from asyncio.windows_events import NULL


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
        try:
            N=int(input("Sissesta kui palju numbrid sa tahab sissesta: "))
            i=0
            poskogus=0
            negkogus=0
            nullkogus=0
            while i < N:
                arv=float(input(f"Sissesta {i+1}. arv: "))
                if arv < 0:
                    negkogus+=1
                elif arv > 0:
                    poskogus+=1
                elif arv == 0:
                    nullkogus+=1
                i+=1
            print(f"{negkogus} negatiivne arvud,{poskogus} positiivne arvud, {nullkogus} nullid ")
        except: print("sissesta ainult arvud")
        print()
    elif valik =="8":
        for rida in range(1,21):
            print(rida,end=" ")
            print(rida*2.5)
        print()
    else: print("Ülesanne ei leidnud")