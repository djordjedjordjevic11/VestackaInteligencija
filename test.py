
from stanje import *

# TEST 1: Neutralni susedi različitih boja
stanje1 = {
    "n": 3,
    "k": 3,
    "tabla": [
        [[0, P1], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[1, NEUTRALNO], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[2, NEUTRALNO], [1, NEUTRALNO], [0, P2]]
    ],
    "na_potezu": P1
}

print("TEST 1:", dozvoljeni_potezi(stanje1, P1))
# Očekujemo: [1, 2]


# TEST 2: Više suseda iste boje
stanje2 = {
    "n": 3,
    "k": 3,
    "tabla": [
        [[0, P1], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[2, NEUTRALNO], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[1, NEUTRALNO], [1, NEUTRALNO], [0, P2]]
    ],
    "na_potezu": P1
}

print("TEST 2:", dozvoljeni_potezi(stanje2, P1))
# Očekujemo: [2]


# TEST 3: Dodirivanje protivničkog regiona
stanje3 = {
    "n": 3,
    "k": 3,
    "tabla": [
        [[0, P1], [2, P2], [1, NEUTRALNO]],
        [[1, NEUTRALNO], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[2, NEUTRALNO], [1, NEUTRALNO], [0, P2]]
    ],
    "na_potezu": P1
}

print("TEST 3:", dozvoljeni_potezi(stanje3, P1))
# Očekujemo: [1, 2]


# TEST 4: P1 nema nijedno polje
stanje4 = {
    "n": 2,
    "k": 2,
    "tabla": [
        [[0, P2], [1, P2]],
        [[1, P2], [0, P2]]
    ],
    "na_potezu": P2
}

print("TEST 4:", kraj_igre(stanje4))
# Očekujemo: (True, P2)


# TEST 5: P2 nema nijedno polje
stanje5 = {
    "n": 2,
    "k": 2,
    "tabla": [
        [[0, P1], [1, P1]],
        [[1, P1], [0, P1]]
    ],
    "na_potezu": P1
}

print("TEST 5:", kraj_igre(stanje5))
# Očekujemo: (True, P1)


# TEST 6: Igra se nastavlja
stanje6 = {
    "n": 3,
    "k": 3,
    "tabla": [
        [[0, P1], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[1, NEUTRALNO], [2, NEUTRALNO], [1, NEUTRALNO]],
        [[2, NEUTRALNO], [1, NEUTRALNO], [0, P2]]
    ],
    "na_potezu": P1
}

print("TEST 6:", kraj_igre(stanje6))
# Očekujemo: (False, NEUTRALNO)

# TEST 7: P1 ima veci region
stanje7 = {
    "n": 2,
    "tabla": [
        [[0, P1], [1, P1]],
        [[1, P1], [0, P2]]
    ]
}

print("TEST 7:", veci_region(stanje7))
# Očekujemo: P1


# TEST 8: P2 ima veci region
stanje8 = {
    "n": 2,
    "tabla": [
        [[0, P1], [1, P2]],
        [[1, P2], [0, P2]]
    ]
}

print("TEST 8:", veci_region(stanje8))
# Očekujemo: P2


# TEST 9: Jednaki regioni
stanje9 = {
    "n": 2,
    "tabla": [
        [[0, P1], [1, P2]],
        [[1, P1], [0, P2]]
    ]
}

print("TEST 9:", veci_region(stanje9))
# Očekujemo: NEUTRALNO

stanje10 = {
    "n": 2,
    "k": 2,
    "tabla": [
        [[0, P1], [1, P2]],
        [[1, P2], [1, P2]]
    ],
    "na_potezu": P1
}

print("TEST 10 - Dozvoljeni potezi:", dozvoljeni_potezi(stanje10, P1))
print("TEST 10 - Kraj igre:", kraj_igre(stanje10))

# Očekujemo:
# Dozvoljeni potezi: [1]
# Kraj igre: (False, NEUTRALNO)

#TEST 11: početno stanje
s = kreiraj_pocetno_stanje(5, 4, P1, "covek")
print("TEST 11:",
      len(polja_igraca(s, P1)) == 1,
      len(polja_igraca(s, P2)) == 1,
      s["tabla"][0][0][1] == P1,
      s["tabla"][4][4][1] == P2)
# Očekujemo: True True True True

# TEST 12: validan_potez
print("TEST 12:", validan_potez(stanje1, P1, 1), validan_potez(stanje1, P1, 0))
# Očekujemo: True False