import tkinter as tk;
from tkinter import messagebox
from stanje import dozvoljeni_potezi

from stanje import PALETA, P1, P2, NEUTRALNO



def prikazi_izbor_boje(prozor, stanje, igrac, callback):
    k=stanje["k"]

    dozvoljene=dozvoljeni_potezi(stanje, igrac)

    paleta=tk.Frame(prozor)
    paleta.pack(pady=10)

    def izaberi_boju(boja):
        callback(boja)

    for boja in range(k):
        if boja in dozvoljene:
            oznaka=""
            aktivno=tk.NORMAL
        else:
            oznaka="X"
            aktivno=tk.DISABLED
        dugme=tk.Button(
            paleta,
            text=oznaka,
            bg=PALETA[boja],
            fg="black",
            disabledforeground="black",
            width=4,
            height=2,
            state=aktivno,
            command=lambda b=boja: izaberi_boju(b)
        )        

        dugme.grid(
            row=0,
            column=boja,
            padx=5
        )
def prikazi_tablu(prozor, stanje):

    n=stanje["n"]
    tabla=stanje["tabla"]

    velicina_polja=min(50, 550//n)

    sirina=n*velicina_polja
    visina=n*velicina_polja


    platno=tk.Canvas(
        prozor,
        width=sirina,
        height=visina
    )
    platno.pack()

    for r in range(n):
        for c in range(n):
            boja=PALETA[tabla[r][c][0]]
            vlasnik=tabla[r][c][1]

            x1=c*velicina_polja
            y1=r*velicina_polja
            x2=x1+velicina_polja
            y2=y1+velicina_polja
            cx=x1+velicina_polja//2
            cy=y1+velicina_polja//2

            platno.create_rectangle(
                x1+2, y1+2, x2-2, y2-2,
                fill=boja,
                outline=boja
            )

            if vlasnik==NEUTRALNO:
                continue

            if vlasnik==P1:
                popuna="black"
                tekst="P1"
                boja_teksta="white"
            else:
                popuna="white"
                tekst="P2"
                boja_teksta="black"

            if (r==0 and c==0) or (r==n-1 and c==n-1):
                rr=max(8, velicina_polja//3)
                platno.create_oval(
                    cx-rr, cy-rr, cx+rr, cy+rr,
                    fill=popuna,
                    outline="black"
                )
                platno.create_text(
                    cx, cy,
                    text=tekst,
                    fill=boja_teksta,
                    font=("Arial", max(6, rr//2), "bold")
                )
            else:
                rr=max(2, velicina_polja//6)
                platno.create_oval(
                    cx-rr, cy-rr, cx+rr, cy+rr,
                    fill=popuna,
                    outline="black"
                )
def prikazi_igraca_na_potezu(prozor, igrac):
    if igrac==P1:
        tekst="Prvi igrac je na potezu"
    else:
        tekst="Drugi igrac je na potezu"
    oznaka=tk.Label(
        prozor,
        text=tekst,
        font=("Arial", 14, "bold")
    )
    oznaka.pack(pady=10)
    return oznaka

def prikazi_kraj_igre(prozor, pobednik):
    if pobednik==P1:
        tekst="Pobednik je 1. igrac!"
    elif pobednik==P2:
        tekst="Pobednik je 2.igrac!"
    else:
        tekst="Nereseno je!"
    messagebox.showinfo("Kraj igre", tekst)