#1
x: int = 8
y: int = 5
Fläscheninhalt : int = x * y 
Umfang : int = x + y + x + y
print (f"{x}*{y}={Fläscheninhalt}") # Fläscheninhalt 
print (f"{x}+{y}+{x}+{y}={Umfang}")

#2
Sekunden :int=1455
Minuten:int= Sekunden//60 
Sekunden_rest:int= Sekunden%60
print(f"{Minuten}")
print(f"{Sekunden_rest} ")

#3
def main() -> None:
    preis: float = 2.50 #IndentationError: expected an indented block after function definition on line 27
    anzahl: int = 4
    print(f"Gesamt: {preis} * {anzahl} Euro")
    print("Anzahl: " )
    print(f"{preis}")


if __name__ == "__main__":
    main()
    def main() -> None:
    anzahl: int = 4
    print(f"Gesamt: {preis * anzahl} Euro)
    print("Anzahl: " + anzahl)
    print(Preis)


if __name__ == "__main__":
    main()