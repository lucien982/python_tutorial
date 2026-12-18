
def main() -> None:
    """
    Berechnet den Rabatt und den reduzierten Endpreis.
    """
    preis: float = float(input("Gib den ursprünglichen Preis in Euro ein: "))
    prozent: float = float(input("Gib den Rabatt in Prozent ein: "))

    rabatt: float = preis * prozent / 100
    neuer_preis: float = preis - rabatt

    print(f"Rabatt: {rabatt:.2f} Euro")
    print(f"Neuer Preis: {neuer_preis:.2f} Euro")


if __name__ == "__main__":
    main()

   


