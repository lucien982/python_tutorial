import random


zahl1 :int = random.randint(2, 10)
zahl2 :int = random.randint(2, 10)
ergebnis = zahl1 * zahl2

versuche = 0


while True:
    versuche += 1
    antwort = int(input(f"Was ist {zahl1} * {zahl2}? "))
    
    if antwort == ergebnis:
        print(f"Richtig! Du hast {versuche} Versuch(e) gebraucht.")
        if versuche == 1:
            print("Super, gleich beim ersten Mal!")
        break  
    else:
        print("Leider falsch, versuch es nochmal.")
