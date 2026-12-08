def adauga_observatie(catalog, id_elev, observatie):
    if id_elev in catalog:
        if observatie != "":
            catalog[id_elev]["observatii"].append(observatie)
            return True
    return False
