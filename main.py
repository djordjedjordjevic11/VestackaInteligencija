import tkinter as tk
from stanje import napravi_inicijalno_stanje, P1, P2, PALETA, validan_potez,kraj_igre, dozvoljeni_potezi
from interface import prikazi_tablu, prikazi_izbor_boje, prikazi_igraca_na_potezu, prikazi_kraj_igre
from tkinter import messagebox

stanje, ko_prvi=napravi_inicijalno_stanje()


if ko_prvi=="covek":
    print("Prvi igra covek")
else:
    print("Prvi je racunar")

prozor=tk.Tk()
prozor.title("Borba za teritoriju")

igrac=stanje["na_potezu"]

print("Igrac na potezu je: ", igrac)
print("Dozvoljeni potezi: ", dozvoljeni_potezi(stanje, igrac))

oznaka=prikazi_igraca_na_potezu(prozor, igrac)

platno=tk.Canvas(prozor)
platno.pack(pady=10)

prikazi_tablu(platno, stanje)


def obradi_izbor(boja):
    igrac=stanje["na_potezu"]
    if validan_potez(stanje, igrac, boja):
      messagebox.showinfo("Potez", "Ispravan potez, izabrana je boja: "+ str(boja))
    else:
      messagebox.showinfo("Greska", "Nedozvoljen potez!")
prikazi_izbor_boje(prozor, stanje, stanje["na_potezu"], obradi_izbor)

kraj, pobednik=kraj_igre(stanje)
if kraj:
    prikazi_kraj_igre(prozor, pobednik)

 
prozor.mainloop()