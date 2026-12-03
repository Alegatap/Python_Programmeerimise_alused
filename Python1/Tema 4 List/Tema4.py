import random
# tooted=["piim","sai","leib","vorst"]
# kogusumma=0
# tsekk=""
# print(f"tooted on: {tooted}")
# tooted.append("juust")
# print(f"tooted on: {tooted}")
# tooted.insert(0,"munad")
# print(f"tooted on: {tooted}")
# tooted.remove("sai")
# print(f"tooted on: {tooted}")
# tooted.sort()
# print(f"tooted on: {tooted}")

# for i, toode in enumerate(tooted,1):
#     print(f"{i}. {toode}")
# print(f"kokku: {len(tooted)}")

# hinnad=[]
# for toode in tooted:
#     toote_hind=round(random.uniform(0.5, 3), 2)
#     hinnad.append(toote_hind)
# print("Tooded ja hinnad:")
# for i in range (len(tooted)):
#     print(f"{tooted[i]}: {hinnad[i]}")


# for toit in tooted:
#     while True:
#         valik=input(f"kas tahate osta {toit}?").strip().lower()
#         if valik in ["jah", "ei"]:
#             break
#         else: print("palun sissesta 'jah' või 'ei'")
#     if valik == "jah":
#         toote_hind=hinnad[tooted.index(toit)]
#         print(f"{toit} hind on {toote_hind}€")
#         try:
#             while True:
#                 kogus=int(input("kui palju tooted sa tahab osta? "))
#                 if kogus > 0:
#                     break
#                 else: print("sissesta ainult positiivsed arvud")
#             lõpphind=round(toote_hind*kogus,2)
#             print(f"lõpphind on {lõpphind}€")
#             kogusumma=round(kogusumma+lõpphind,2)
#             tsekk=tsekk + f"{toit} {kogus}tk {toote_hind}€ {lõpphind}€\n"
#         except: print("sa kirjutasid hind vale formaatis, lähme edasi")
#     else: print(f"{toit} ei taha")
# if kogusumma>0:
#     print(tsekk)
#     print(f"kõik tooted kogu maksavad {kogusumma}€")
# else: print("ei ostnud midagi")
hinded = []
for i in range(random.randint(1,5),random.randint(5,25)):
    hinded.append(random.randint(1,5))
print("hindeid: ",len(hinded))
print("Keskmine: ", round(sum(hinded)/len(hinded),2))
print("Parim:", max(hinded)) 
print("Halvim:", min(hinded))
print("Viisi:", hinded.count(5))