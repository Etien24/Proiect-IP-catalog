import tkinter as tk


def calculeaza_medie_elev(elev):
    if len(elev["note"]) == 0:
        return 0
    suma = 0
    for n in elev["note"]:
        suma = suma + n
    return round(suma / len(elev["note"]), 2)


def culoare_dupa_nota(valoare):
    if valoare >= 8.5:
        return "#10B981"
    elif valoare >= 7.0:
        return "#3B82F6"
    elif valoare >= 5.0:
        return "#F59E0B"
    else:
        return "#EF4444"


def deseneaza_axa_si_grid(canvas, x_start, x_end, y_jos, scala):
    valori_axa = [0, 2, 4, 5, 6, 8, 10]
    for val in valori_axa:
        y = y_jos - val * scala
        if val == 5:
            canvas.create_line(x_start, y, x_end, y, fill="#FCA5A5", dash=(4, 4), width=1)
            canvas.create_text(x_start - 15, y, text="5 (prag)", anchor="e", fill="#EF4444", font=("Helvetica", 9, "bold"))
        elif val == 0:
            canvas.create_line(x_start, y, x_end, y, fill="#64748B", width=2)
            canvas.create_text(x_start - 15, y, text="0", anchor="e", fill="#475569", font=("Helvetica", 10))
        else:
            canvas.create_line(x_start, y, x_end, y, fill="#E2E8F0", width=1)
            canvas.create_text(x_start - 15, y, text=str(val), anchor="e", fill="#64748B", font=("Helvetica", 10))

    y_sus = y_jos - 10 * scala
    canvas.create_line(x_start, y_sus, x_start, y_jos, fill="#64748B", width=2)


def medii_pe_clase(catalog):
    sume = {}
   numar = {}
    for id_elev in catalog:
        clasa = catalog[id_elev]["clasa"]
        for n in catalog[id_elev]["note"]:
            if clasa not in sume:
                sume[clasa] = 0
                numar[clasa] = 0
            sume[clasa] = sume[clasa] + n
            numar[clasa] = numar[clasa] + 1

    rezultat = {}
    for clasa in sume:
        rezultat[clasa] = round(sume[clasa] / numar[clasa], 2)
    return rezultat


def arata_diagrama_clase(catalog):
    fereastra = tk.Toplevel()
    fereastra.title("Statistici - Medii pe clase")
    canvas = tk.Canvas(fereastra, width=660, height=440, bg="#F8FAFC", highlightthickness=0)
    canvas.pack()

    canvas.create_rectangle(0, 0, 660, 65, fill="#1E293B", outline="")
    canvas.create_text(30, 24, text="Medii Generale pe Clase", anchor="w", fill="white", font=("Helvetica", 15, "bold"))
    canvas.create_text(30, 46, text="Comparatie intre grupele/clasele din catalog (scara 1 - 10)", anchor="w", fill="#94A3B8", font=("Helvetica", 10))

    medii = medii_pe_clase(catalog)
    if len(medii) == 0:
        canvas.create_text(330, 240, text="Nu exista note inregistrate in catalog.", fill="#64748B", font=("Helvetica", 12))
        return

    x_start = 95
    x_end = 610
    y_jos = 365
    scala = 26

    deseneaza_axa_si_grid(canvas, x_start, x_end, y_jos, scala)

    numar_clase = len(medii)
    spatiu_total = x_end - x_start
    pas = spatiu_total // (numar_clase + 1)
    latime_bara = 56
    x = x_start + pas - latime_bara // 2

    for clasa in medii:
        medie = medii[clasa]
      inaltime = medie * scala
        y_sus = y_jos - inaltime
        culoare = culoare_dupa_nota(medie)

        canvas.create_rectangle(x + 4, y_sus + 4, x + latime_bara + 4, y_jos, fill="#CBD5E1", outline="")
        canvas.create_rectangle(x, y_sus, x + latime_bara, y_jos, fill=culoare, outline="#1E293B", width=1)

        canvas.create_rectangle(x + 6, y_sus - 26, x + latime_bara - 6, y_sus - 6, fill="white", outline=culoare, width=1)
        canvas.create_text(x + latime_bara // 2, y_sus - 16, text=str(medie), fill="#0F172A", font=("Helvetica", 10, "bold"))

        canvas.create_text(x + latime_bara // 2, y_jos + 20, text=clasa, fill="#1E293B", font=("Helvetica", 11, "bold"))
        x = x + pas


def arata_evolutie_elev(catalog, id_elev):
    if id_elev not in catalog:
        return
    elev = catalog[id_elev]
    medie_generala = calculeaza_medie_elev(elev)

    fereastra = tk.Toplevel()
    fereastra.title("Evolutie - " + elev["nume"])
    canvas = tk.Canvas(fereastra, width=660, height=440, bg="#F8FAFC", highlightthickness=0)
    canvas.pack()

    canvas.create_rectangle(0, 0, 660, 65, fill="#1E293B", outline="")
    canvas.create_text(30, 24, text="Evolutia notelor: " + elev["nume"], anchor="w", fill="white", font=("Helvetica", 15, "bold"))
    subtitlu = "Clasa: " + elev["clasa"] + "   |   Total note: " + str(len(elev["note"])) + "   |   Media: " + str(medie_generala)
    canvas.create_text(30, 46, text=subtitlu, anchor="w", fill="#94A3B8", font=("Helvetica", 10))

    if len(elev["note"]) == 0:
        canvas.create_text(330, 240, text="Elevul nu are note inregistrate.", fill="#64748B", font=("Helvetica", 12))
        return
      x_start = 95
    x_end = 610
    y_jos = 365
    scala = 26

    deseneaza_axa_si_grid(canvas, x_start, x_end, y_jos, scala)

    y_medie = y_jos - medie_generala * scala
    canvas.create_line(x_start, y_medie, x_end, y_medie, fill="#10B981", dash=(6, 3), width=2)
    canvas.create_text(x_end, y_medie - 10, text="Media: " + str(medie_generala), anchor="e", fill="#059669", font=("Helvetica", 9, "bold"))

    puncte = []
    numar_note = len(elev["note"])
    if numar_note == 1:
        pas = 0
        x = (x_start + x_end) // 2
    else:
        pas = (x_end - x_start - 80) // (numar_note - 1)
        x = x_start + 40

    for n in elev["note"]:
        y = y_jos - n * scala
        puncte.append((x, y, n))
        x = x + pas

    if len(puncte) >= 2:
        coordonate_zona = [puncte[0][0], y_jos]
        for p in puncte:
            coordonate_zona.append(p[0])
            coordonate_zona.append(p[1])
        coordonate_zona.append(puncte[-1][0])
        coordonate_zona.append(y_jos)
        canvas.create_polygon(coordonate_zona, fill="#DBEAFE", outline="")

    for i in range(len(puncte) - 1):
        canvas.create_line(puncte[i][0], puncte[i][1], puncte[i + 1][0], puncte[i + 1][1], fill="#2563EB", width=3)

    index = 1
    for p in puncte:
       culoare_punct = culoare_dupa_nota(p[2])
        canvas.create_oval(p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7, fill="white", outline="#2563EB", width=2)
        canvas.create_oval(p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4, fill=culoare_punct, outline="")
        canvas.create_text(p[0], p[1] - 18, text=str(p[2]), fill="#0F172A", font=("Helvetica", 10, "bold"))
        canvas.create_text(p[0], y_jos + 18, text="Nota " + str(index), fill="#475569", font=("Helvetica", 9))
        index = index + 1
