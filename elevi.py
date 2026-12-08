def adauga_elev(catalog, id_elev, nume, clasa):
    if id_elev not in catalog:
        catalog[id_elev] = {
            "nume": nume,
            "clasa": clasa,
            "note": [],
            "observatii": []
        }
        return True
    return False


def sterge_elev(catalog, id_elev):
    if id_elev in catalog:
        del catalog[id_elev]
        return True
    return False
