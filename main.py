import tkinter as tk
from stanje import napravi_inicijalno_stanje, P1, P2, PALETA, validan_potez,kraj_igre, dozvoljeni_potezi
from interface import prikazi_tablu, prikazi_izbor_boje, prikazi_igraca_na_potezu, prikazi_kraj_igre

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

prikazi_tablu(prozor, stanje)
prikazi_igraca_na_potezu(prozor, stanje["na_potezu"])
kraj, pobednik=kraj_igre(stanje)

if kraj:
  prikazi_kraj_igre(prozor, pobednik)

def obradi_izbor(boja):
    igrac=stanje["na_potezu"]
    if validan_potez(stanje, igrac, boja):
     print("Ispravan potez, izabrana je boja: ", boja)
    else:
     print("Nedozvoljen potez!")
prikazi_izbor_boje(prozor, stanje, stanje["na_potezu"], obradi_izbor)


prozor.mainloop()