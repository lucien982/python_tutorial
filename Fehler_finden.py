def main() -> None:
    alter: int = int(input("Alter: "))
    if alter < 14:
        print("Kinderkarte")
    elif alter >= 65:
        print("Seniorenkarte")
    else:
        print("Erwachsenenkarte")


if __name__ == "__main__":
    main()

# Hinter if alter < 14 fehlt der Doppelpunkt :
# Der Vergleichsoperator für „größer oder gleich“ heißt >=
# Der letzte Zweig prüft elif alter > 14:. Damit fällt genau das Alter 14 komplett durch das Raster und gibt gar nichts aus! Richtig ist hier ein einfaches else: (nicht =>).
#2  Man muss 14 eingeben, da 14 < 14 falsch ist und 14 > 14 ebenfalls falsch ist.
