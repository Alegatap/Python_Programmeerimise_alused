from Töö_5_1_funktsioonid import *
while True:
    print()
    valik=input("""Vali ülesanne:
   1. Lihtsad aritmeetilised tehted
   6. Celsius ja Fahrenheit
   10. Liigaasta
   13. Ainulaadsed elemendid
   15. Täishäälikud
   19:Alg- ja kordarvud (ei ole valmis)
   Teie valik: """)
    print()

    if valik == "1":
        print(arithmetic(1,5,"*"))
        print(arithmetic(6.5,2.1,"-"))
        print(arithmetic(6.5,2.1,"asd"))

    elif valik == "6":
        print(celsius_to_fahrenheit(100))
        print(celsius_to_fahrenheit(5))
        print(celsius_to_fahrenheit(-100))

    elif valik == "10":
        print(is_year_leap(2026))
        print(is_year_leap(1994))
        print(is_year_leap(2020))

    elif valik == "13":
        print(unique_elements([5,1,5,2,6,5,5,1,5]))
        print(unique_elements(["Oleg","Ivan","Kirill","Oleg","Anna","Oleg","Kirill","Sasha","Ivan"]))

    elif valik == "15":
        print(count_vowels("Sõna"))
        print(count_vowels("Inimene"))
        print(count_vowels("aaaaaaaaasddsadmkvxcjuwersdfäöäü"))

    elif valik == "19":  #praegu ei ole valmis ja vale kohas
        while True:
            try:
                arv=int(input("Sissesta teie arv(1-1000): "))
                if 0 < arv < 1001:
                    break
                else: print("Min arv on 1, max on 1000")
            except: print("sissesta täisarv")
    elif valik == "0":
        break
    else: print("Ülesanne ei leidnud")