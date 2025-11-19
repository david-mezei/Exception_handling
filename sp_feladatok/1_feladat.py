def listaba_rendez(futtatasok):
    szamok_listaja = []
    for i in range(1, futtatasok + 1):
        while True: 
            try:
                szam = int(input(f"Kérem a(z) {i}. számot! "))
                szamok_listaja.append(szam)
                break    
            except ValueError as e:
                print(f"{e}\nKérlek számot adj meg!")
    print(szamok_listaja)


while True: 
    try:
        runs = int(input("Hányszor fusson le a program? " ))
        break
    except ValueError:
        print("Számot adj meg!")

listaba_rendez(runs)