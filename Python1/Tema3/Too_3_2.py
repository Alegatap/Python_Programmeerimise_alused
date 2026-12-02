from random import *
N=0                         #Siin on kõik imporditud moodulid ja muutujad, mida me hiljem kasutame
õige=0
while True:         #Me loome tsükli, et kui kasutaja valib ülesande valesti, saaks ta selle uuesti valida.
    try:                                            #Küsime kasutajalt ülesande numbrit ja kuvame samaaegselt teavet ülesannete kohta.
        raskus=int(input("""                
Tere!
Vali raskusaste (1-3):
1. lihtsamad tehted, väiksemad arvud (nt 1–10)              
2. keskmine raskusaste (nt 1–50)
3. keerulisemad tehted ja suuremad arvud (nt 1–100)
Teie raskus on: """))
        if 0 < raskus < 4: break                            #Kui kasutaja valib õige ülesande, katkestame tsükli.
        else: print("raskus ei leidnud, meil on ainult 1-3 tased") # Kui nad valivad vale ülesande, teavitame neid sellest ja saadame nad tagasi tsükli algusesse.
    except: print("palun sissesta andmed ainult täisarvudega")     #Kui ta kirjutab mittetäisarvulise arvu, saab ta veateate.
while True:                                         #Küsime, mitu näidet ta lahendada soovib.Samuti tsüklis, nii et see sisestab TÄPSELT näidete arvu
    try:
        naidet=int(input("Mitu näidet soovid lahendada? (minimum 1) "))
        if naidet > 0: break    #Kontrollime, et näiteid oleks rohkem kui 0
        else: print("Peab lahendama rohkem kui 0 näidet")
    except: print("sissesta ainult täisarvud")      #Kui ta kirjutab mittetäisarvulise arvu, saab ta veateate.
print(f"Teie on {naidet} naide, jagamisel ümarda arv kahe kümnendkoha täpsusega (või vähem, kui vastus on täpne)")  #Me ütleme talle näidete arvu ja nüansi, et jagamine tuleb kirjutada kuni 2 numbrit pärast koma.
print()
while N < naidet:   #Peamine tsükkel kus talle luuakse näide ja ta lahendab selle.
    tegevus=choice(["+", "-", "*", "/", "**"])  #Siin valitakse tsükli igal sammul juhuslik operaator
    if raskus == 1:                                 #Siin genereeritakse näidis väärtused sõltuvalt keerukusest
        a,b=randint(1,10),randint(1,10)         #1 raskus
    elif raskus ==2:
        a,b=randint(1,50),randint(1,50)         #2 raskus
    else: 
        a,b=randint(1,100),randint(1,100)       #3 raskus
    if tegevus == "**":             #Kui operaator tõstab astmesse, siis valime B võrra väiksema arvu, et oleks võimalik arvutada. Maksimaalne aste on 3
        b=randint(1,3)
    naide_vastus=eval(f"{a}{tegevus}{b}")   #Siin arvutame näite vastuse
    if tegevus == "/":
        naide_vastus=round(naide_vastus,2)      #Kui meie operaatoriks on jagamine, siis ümardame, et vältida liiga pika numbri saamist.
    while True:     #Siin oleme loonud tsükli, mis sunnib kasutajat vastuse sisestama AINULT numbritega
        try:
            vastus=float(input(f"{N+1}.näide: {a} {tegevus} {b} = "))   
            break   #Kui kõik kirjutanud õigesti
        except: print("sissesta ainult avrud")  #kui sa numbreid ei kirjutanud
    if vastus == naide_vastus: #võrdleme kasutaja kirjutatut õige vastusega.
        print("Õige!") #Kui see on õige, siis lisame selle õigele loendurile ja kirjutame, et ta lahendas näite õigesti.
        õige+=1
    else: print(f"Vale! Õige vastus on {naide_vastus}")  #Kui ta loendas valesti, kirjutame talle, et ta tegi vea. Valede numbrite arvu loeme hiljem üle.
    N+=1  #Lõpliku näiteni jõudmiseks ja tsükli katkestamiseks suurendame näite loendurit.
hinneprotsent=round(õige/naidet*100,1) #Hinnete saamiseks arvutame õigete vastuste protsendi.
hinne=None #Loome hindamiseks ajutiselt tühja muutuja.
vale=naidet-õige #Ilusa järelduse saamiseks arvutame välja valede vastuste arvu
if hinneprotsent < 60:      #võrdleme õigete vastuste protsenti ja saame hinne
    hinne=2
elif 60 <= hinneprotsent <= 75:
    hinne=3
elif 76 <= hinneprotsent <= 90:
    hinne=4
else: hinne=5
#Kuvame tulemused kasutajale
print(f"""*** Kokkuvõte ***             
Õigeid vastuseid: {õige} / {naidet}
Tulemus: {hinneprotsent}%
Hinne: {hinne}""")

        