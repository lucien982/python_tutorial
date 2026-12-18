def main() -> None:
    
    
    
    note: int = int(input("Gib eine Note (1-6) ein: "))

    if note == 1:
        print("Sehr gut!")
    elif note == 2:
        print("Gut!")
    elif note == 3 or note == 4:
        print("Bestanden!")
    else:
        print("Nicht bestanden!")


if __name__ == "__main__":
    main()
