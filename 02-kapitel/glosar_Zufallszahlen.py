import random


def main() -> None:
    """
    Zufallszahlen erzeugen.
    """
    wurf: int = random.randint(1, 6)
    print(f"Du hast eine {wurf} gewürfelt.")

    farbe: str = random.choice(["rot", "grün", "blau"])
    print(f"Die Zufallsfarbe ist {farbe}.")


if __name__ == "__main__":
    main()
    #1 Es ändert sich die Frabe und Zahl der rest bleibt gleich 
    #2 random.randint ist für Zahlen,random.choice ist für Wörter
    #3 def main() -> None:
    #  """Zufallszahlen erzeugen."""
    # wurf: int = random.randint(1, 20)
    # print(f"Du hast eine {wurf} gewürfelt.")
    # farbe: str = random.choice(["rot", "grün", "blau"])
    # print(f"Die Zufallsfarbe ist {farbe}.")
    # if __name__ == "__main__":
    # main()