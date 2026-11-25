# 1 Juku kinno
# Programm küsib eesnime. Kui nimi on Juku, kuvatakse „Lähme Jukuga kinno!“, 
# muidu teatatakse, et täna kinno ei minda.
# Programm peab Juku ära tundma ka siis, 
# kui nimi on kirjutatud suurtähtedega (JUKU) või väiketähtedega (juku).
# Kui nimi on kirjutatud ainult suurtähtedega, 
# lisa märkus „Ära karju, Juku!“.
eesnimi=input("Sisesta eesnimi: ")
if eesnimi.lower() == "juku":
    print("Lähme Jukuga kinno!")
    if eesnimi == "JUKU":
        print("Ära karju, Juku!")
    #Kui kinno läheb Juku, küsi tema vanus ja otsusta, millist piletit on vaja osta:
    vanus=input("Sisesta Juku vanus: ")
    if vanus.isdigit():
        vanus=int(vanus)
        if vanus < 6:
            pilet="tasutapilet"
        elif 6 <= vanus <= 14:
            pilet="lastepilet"
        elif 14 < vanus < 65:
            pilet="täispilet"
        elif vanus >= 65:
            pilet="sooduspilet"
        else:
            print("Viga andmetes.")
        #paranda siin koodi, et vanus oleks numbrina ja piletit kuvatakse ainult siis, kui vanus on korrektne.
        print(f"Juku vanus on {vanus} aastat, seega on vaja osta {pilet}.")
    else:
        print("Palun sisesta vanus numbrina.")
else:
    print("Täna kinno ei minda.")

# 2 Pinginaabrid
# Küsi kahe inimese nimed. Kontrolli, kas mõlemad nimed koosnevad ainult tähtedest. 
# Kui jah, teata kasutajale, kas nad on täna pinginaabrid või mitte. 
# Kui mõnes nimes on numbreid või muid märke, kuva veateade.
# Otsusta ise, kuidas „pinginaabrid“ määratakse, 
# näiteks juhuslikult või nimede algustähtede järgi.
# Kasuta: isalpha(), capitalize()
nimi1=input("Sisesta esimese inimese nimi: ")
nimi2=input("Sisesta teise inimese nimi: ")
print(f"Tere {nimi1.capitalize()} ja {nimi2.capitalize()}")
if nimi1.isalpha() and nimi2.isalpha():
    if nimi1 in ["Joonas", "Kenneth"] and nimi2 in ["Joonas", "Kenneth"]:
        print(f"Inimesed {nimi1.capitalize()} ja {nimi2.capitalize()} on täna pinginaabrid.")
    else:
        print("Inimesed ei ole täna pinginaabrid.")
else:
    print("Palun sisesta nimed õigesti.")

# 3. Remont
# Küsi ristkülikukujulise toa pikkus ja laius ning arvuta põranda pindala.
# Seejärel küsi, kas kasutaja soovib remonti teha. 
# Kui vastus on jaatav, küsi ruutmeetri hind ja arvuta põranda vahetamise hind.
# Lisaküsimus: kas kasutaja teeb remondi ise või kasutab professionaali abi? 
# Professionaali puhul küsi ka töö hind ruutmeetri kohta ja arvuta remondi koguhind koos tööga.
# Kasuta: float(), lower() (vastuse „Jah“, „JAH“, „jah“ äratundmiseks), round()

pikkus=float(input("Sisesta toa pikkus meetrites: "))
laius=float(input("Sisesta toa laius meetrites: "))
pindala=pikkus*laius
print(f"Toa pindala on {pindala} ruutmeetrit.")
remont=input("Kas soovid remonti teha? (Jah/Ei) ")
if remont.lower() == "jah":
    rm_hind=float(input("Sisesta ruutmeetri hind: "))
    remont_hind=pindala*rm_hind
    print(f"Põranda vahetamise hind on {remont_hind} eurot.")
    prof=input("Kas kasutad professionaali abi? (Jah/Ei) ")
    if prof.lower() == "jah":
        too_hind=float(input("Sisesta töö hind ruutmeetri kohta: "))
        koguhind=remont_hind + (pindala*too_hind)
        print(f"Remondi koguhind koos tööga on {round(koguhind,2)} eurot.")
else:
    print("Remonti ei tehta.")

# 4. Allahindlus
# Küsi toote alghind. Kui alghind on üle 700 euro, arvuta hind 30% soodustusega. 
# Muul juhul jääb hind samaks. Kuva lõplik hind kahe komakohaga.
try:
    alghind=float(input("Sisesta toote alghind eurodes: "))
    if alghind > 700:
        hind=alghind*0.7
    else:
        hind=alghind
    print(f"Lõplik hind on {round(hind,2)} eurot.")
except ValueError:
    print("Palun sisesta hind numbrina.")
# 5. Temperatuur
# Küsi toatemperatuur ja teata, kas see on üle 18 kraadi (soovitatav toasoojus talvel). 
# Temperatuur võib olla ka negatiivne või kümnendarv, 
# seega kontrolli sisendit try/except abil.
try:
    temperatuur=float(input("Sisesta toatemperatuur kraadides: "))
    if temperatuur > 18:
        print("Toatemperatuur on üle 18 kraadi.")
    else:
        print("Toatemperatuur on 18 kraadi või madalam.")
