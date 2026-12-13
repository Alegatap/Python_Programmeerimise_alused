from random import *
while True:
    print()
    valik=input("""Vali ülesanne:
   1.Kordustega nimed
   3.Tärnide lintdiagramm 
   5.Inglise tähestik
   15.Võrdse pikkusega sõned
   16.Nime kontroll
   Teie valik: """)
    print()

    if valik =="15":
        surim=0
        list1=['tamm', 'taevas', 'elevant']
        list2=['a', 'aa', 'aaa', 'aaaa', 'aaaaa']
        list3=['qweasdqweas', 'q', 'rteww', 'ewqqqqq']
        
        print(list1,list2,list3)
        print()
        for i in list1,list2,list3:
            surim=0
            for sõna in i:
                if len(sõna) > surim:
                    surim=len(sõna)
            for sõna in i:
                if surim>len(sõna):
                    i[i.index(sõna)]=sõna+"_"*(surim-len(sõna))
        print(list1,list2,list3)

    elif valik == "16":
        thsum=0
        khsum=0
        kh=["b", "d", "g", "h", "j", "k", "l", "m", "n", "p", "r", "s", "t", "v","f","ž","š","z"]                          #kaashäälikud
        th=["a", "e", "i", "o", "u","õ","ä","ö","ü"]                                                                       #täishäälikud
        while True:
            nimi=input("Sissesta teie nimi: ")
            if nimi.isalpha():
                break
            else: print("sissesta ainult tähted")
        if nimi.istitle():
            print(f"Tere, {nimi}!")
        tahed=list(nimi.lower())
        for taht in tahed:
            if taht in kh:
                khsum+=1
            else: thsum+=1
        sortedtahed=list(dict.fromkeys(tahed))
        sortedtahed.sort()
        print(f"Teie nimes on {khsum} kaashäälikud ja {thsum} täishäälikud, teie nime tähed tähestiku järjekorras ja ilma kordusteta:")
        print(sortedtahed)

    elif valik == "3":
        arvud = [randint(1, 30) for i in range(10)]
        for A in arvud:
            print("*"*A)

    elif valik == "5":
        alphabet=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m","n", "o", "p" ,"q", "r" ,"s", "t", "u", "v", "w" ,"x", "y", "z"]
        print()
        print(alphabet)
        for c in range(len(alphabet)):
            alphabet[c]*=c+1 
        print(alphabet)
        
    elif valik == "1":
        names = ["Anna", "Egor", "Andrei", "Anna", "Aleksei","Peter", "Egor", "Anna"]
        print(names)
        unique_names = list(set(names))
        print(unique_names)

    elif valik == "9":                                                      #ei ole tehtud praegu
        tootajad=["Maksim","Egor","Ivan","Dima","Alina","Maria"]
        palk=[]
        pass
    else: print("Ülesanne ei leidnud")

    
  
