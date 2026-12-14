from Oma_module import *

tervita("Oleg")
nimi1=input("sissesta teie nimi: ")
tervita(nimi1)

print(f"Teie tulemus on: {summa(1,6)}")

summa, korrutis = summa_ja_korrutis(3.88, 4.21)
print(f"summa: {summa}, \nkorrutis: {korrutis}")

hind_k=käibemaks_arvutamine()
print("hind käibemaksuga on: ",hind_k)
hind=float(input("sisseta hind: "))
hind_k_l=käibemaks_arvutamine_lambda(hind)
print("hind käibemaksuga on: ",hind_k_l)

opilased = [("Mari", 17), ("Juku", 15), ("Anu", 16)]
print(sorted(opilased, key=lambda o: o[1]))     # vanuse järgi
print(max(opilased, key=lambda o: o[1]))        # vanim

print(factorial(4))
print(factorial_rekurssioon(4))