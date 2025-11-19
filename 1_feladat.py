osztando = 10
while True:
    try:
        oszto = int(input(f"Mennyivel osszam el a {osztando} számot? "))
        print(f"A {osztando} és {oszto} hányadosa: {osztando/oszto}")
        break
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError: Nullával nem osztunk.\n{e}")
    except ValueError as e:
        print(f"ValueError: Nem számot adtál meg.\n{e}")