while True:

    print("Vali :")
    valik=input("Üsenasded 1-7, 0 - väljumiseks")
    if valik=="1":
        print("Valisid 1. Sisestatakse 15 arvu. Määrata, mitu neist on täisarvud.")
        for i in range(15):
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
    elif valik=="2":
        print("Valisid 2. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.")
        summa = 0 # Summa hoidmiseks
        while True:
            try:
                A=int(input("Sisesta naturaalarv A: "))
                if A < 1:
                    print("Vale sisend! Palun sisesta naturaalarv (A >= 1).")
                    continue
                else:
                    break                 
            except ValueError:
                print("Vale sisend! Palun sisesta täisarv.")
        for i in range(1, A + 1):
            summa += i
        print(f"Kõigi naturaalarvude summa vahemikus 1 kuni {A} on: {summa}")
    elif valik=="3":
        print("Valisid 3. Sisestatakse 8 arvu. Leida nende korrutis (ainult positiivsete arvude puhul).")
        korrutis = 1
        for i in range(8):
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv > 0:
                    korrutis *= arv
                else:
                    print(f"{arv} ei ole positiivne arv.")
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print(f"Positiivsete arvude korrutis on: {korrutis}")
    elif valik=="4":
        print("Valisid 4. Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20") 
        for i in range(10, 21):
            print(f"{i} ruut on: {i**2}")
    elif valik=="5":
        print("Valisid 5. Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast. N väärtus sisestatakse klaviatuurilt.")
        while True:
            try:
                N=int(input("Sisesta täisarv N: "))
                break                 
            except ValueError:
                print("Vale sisend! Palun sisesta täisarv.")
        summa=0
        for i in range(N):
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv < 0:
                    summa += arv
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print(f"Negatiivsete arvude summa on: {summa}")
    elif valik=="6":
        print("Valisid 6")
        print("""
                Klaviatuurilt sisestatakse N arvu.
                Koosta programm, mis määrab sisestatud arvude seast:
                negatiivsete arvude arvu,
                positiivsete arvude arvu,
                nullide arvu.
                (N väärtus sisestatakse klaviatuurilt.)""")
        negatiivsed = 0
        positiivsed = 0
        nullid = 0
        for i in range(N):
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv < 0:
                    negatiivsed += 1
                elif arv > 0:
                    positiivsed += 1
                else:
                    nullid += 1
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print(f"Negatiivsete arvude arv: {negatiivsed}")
        print(f"Positiivsete arvude arv: {positiivsed}")
        print(f"Nullide arv: {nullid}")
    elif valik=="7":
        print("Valisid 7. Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].")
        while True:
            try:
                A = int(input("Sisesta täisarv A: "))
                B = int(input("Sisesta täisarv B: "))
                K = int(input("Sisesta täisarv K: "))
                if A > B:
                    print("Vale sisend! A peab olema väiksem või võrdne B-ga.")
                    continue
                if K == 0:
                    print("Vale sisend! K ei tohi olla 0.")
                    continue
                break
            except ValueError:
                print("Vale sisend! Palun sisesta täisarvud.")
        for i in range(A, B + 1):
            if i % K == 0:
                print(f"{i} on {K}-ga jaguv.")
    #Iseseisev töö  Töö 3.1
    #Valige ükskõik millised 5 ülesannet, kirjutage kood, laadige see GitHubi üles ja lisage link ülesandele vastuseks.
    elif valik=="0":
        print("Väljumine...")
        break
    else:
        print("Vale valik!")
