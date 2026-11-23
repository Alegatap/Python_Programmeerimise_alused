x = 0
while x < 30:
    if x % 2 == 1:
        print(x, end=" ")
    x += 1
print()

x = 0
while True:
    if x % 2 == 1:
        print(x, end=" ")
    if x == 30:
        break
    x += 1
print()

for i in range(1, 31, 2):
    print(i, end=" ")
print()

N = int(input("N: "))
summa = 0
i = 1
while i <= N:
    summa = summa + i
    i = i + 1
print("Summa:", summa)
print("Keskmine:", summa / N)
print()

kogus = 0
suurim = 0
for i in range(5):
    arv = float(input(f"{i + 1}. arv: "))
    if arv > 0:
        kogus += 1
    if suurim is 0 or arv > suurim:
        suurim = arv
print("Positiivseid arve:", kogus)
print("Suurim arv:", suurim)
print()

for rida in range(1, 4):
    for veerg in range(10):
        print(veerg, end=" ")
    print()    # rea lõpp
print()

for rida in range(1, 6):
    for i in range(rida):
        print("*", end="")
    print()
