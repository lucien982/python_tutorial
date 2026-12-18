def main() -> None:
   
    zahl: int = int(input("Gib eine ganze Zahl ein: "))

    if zahl % 2 == 0:
        print(f"{zahl} ist gerade.")
    else:
        print(f"{zahl} ist ungerade.")


if __name__ == "__main__":
    main()