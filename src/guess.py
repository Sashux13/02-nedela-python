import random # Ielādē (importē) random moduli, lai programmā varētu izmantot funkcijas, kas ģenerē nejaušus skaitļus vai nejaušas izvēles.

while True: # Ārējais cikls kontrolē visu spēli un ļauj sākt jaunu spēli.
    secret = random.randint(1, 100) # Šī rinda ģenerē nejaušu skaitli no 1 līdz 100 un saglabā to mainīgajā secret
    attempts = 0 # Atiestata mēģinājumu skaitītāju jaunai spēlei.
    max_attempts = 10 # Maksimālais mēģinājumu skaits

    print("\nEs esmu izvēlējies skaitli no 1 līdz 100.")
    print(f"Tev ir {max_attempts} mēģinājumi, lai to uzminētu.") # Tiek ievietota mainīgā vērtība tekstā.

    while True: # Cikls kontrolē minēšanas procesu.
        try:
            guess = int(input("Tavs minējums: "))
        except ValueError:
            print("Lūdzu ievadi skaitli.")
            continue

        attempts += 1 # Šī rinda pieskaita vienu mēģinājumu pēc derīgas ievades.

        if guess > secret:
            print("Par lielu!")

        elif guess < secret:
            print("Par mazu!")

        else:
            print("Uzminēji!")
            print(f"Tu uzminēji {attempts} mēģinājumos.")
            break # Iziet no minēšanas cikla, ja skaitlis ir uzminēts.

        remaining = max_attempts - attempts # Aprēķina cik mēģinājumi vēl ir palikuši.

        if remaining == 1:
            print("Tev palicis pēdējais mēģinājums!")
        else:
            print(f"Tev palikuši {remaining} mēģinājumi.")

        if attempts == max_attempts:
            print("Beidzās mēģinājumi.")
            print(f"Pareizais skaitlis bija: {secret}")
            break # Iziet no minēšanas cikla, ja beigušies visi mēģinājumi.

    while True: # Cikls ir ievades validācijai, tas turpinās līdz lietotājs ievada pareizu atbildi.
        again = input("Vai vēlies spēlēt vēlreiz? (j/n): ").strip().lower()

        if again in ["j", "n"]: # Pārbauda, vai mainīgais again atrodas sarakstā ar atļautajām vērtībām
            break
        else:
            print("Lūdzu ievadi tikai 'j' vai 'n'.")

    if again == "n":
        print("Paldies par spēli!")
        break # Iziet no ārējā cikla un beidz programmu.