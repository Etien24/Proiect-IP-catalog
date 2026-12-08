import sys
sys.dont_write_bytecode = True

import tkinter as tk
from elevi.elevi import adauga_elev, sterge_elev
from note.note import adauga_nota, sterge_nota
from observatii.observatii import adauga_observatie
from statistici.statistici import arata_diagrama_clase, arata_evolutie_elev

catalog = {}

adauga_elev(catalog, "Ion Popescu", "Ion Popescu", "IA1")
adauga_elev(catalog, "Maria Ionescu", "Maria Ionescu", "IA1")
adauga_elev(catalog, "Andrei Radu", "Andrei Radu", "IA2")


adauga_nota(catalog, "Ion Popescu", 5)
adauga_nota(catalog, "Ion Popescu", 7)
adauga_nota(catalog, "Ion Popescu", 9)
adauga_nota(catalog, "Maria Ionescu", 8)
adauga_nota(catalog, "Andrei Radu", 10)

sterge_nota(catalog, "Ion Popescu", 2)


adauga_observatie(catalog, "Ion Popescu", "Progres constant pe tot semestrul")


root = tk.Tk()
root.title("Catalog - Primele 4 puncte")
tk.Button(root, text="Diagrama pe clase", command=lambda: arata_diagrama_clase(catalog)).pack(pady=10)
tk.Button(root, text="Evolutia lui Ion Popescu", command=lambda: arata_evolutie_elev(catalog, "Ion Popescu")).pack(pady=10)
root.mainloop()
