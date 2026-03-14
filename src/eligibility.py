# Atbilstības pārbaudītājs
# Programma nosaka, vai persona var balsot, īrēt auto, saņemt senioru vai studentu atlaidi

# Jautājumu logs
try:
    vecums = int(input("Ievadi vecumu: "))

    if vecums < 0:
        print("Vecums nevar būt negatīvs") 
        exit()

except ValueError:
    print("Vecumam jābūt skaitlim")
    exit()
#------------------------------------------------------------------------
atbilde = input("Vai ir autovadītāja apliecība? (j/n): ").strip().lower() #Programma nāk pretī lietotājam un gadījumā ja ielikta netīšām atstarpe vai izmantots lielais burts, tas izņem atstarpes un pārveido tekstu uz mazajiem burtiem

if atbilde not in ["j", "n"]: #Ievadītajai atbildei ir jābūt dotajā listē, kas sastāv tikai no j vai n
    print("Lūdzu ievadi tikai 'j' vai 'n'")
    exit()

ir_aplieciba = atbilde == "j"
#------------------------------------------------------------------------
atbilde = input ("Vai ir students? (j/n): ").strip().lower()

if atbilde not in ["j", "n"]:
    print("Lūdzu ievadi tikai 'j' vai 'n'")
    exit()

ir_students = atbilde == "j"
#------------------------------------------------------------------------
atbilde = input ("Vai ir veterāns? (j/n?): ").strip().lower()

if atbilde not in ["j", "n"]:
    print("Lūdzu ievadi tikai 'j' vai 'n'")
    exit()

ir_veterans = atbilde == "j"
#-------------------------------------------------------------------------
# Nosacījumi
var_balsot = vecums >= 18
var_iret_auto = ir_aplieciba and vecums >= 21
studentu_atlaide = ir_students and 16 <= vecums <= 26
pensionaru_atlaide = ir_veterans or vecums >= 65

# Rezultātu analīze
print("---")
print(f"Balsošana: {'Jā ✓' if var_balsot else 'Nē ✗'}")
print(f"Auto īre: {'Jā ✓' if var_iret_auto else 'Nē ✗'}")
print(f"Studentu atlaide: {'Jā ✓' if studentu_atlaide else 'Nē ✗'}")
print(f"Senioru atlaide: {'Jā ✓' if pensionaru_atlaide else 'Nē ✗'}")
