from random import *
while True:
    print()
    valik=input("""Vali ülesanne:
   3.Tärnide lintdiagramm 
   8.Võrdse pikkusega sõned
   9.Nime kontroll
   Teie valik: """)
    print()
    if valik =="8":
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

    elif valik == "9":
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
    elif valik == "11":
        alphabet=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m","n", "o", "p" ,"q", "r" ,"s", "t", "u", "v", "w" ,"x", "y", "z"]
        print(alphabet)
        for c in range(len(alphabet)+1):
            alphabet[alphabet.index(c)]=[(alphabet.index(c)+1)*c]
        print(alphabet)
    elif valik == "9":
        tootajad=["Maksim","Egor","Ivan","Dima","Alina","Maria"]
        palk=[]
        pass
    else: print("Ülesanne ei leidnud")

    
  
