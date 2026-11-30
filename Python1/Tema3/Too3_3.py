
print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a = abs(int(input("Sisesta täisarv => ")))   #Лишняя скобка спереди, сзади нехватает 1
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a==0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c=b=a                 
    paaris =0                      #здесь все 3 переменные объявленны через ==, хотя правильно через =
    paaritu = 0
    print(b)
    kogus=0
    while b > 0:                                     # ; вместо :
        if b % 2 == 0:           #1 равно вместо 2
                paaris += 1      # было =+1 вместо +=1 
                print(paaris)
                print(b)
        else:
            paaritu += 1     
            print(paaris)
            print(b)                # было =+1 вместо +=1 
        b = b // 10                 #1 лишний пробел

    print("Paaris:",paaris)      #нехватает запятой после текста
    print("Paaritu:",paaritu)    #нехватает запятой после текста
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b=0
    while a > 0:                                #нехватало двоеточия
        number = a % 10
        a = a // 10
        b = b * 10
        b += number                            # лишний пробел
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi")          #на 1 скобку слева больше, чем надо
    suurim=0
    samm=0
    print()
    if c % 2 == 0:                                       #1 = вместо ==
        print(f"{c} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
        samm+=1
        if c % 2 == 0:                          #1 = вместо ==
            if c > surim: surim = c
            c = c / 2                                   # == вместо =
        else:
            c = (3*c + 1) / 2               # == вместо =
        print(int(c), end=" ")              #нехватало второй кавычки
    print()
    print("Teoreem on tõestatud")       #разные кавычки
    print(f"Oli tehtud {samm} samme")
    print(f"Surem arv oli {int(suurim)}")
    
