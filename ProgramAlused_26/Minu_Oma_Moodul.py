def tervita(nimi: str):
    print(f"Tere, {nimi}!")

def korruta(a: int, b: int) -> int:
    """
    Tagastab kahe arvu korrutise.
    a: int - esimene arv
    b: int - teine arv
    """
    return a * b

def pindala_ümbermõõt(pikkus: float, laius: float) -> float:
    """
    Tagastab ristküliku pindala ja ümbermõõdu.
    pikkus: float - ristküliku pikkus
    laius: float - ristküliku laius
    """
    S=pikkus * laius
    P=2*(pikkus + laius)
    return S, P

def tervita_valitud_keeles(nimi: str, keel="et"):
    """
    Tervitab kasutajat valitud keeles.
    nimi: str - kasutaja nimi
    keel: str - valitud keel (et, en, fr), vaikimisi on eesti keel
    """
    if keel == "et":
        print(f"Tere, {nimi}!")
    elif keel == "en":
        print(f"Hello, {nimi}!")
    elif keel == "fr":
        print(f"Bonjour, {nimi}!")
    else:
        print(f"Tere, {nimi}! (keel pole toetatud)")

def palga_arvutus(tunnid: float) -> float:
    """
    Arvutab töötaja palga.
    tunnid: float - töötatud tunnid
    tunnitasu: float - töötasu tunnis
    """
    tunnitasu= 10.0  # Näiteks 10 eurot tunnis, lokaalne väärtus
    return tunnid * tunnitasu

def tulumaks_arvutus() -> float:
    """
    Arvutab tulumaksu.
    palk: float - töötaja palk
    tulumaksumäär: float - tulumaksumäär protsentides
    """
    palk = palga_arvutus(40)  # Näiteks töötaja palk 40 töötunni eest
    tulumaksumäär = 0.2  # Näiteks 20%
    return palk * 0.2

def loenda(n: int):
    """ Loendab 10 kuni 1 ja kuvab ekraanile Start! """
    if n==0:
        print("Start!")
        return
    print(n)
    loenda(n-1)