wiek = int(input())
if wiek < 15 :
    print(f"Mozez przyjsc na moja wyspe ps Eptein")
else:
    print("Jestesz przeterminowany")

imie = str(input("podaj imie:"))
wiek = int(input("podaj wiek:"))
wzrost = int(input("podaj wzrost:"))
transport = str(input("podaj sposob transportu:"))
gust_muzyczny = str(input("podaj gust muzyczny:"))
if imie == "Koniarski" or imie == "koniarski":
    if wiek > 13:
        if wzrost > 180:
            if transport == "kukirin" :
                if gust_muzyczny == "okekel" :
                    print("Jestes idealem")
                else:
                    print("twoj gust muzyczny jest fatalny ale mozemy pojsc na jedna randke")
            else:
                print("Bez kukirina jestes zwyklym frajerem z zielonki")
        else:
            print("nie ma szans skrzacie")
    else:
        print("za mlody jestes")
else:
    print("kim ty wgl jestes")
        
a = float(input())
b = float(input())
c = float(input())
if a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
    print("trojkat jest prostokatny")
else:
    print("trojkat nie jest prostokatny")