except ValueError:
    print("Palun sisesta temperatuur numbrina.")
# 6. Pikkus
# Küsi inimese pikkus sentimeetrites ja teata, kas ta on lühike, keskmise pikkusega või pikk. 
# Piirid pane ise paika ja kirjuta need programmi alguses kommentaarina.
#
try:
    pikkus = float(input("Sisesta inimese pikkus sentimeetrites: "))
    if 30<=pikkus < 160:
        print("Inimene on lühike.")
    elif 160 <= pikkus <= 180:
        print("Inimene on keskmise pikkusega.")
    elif 180<pikkus<=220:
        print("Inimene on pikk")
    else:
        print("Arv ei soobi")
except ValueError:
    print("Viga: Palun sisesta pikkus numbrina.")

# 7. Pikkus ja sugu
# Täienda ülesannet 6: küsi lisaks sugu. Meestele ja naistele kehtivad erinevad piirid. Tingimusplokid võivad olla üksteise sees.
# Sugu võib sisestada mis tahes kujul (M, m, mees, MEES). Programm peab selle ära tundma.
# Kui sugu on sisestatud valesti, kuva veateade.
# Kasuta: pesastatud if-laused, lower()

sugu=input("Sugu: ")
if sugu.isalpha():
    if sugu.lower()=="m" or sugu.upper()=="MEES":
        print("Mehe pikkuse analüüs")
        # kirjuta ise
    else:
        print("Naise pikkuse analüüs")
        # kirjuta ise
else:
    print("Viga: kirjuta tähtedega")

# 8. Poes
# Küsi kasutajalt iga toote kohta eraldi, kas ta soovib seda osta: piim, sai, leib ja vähemalt kaks toodet veel.

# Toodete hinnad loo juhuslikult moodulist random, näiteks round(random.uniform(0.5, 3), 2).
# Kui kasutaja soovib toodet osta, küsi kogus. Kontrolli, et kogus on täisarv (isdigit()).
# Lõpus kuva tšekk: iga ostetud toote nimi, kogus, hind ja summa ning kõige all kogusumma.
from random import *
summa=0
arve="Toode    Kogus    Hind     Kokku\n"
valik=input("Kas soovid osta piima? (jah/ei)")
if valik.lower()=="jah":
    kogus=input("Mitu piima soovid osta (int): ")
    if kogus.isdigit():
        kogus=int(kogus)
        p_hind=round(uniform(0.5,3.6),2)
        print(f"piima hind on {p_hind}€")
        summa+=round(kogus*p_hind,2)
        print(f"piima kogusumm on {summa}€")
        arve+=f"piim    {kogus}    {p_hind}€    {round(kogus*p_hind,2)}€\n"
    else:
        print("Viga: ....")
else:
    print("Selge: piima ei taha")

print(" Arve Nr. 123456789")
print(arve)

# 9. Ruut
# Kasutaja sisestab nelinurga nelja külje pikkused. Programm teatab, 
# kas tegemist saab olla ruuduga (kõik küljed on võrdsed). 
# Kontrolli ka, et kõik pikkused on positiivsed.
# Koosta programmi kohta plokkskeem ja 
# salvesta see PNG-pildina programmiga samasse kausta.
try:
    print("Nelinurga kontroll")
    k1=float(input("1. külje pikkus: "))
    k2=float(input("2. külje pikkus: "))
    k3=float(input("3. külje pikkus: "))
    k4=float(input("4. külje pikkus: "))
    if k1>0 and k2>0 and k3>0 and k4>0:
        if k1==k2==k3==k4:
            print("Ruudu küljed")
        else:
            print("Nelinurga küljed")
    else:
        print("Viga: küljed peavad olema > 0")
except ValueError:
    print("Viga: On vaja ujukomaarv")

# 10. Matemaatika
# Kasutaja sisestab kaks arvu. 
# Seejärel küsib programm, millist tehet ta soovib (+, -, *, /), ja kuvab tulemuse.
# Kui sisestatakse tundmatu tehtemärk, kuva veateade.
# Nulliga jagamise korral kuva arusaadav teade, mitte veateade Pythonist.
# Koosta programmi kohta plokkskeem ja salvesta see PNG-pildina programmiga samasse kausta.   https://lucid.app/

tehed=["+","-","*","/"]
try:
   arv1=float(input("Sisesta 1. arv: "))
   arv2=float(input("Sisesta 2. arv: "))
   tehe=input("Sisesta tehe: ")
   if tehe in tehed:
        if tehe=="+":
            print(f"{arv1}{tehe}{arv2}={arv1+arv2}")
        elif tehe=="-":
            print(f"{arv1}{tehe}{arv2}={arv1-arv2}")
        elif tehe=="/":
           if arv2==0:
               print("DIV/0")
           else:
               print(f"{arv1}{tehe}{arv2}={arv1/arv2}")
   else:
       print("Viga: tundmatu tehtemärk")
except ValueError:
    print("Viga: sisesta arvud")
