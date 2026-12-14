def main() -> None:
    """
    Kommazahlen schön ausgeben.
    """
    preis: float = 10 / 3
    print(f"Preis: {preis} Euro")
    print(f"Preis: {preis:.2f} Euro")


if __name__ == "__main__":
    main()
    #1 das 2 ist auf 2 kommastellen begrezt das 1 nicht
    #2  :.2f begrentzt die nachkommastellen auf 2 

    
 #Das Wichtigste

#input("Frage") liest einen Text ein – immer vom Typ str.
#Umwandeln: int("15") ergibt 15, float("2.5") ergibt 2.5, str(15) ergibt "15".
#import random steht ganz oben. Dann: random.randint(a, b) (ganze Zahl von a bis b), random.choice(liste) (zufälliges Element).
#f"{wert:.2f}" gibt eine Kommazahl mit zwei Nachkommastellen aus.