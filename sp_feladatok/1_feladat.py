szamok_listaja = []
for i in range(1, 4):
    while True: 
        try:
            szam = int(input(f"Kérem a(z) {i}. számot! "))
            szamok_listaja.append(szam)
            break    
        except ValueError as e:
            print(f"{e}\nKérlek számot adj meg!")
    print(szamok_listaja)