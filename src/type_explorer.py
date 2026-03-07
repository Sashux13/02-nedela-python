# --- Datu tipi ---
vards = "Aleksandrs"
valsts = "Latvija"
vecums = 35
dzimsanas_gads = 1990
temperatura = 36.6
cena = 45.50
ir_autovaditaja_tiesibas = True
ir_sava_automasina = True
bernu_skaits = None
telefona_numurs = None
# ---Tipu pārbaude ---
print(type(vards))
print(type(valsts))
print(type(vecums))
print(type(dzimsanas_gads))
print(type(temperatura))
print(type(cena))
print(type(ir_autovaditaja_tiesibas))
print(type(ir_sava_automasina))
print(type(bernu_skaits))
print(type(telefona_numurs))
# --- Truthy / Falsy ---
print(bool(""))       # nav teksta simbola -> False
print(bool(" "))      # atstarpe ir simbols -> True
print(bool("0"))      # 0 ir kā teksta simbols -> True
print(bool(0))        # 0 Python loģikā tiek interpretēts kā-> False, jebkuru citu lielumu kā True
print(bool(None))     # nav vērtības -> False vērtība nav iedota
# --- TIPU KONVERSIJAS ---
print("balt" + "maize")   # teksta savienošana vienā virknē (vārdā)
print("balt" + " maize")   # teksta savienoša atsevišķi
print(int("5") + 3) # teksta 5 pārveido par skaitli un saskaita abus skaitļus kopā
print("5" + str(3)) # pārveido skaitli par tekstu un abus tekstus savieno kopā
print("Ha" * 3) # tekstu atkārto trīs reizes
print(float("3.14")) # pārveido tekstu par decimālskaitli
# print(int("3.14")) ValueError! Tekstā ir decimāldaļa, int () pieņem tikai veselus skaitļus
print(int(float("3.14"))) # pārveidoju sākumā tekstu par decimālskaitli (float) un tad nogriež decimāldaļu, jābūt uzmanīgam, jo tas neapaļo, bet burtiski nogriež visu, kas aiz komata
print(int(3.94)) # nogriež decimāldaļu burtiski uz 3
print(True + True) # True = 1, divi true saskaitīti ir 1 + 1 = 2
print(True * 10) # True = 1, 1 * 10 = 10
print(False + 5) # False = 0, 0 + 5 = 5
print(0.1 + 0.2) # 0.30000000000000004 Python iekšēji abu skaitļu summu redz savādāk, tāpēc print(0.1 + 0.2 == 0.3) būs False, nepieciešams abu skaiļu summu noapaļot līdz vienam skaitlim aiz komata.
print(round(0.30000000000000004,2)) # noapaļots iepriekšējā rindiņā esošais skaitlis
print(round(0.1 + 0.2, 2) == 0.3) # tagad izpildās vienādība
