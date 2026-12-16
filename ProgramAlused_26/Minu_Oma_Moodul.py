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