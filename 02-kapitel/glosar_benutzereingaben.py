def main() -> None:
    """
    Benutzereingaben.
    """
    name: str = input("Wie heißt du? ") #input sorgt dafür das du im terminal sachen ein tragen musst
    print(f"Hallo {name}!")

    alter_text: str = input("Wie alt bist du? ")
    alter: int = int(alter_text)
    print(f"In zehn Jahren bist du {alter + 10} Jahre alt.")


if __name__ == "__main__":
    main()
    # 1 input sorgt dafür das du im terminal sachen ein tragen musst
    # 2 alter_text ist vom Typ str, weil die Funktion input() die Eingabe immer als Text speichert.
    #   alter ist vom Typ int, weil die Funktion int() den Text in eine ganze Zahl umwandelt.
    # 3 int() wandelt einen Text, der eine Zahl enthält, in eine ganze Zahl um.