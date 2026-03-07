# Vienību konvertors
# Programma ļauj konvertēt km ↔ mi, kg ↔ lb, L ↔ gal un USD ↔ EUR
# Lietotājs izvēlas konversiju un virzienu, pēc tam ievada vērtību

# Konversijas koeficienti (konstantes)
KM_TO_MI = 0.621371
KG_TO_LB = 2.20462
L_TO_GAL = 0.264172
USD_TO_EUR = 0.84235020

# Lietotāja izvēlne
print("Izvēlies konversiju:")
print("1) km <-> mi")
print("2) kg <-> lb")
print("3) L <-> gal")
print("4) $ <-> €")

izvele = input("> ")

try: # try mēģina izpildīt kodu; ja lietotājs neievada skaitli, except noķer ValueError un dod paziņojumu par nepareizu ievadi
    if izvele == "1":
        print("Virziens:")
        print("1) km -> mi")
        print("2) mi -> km")
        
        virziens = input("> ")

        if virziens == "1": # if – ja nosacījums ir patiess, izpilda šo bloku
            km = float(input("Ievadi kilometrus: "))
            mi = km * KM_TO_MI
            print(f"{km:.2f} km = {mi:.2f} mi") #f-strings - teksts, kurā var ērti ievietot mainīgo vērtības. 2f pasaka, ka nepieciešami divi skaitļi aiz komata.

        elif virziens == "2": # elif – citādi, ja iepriekšējais nosacījums nebija patiess, bet šis ir
            mi = float(input("Ievadi jūdzes: "))
            km = mi / KM_TO_MI
            print(f"{mi:.2f} mi = {km:.2f} km")

        else:
            print("Nepareizs virziens") # else – ja neviens no iepriekšējiem nosacījumiem nav patiess

    elif izvele == "2":
        print("Virziens:")
        print("1) kg -> lb")
        print("2) lb -> kg")
        virziens = input("> ")

        if virziens == "1":
            kg = float(input("Ievadi kilogramus: "))
            lb = kg * KG_TO_LB
            print(f"{kg:.2f} kg = {lb:.2f} lb")

        elif virziens == "2":
            lb = float(input("Ievadi mārciņas: "))
            kg = lb / KG_TO_LB
            print(f"{lb:.2f} lb = {kg:.2f} kg")

        else:
            print("Nepareizs virziens")

    elif izvele == "3":
        print("Virziens:")
        print("1) L -> gal")
        print("2) gal -> L")
        virziens = input("> ")

        if virziens == "1":
            L = float(input("Ievadi litrus: "))
            gal = L * L_TO_GAL
            print(f"{L:.2f} L = {gal:.2f} gal")

        elif virziens == "2":
            gal = float(input("Ievadi galonus: "))
            L = gal / L_TO_GAL
            print(f"{gal:.2f} gal = {L:.2f} L")

        else:
            print("Nepareizs virziens")

    elif izvele == "4":
        print("Virziens:")
        print("1) $ -> €")
        print("2) € -> $")
        virziens = input("> ")

        if virziens == "1":
            usd = float(input("Ievadi dolārus: "))
            eur = usd * USD_TO_EUR
            print(f"{usd:.2f} $ = {eur:.2f} €")

        elif virziens == "2":
            eur = float(input("Ievadi eiro: "))
            usd = eur / USD_TO_EUR
            print(f"{eur:.2f} € = {usd:.2f} $")

        else:
            print("Nepareizs virziens")

    else:
        print("Nepareiza izvēle")

except ValueError:
    print("Ievadītajai vērtībai jābūt skaitlim")   