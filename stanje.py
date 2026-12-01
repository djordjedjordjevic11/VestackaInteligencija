import random

NEUTRALNO = 0
P1 = 1
P2 = 2

PALETA = {
    0: "#E96F50",
    1: "#F4CA58",
    2: "#A7D36A",
    3: "#9671C4",
    4: "#5AA9E6",
    5: "#FF9F1C",
    6: "#2EC4B6",
    7: "#E71D36",
    8: "#8AC926",
    9: "#1982C4",
    10: "#6A4C93",
    11: "#FF595E",
    12: "#FFCA3A",
    13: "#4CC9F0",
    14: "#B5179E",
}


def kreiraj_pocetno_stanje(n, k, prvi_igrac=P1, ko_prvi="covek"):
    tabla = []
    for r in range(n):
        red = []
        for c in range(n):
            red.append([random.randrange(k), NEUTRALNO])
        tabla.append(red)
    while tabla[n-1][n-1][0]==tabla[0][0][0]:
        tabla[n-1][n-1][0]=random.randrange(k)

    tabla[0][0][1] = P1
    tabla[n - 1][n - 1][1] = P2
    if ko_prvi == "covek":
       igraci = {prvi_igrac: "covek", drugi_igrac(prvi_igrac): "racunar"}
    else:
       igraci = {prvi_igrac: "racunar", drugi_igrac(prvi_igrac): "covek"}        
    
    return {
        "n": n,
        "k": k,
        "paleta": {i: PALETA[i] for i in range(k)},
        "tabla": tabla,
        "na_potezu": prvi_igrac,
        "igraci": igraci,
    }


def susedi(n, r, c):
    rezultat = []
    if r > 0:
        rezultat.append((r - 1, c))
    if r < n - 1:
        rezultat.append((r + 1, c))
    if c > 0:
        rezultat.append((r, c - 1))
    if c < n - 1:
        rezultat.append((r, c + 1))
    return rezultat


def polja_igraca(stanje, igrac):
    rezultat = []
    for r in range(stanje["n"]):
        for c in range(stanje["n"]):
            if stanje["tabla"][r][c][1] == igrac:
                rezultat.append((r, c))
    return rezultat


def drugi_igrac(igrac):
    if igrac == P1:
        return P2
    return P1


def veci_region(stanje):
    broj1 = len(polja_igraca(stanje, P1))
    broj2 = len(polja_igraca(stanje, P2))

    if broj1 > broj2:
        return P1
    if broj2 > broj1:
        return P2
    return NEUTRALNO


def kraj_igre(stanje):
    if len(polja_igraca(stanje, P1)) == 0:
        return (True, P2)
    if len(polja_igraca(stanje, P2)) == 0:
        return (True, P1)
    if len(dozvoljeni_potezi(stanje, stanje["na_potezu"])) == 0:
        return (True, veci_region(stanje))

    return (False, NEUTRALNO)


def dozvoljeni_potezi(stanje, igrac):
    protivnik = drugi_igrac(igrac)
    n = stanje["n"]
    tabla = stanje["tabla"]

    dozvoljene = []
    dodiruju_se = False

    for polje in polja_igraca(stanje, igrac):
        for sused in susedi(n, polje[0], polje[1]):
            boja = tabla[sused[0]][sused[1]][0]
            vlasnik = tabla[sused[0]][sused[1]][1]
            if vlasnik == NEUTRALNO and boja not in dozvoljene:
                dozvoljene.append(boja)
            if vlasnik == protivnik:
                dodiruju_se = True

    if dodiruju_se:
        polja_protivnika = polja_igraca(stanje, protivnik)
        if polja_protivnika:
            prvo = polja_protivnika[0]
            boja_protivnika = tabla[prvo[0]][prvo[1]][0]
            if boja_protivnika not in dozvoljene:
                dozvoljene.append(boja_protivnika)

    dozvoljene.sort()
    return dozvoljene


def je_ceo_broj(tekst):
    if len(tekst) == 0:
        return False
    for znak in tekst:
        if znak not in "0123456789":
            return False
    return True


def unos_broj_u_opsegu(poruka, najmanji, najveci):
    while True:
        tekst = input(poruka).replace(" ", "")
        if je_ceo_broj(tekst):
            broj = int(tekst)
            if broj >= najmanji and broj <= najveci:
                return broj
        print("Neispravan unos, unesite ceo broj od", najmanji, "do", najveci)


def izbor_ko_igra_prvi():  # izbor, covek ili racunar
    print("Ko ce da igra prvi?")
    print("1-Covek")
    print("2-Racunar")
    izbor = unos_broj_u_opsegu("Izbor (1-2): ", 1, 2)
    if izbor == 1:
        return "covek"
    return "racunar"


def izbor_P1_ili_P2():
    print("Koji igrac igra prvi: ")
    print("1-P1(gore-levo, crne tackice)")
    print("2-P2(dole-desno, bele tackice)")
    izbor = unos_broj_u_opsegu("Izbor(1, 2): ", 1, 2)
    if izbor == 1:
        return P1
    return P2


def unos_pocetnih_parametara():
    n = unos_broj_u_opsegu("Unesite broj od 2 do 30 (dimenzije): ", 2, 30)
    k = unos_broj_u_opsegu("Unesite broj od 2 do 15 (broj boja): ", 2, 15)
    return (n, k)


def napravi_inicijalno_stanje():
    parametri = unos_pocetnih_parametara()
    ko_prvi = izbor_ko_igra_prvi()
    prvi_igrac = izbor_P1_ili_P2()
    novo_stanje = kreiraj_pocetno_stanje(
        parametri[0], parametri[1], prvi_igrac, ko_prvi)
    return (novo_stanje, ko_prvi)

def validan_potez(stanje, igrac, boja):
    dozvoljene=dozvoljeni_potezi(stanje, igrac)
    return boja in dozvoljene