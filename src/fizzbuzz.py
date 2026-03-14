# FizzBuzz uzdevums (FizzBuzz māca kā dators iziet cauri daudzām lietām un pieņem lēmumu katrai no tām.)

import sys # Ļauj izmantot sys.argv, lai dabūtu skaitli, ko ieraksta pēc faila nosaukuma, ļauj programmai redzēt to, ko ieraksa terminālī, palaižot programmu.

if len(sys.argv) < 2: # Sys.argv ir saraksts ar programmas nosaukumu un terminālī ievadītajiem argumentiem. Sys.argv vienmēr satur: programmas nosaukumu un visus argumentus pēc tā. Sys.argv = ['fizzbuzz.py', '15'] - šis atbilst <2.
    print("Lietošana: python fizzbuzz.py <skaitlis>")
    exit()

try:
    N = int(sys.argv[1]) # Paņem pirmo argumentu no termināļa un pārvērš to par skaitli
except ValueError:
    print("Argumentam jābūt skaitlim")
    exit()

for i in range(1, N + 1): # Cikls iet cauri skaitļiem no 1 līdz N
    if i % 3 == 0 and i % 5 == 0: # Vispirms pārbauda abus nosacījumus, jo citādi pirmais izpildīsies kāds no pārējiem diviem un FizzBuzz nekad netiktu izpildīts.
        print("FizzBuzz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    else:
        print(i)