from xml.dom import ValidationErr
from _pytest.monkeypatch import K


def tervita(nimi):
    """Funktsioon tervitab jasutajat nime järgi
    nimi: str - kasutaja nimi
    """
    print(f"Tere, {nimi}!")

def summa(a:int, b:int) -> int:
    """funktsioon tagastab kahe arvu summa.
    a: int - esimene arv
    b: int - teine arv
    return: int - kahe arvu summa
    """
    #summa=a+b
    return a+b

def summa_ja_korrutis(a: float, b: float) -> tuple:
    """
    funktsioon tagastab kahe arvu summa ja korrutise.
    a: float - esimene arv
    b: float - teine arv
    return: tuple - kahe arvu summa ja korrutis
    """
    summa = a + b
    korrutis = a * b
    return summa, korrutis

KÄIBEMAKS=0.24
def käibemaks_arvutamine() -> float:
    """Funktsioon tagastab hind käibemaksuga
       return: float - hind käibemaksuga"""
    hind=float(input("Sissesta hind: "))
    hind_käibemaks=hind*(1+KÄIBEMAKS)
    return hind_käibemaks
käibemaks_arvutamine_lambda=lambda hind: hind * (1+KÄIBEMAKS)

def factorial(n:int) -> int:
    if n < 0:
        raise ValueError("Faktoriaal on defineeritud ainult positiivsest arvude jaoks")
    tulemus=1
    for i in range(2,n+1):
        tulemus*=i
    return tulemus

def factorial_rekurssioon(n:int)->int:
    if n==0:
        return 1
    return n * factorial_rekurssioon(n-1)