from Minu_Oma_Moodul import *

# tervita() funktsiooni väljakutse
nimi = "Maia"
tervita(nimi)
tervita("Kati")
tervita(input("Sisesta oma nimi: "))

# korruta() funktsiooni väljakutse
tulemus=korruta(5, 3)
while True:
    try:
        arv1=int(input("Arv 1: "))
        arv2=int(input("Arv 2: "))
        break
    except ValueError:
        print("Viga")
tulemus=korruta(arv1, arv2)
print(tulemus)

# pindala_ümbermõõt() kasutamine

l=float(input("Laius: "))
p=float(input("Pikkus: "))
S,P=pindala_ümbermõõt(p,l)
print(f"Pindala on {S}")
print(f"Ümbermõõt on {P}")

# tervita_valitud_keeles() funktsiooni väljakutse
tervita_valitud_keeles(nimi)  #tervitab vaikimisi eesti keeles
tervita_valitud_keeles(nimi, "en")
tervita_valitud_keeles(nimi, "fr")

# palga_arvutus() funktsiooni väljakutse
tunnid=float(input("Töötatud tunnid: "))
palk=palga_arvutus(tunnid)
print(f"Töötaja palk on: {palk} eurot")
# tulumaks_arvutus() funktsiooni väljakutse
tulumaks=tulumaks_arvutus()
print(f"Töötaja tulumaks on: {tulumaks} eurot")

# loenda() funktsiooni väljakutse
loenda(10)