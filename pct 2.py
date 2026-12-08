def adauga_nota(catalog, nume, nota):
    if nume not in catalog:
        print(f"Elevul {nume} nu exista")
        return

    if not (1 <= nota <= 10):
        print("Nota trebuie sa fie intre 1 si 10.")
        return

    catalog[nume]["note"].append(nota)
    print(f"Nota {nota} a fost adaugata pentru {nume}")


def sterge_nota(catalog, nume, numar_nota):
    if nume not in catalog:
        print(f"Elevul {nume} nu exista.")
        return

    note = catalog[nume]["note"]
    pozitie = numar_nota - 1
    if 0 <= pozitie < len(note):
        nota_stearsa = note.pop(pozitie)
        print(f"Nota {nota_stearsa} a fost stearsa pentru {nume}.")
    else:
        print("Pozitia notei este invalida.")
