# definim functia de adaugare a unui elev
def adauga_elev(catalog, nume):
    # verificam daca elevul exista deja in catalog
    if nume in catalog:
        print(f"elevul {nume}exista in catalog")
    else:
        print(f'elevul{nume} a fost adaugat')


# definim functia de eliminare a ununi elev
def elimina_elev(catalog, nume):
    if nume in catalog:
        print(f'elevul {nume} a fost eliminat')
    else:
        print(f'elevul {nume} nu a afost gasit')