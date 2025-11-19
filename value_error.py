while True:
    try:
        szam = int(input("Kérek egy egész számot! "))
        print(f"A szám négyzete: {szam ** 2}")
    except ValueError:
        print("Nem számot adtál meg!")