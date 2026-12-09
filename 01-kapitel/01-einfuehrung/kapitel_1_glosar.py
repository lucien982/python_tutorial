def main() -> None:
    """
    Mein erstes Python-Programm.
    """
    print("Hallo, Welt!")
    # es wird ein Text angezeigt der Hallo, Welt! sagt.
if __name__ == "__main__":
    main()

def main() -> None:
    """
    Rechnen und Datentypen.
    """
    print(7 + 3) #Ich denke es wird addiert
    print(7 - 3) #Ich denke es wird subtraiert
    print(7 * 3) #Ich denke es wird mal gerechnet
    print(7 / 3) #Ich denke es wird geteilt gerechnet
    print(7 // 3)   #Ich denke es wird geteilt gerechnet aber ohne rest
    print(7 % 3) #Ich denke es wird der rest angegeben 
    print(7 ** 3) # Ich denke es wird quadrirt 

    print(type(5))
    print(type(5.0))
    print(type("5"))
    print(type(7 > 3))


if __name__ == "__main__":
    main()



    def main() -> None:
     """
    Das Plus-Zeichen bei Zahlen und Texten.
    """
    print(5 + 5) # plus gerechnet
    print("5" + "5") #wird halt hin geschrieben 
    print("Hallo" + " " + "Welt") # wird mit lehrzeichen hin geschrieben 
   # print("5" + 5) fehler
    print("Ha" * 3) # es wird 3 mal das selbe geschrieben


if __name__ == "__main__":
    main()

def main() -> None:
    """
    Variablen, Zuweisungen und Ausgaben.
    """
    x: int = 7 # X wert
    y: int = 9 # Y wert
    summe: int = x + y # summe 

    print(summe) # summe wird angezeigt
    print(str(x) + " + " + str(y) + " = " + str(summe)) # es wird summe mit rechnung angezeigt
    print(f"{x} + {y} = {summe}") # hier wird auch summe mit rechnung angezeigt aber es wurde ein f-String benutzt


if __name__ == "__main__":
    main()

   # Das Wichtigste

#print(...) gibt etwas auf der Konsole aus.
#Rechenzeichen: + - * /, ganzzahlige Division //, Rest %, Potenz **.
#Datentypen: int (ganze Zahl), float (Kommazahl), str (Text), bool (True oder False).
#Eine Variable speichert einen Wert: alter: int = 15.
#In einem f-String stehen Variablen in geschweiften Klammern: f"Ich bin {alter} Jahre alt."