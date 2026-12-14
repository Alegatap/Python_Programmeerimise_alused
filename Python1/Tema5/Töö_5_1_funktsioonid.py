from Töö_5_1 import *
def arithmetic(a:float,b:float,c:str) ->float:
    """
    funktsioon tagastab vastus kasutaja sisestatud kahe numbri vahelisele toimingule
    """
    # # while True:
    # #     tegevus=["+","-","*","/"]
    # #     try:
    # #         a=float(input("Sisseta esimene arv: "))                         #Inimese variant ei sobi meie ülesandeks.
    # #         b=float(input("sissesta teine arv: "))                          
    # #         break
    # #     except: print("sissesta ainult arvud")
    # # while True:
    # #     c=input("Sissesta teie tegevus (+,-,/,*): ")
    # #     if c in tegevus: break
    # #     else: print("Tundmatu tehe")
    if c == "+":
        return a+b
    elif c == "-":
        return a-b
    elif c == "*":
        return round(a*b,2)
    elif c == "/":
        return round(a/b,2)
    else: return("Tundmatu tehe")

def celsius_to_fahrenheit(temp:float) ->float: 
    """funktsioon teisendab Celsiuse Fahrenheiti järgi"""
    return temp * 9 / 5 + 32

def is_year_leap(year:int) -> bool:
    """funktsioon arvutab, kas aasta on liigaasta
        Kui liigaasta - true
        Kui pole liigasta - false"""
    if year % 4 == 0:
        return True
    else: return False

def unique_elements(elements:list) -> list:
    """funktsioon võtab argumendiks loendi ja tagastab uue loendi, kus korduvad elemendid on eemaldatud.
       Elementide järjekord jääb samaks."""
    unique=list(dict.fromkeys(elements))
    return unique

def count_vowels(sõna:str) -> int:
    "Fuktsioon võtab argumendiks sõne ja tagastab, mitu täishäälikut selles on"
    täishäälikut=["a", "e", "i", "o", "u", "õ", "ä", "ö", "ü"]
    täishäälik=0
    sõna=sõna.lower()
    tähed=list(sõna)
    for täht in tähed:
        if täht in täishäälikut:
            täishäälik+=1
    return täishäälik

def is_prime(arv:int):
    kas_algarv=None
    jagajad=[]
    for i in range(2, arv + 1):
        if arv % i == 0:
            
            break
        else: jagajad.append(i)
    return 
    """Funktsioon mis võtab ühe argumendi – arvu vahemikus 0 kuni 1000
    . Funktsioon tagastab True, kui arv on algarv, ja False muul juhul. Kui arv on kordarv, kuva ka selle jagajad."""