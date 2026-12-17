from random import *
import smtplib
from email.message import EmailMessage
saajad=["olegshumihin9@gmail.com"]
soovid=["Palju õnne!"]

def kogu_soovid()-> list:
    """funktsioon küsib, mitu soovi lisada, 
        ja lisab soovid tsüklis loendisse soovid."""
    while True:
        try:
            kogus=int(input("Mitu soovite lisada? "))
            if kogus > 0: break
        except: print("sissesta ainult täisarv")
        for i in range(kogus):
            soov=input(f"sissesta soov {i+1}: ")
            soovid.append(soov)
    return soovid

def kogu_saajad():
    """funktsioon küsib, mitu saajat lisada, 
        ja lisab aadressid loendisse saajad"""
    while True:
        try:
            kogus=int(input("Mitu soovite lisada? "))
            if kogus > 0: break
        except: print("sissesta ainult täisarv")
    for i in range(kogus):
        saaja=input(f"sissesta soov {i+1}: ")
        saajad.append(saaja)
    return saajad
def genereeri_juhuslik_soov(soovid:list) -> str: 
    """funktsioon valib loendist juhusliku soovi"""
    return soov

def koosta_onnitlused(valitud_saajad=None) -> list:
    """kui argument on None, kasuta kõiki aadresse loendist saajad. 
       Iga saaja jaoks tee sõne kujul "saaja@mail.ee: soov". 
       Tagasta õnnitluste loend."""
    return onnitlused

def saada_kiri(saaja, sisu):
    """Saadab saajale e-kirja. Tagastab True, kui kiri läks teele, muidu False."""
    saatja = "olegshumihin9@gmail.com"
    parool = input("sissesta rakenduse parool: ")                      # rakenduse parool – ÄRA pane seda GitHubi!
    kiri = EmailMessage()
    kiri["Subject"] = "Häid jõule!"
    kiri["From"] = saatja
    kiri["To"] = saaja
    kiri.set_content(sisu)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(saatja, parool)
            server.send_message(kiri)
        return True
    except (smtplib.SMTPException, OSError) as viga:
        print("Kirja ei saanud saata:", viga)
        return False