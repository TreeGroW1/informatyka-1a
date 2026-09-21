from math import pi as PI
print(f"a - bryly b - fig plskie")
inp = input(": ").lower().strip()
if inp == "a":
    print(f"a -PP bryl b - V bryl ")
    inp = input(": ").lower().strip()
    if inp == "a":
        print("a - ppszescianu b - ppprostopadloscianu  ")
        inp = input(": ").lower().strip()
        if inp == "a":
            a = float(input("a "))
            print(f"szescian o boku {a} ma pp = {a*a}")
        elif inp == "b":
            a = float(input("a: "))
            b = float(input("b: "))
            print(f"Prostopadloscian o boku {a} i {b} ma pp = {a*b}")
        else:
            print("nie ma takiej komendy")    
    elif inp == "b":
        print("a - vszescianu b - vprostopadloscianu c - ostroslupa ")
        inp = input(": ").lower().strip()
        if inp == "a":
            a = float(input("a "))
            print(f"szescian o boku {a} ma pp = {a**3}")
        elif inp == "b":
            a = float(input("a: "))
            b = float(input("b: "))
            c = float(input("c: "))
            print(f"Prostopadloscian o boku {a}, {b} i {c} ma pp = {a*b*c}")
        elif inp == "c":
            a = float(input("a: "))
            b = float(input("b: "))
            h = float(input("h: "))
            print(f"ostroslup o podstawie {a*b} i wysokosci {h} ma V = {a*b*h/3}")
        else:
            print("nie ma takiej komendy")    
    else:
        print("nie ma takiej komendy")        
elif inp == "b":
    print(f"a -PP czworokatow b - pp pozostalych wielokatow  ")
    inp = input(": ").lower().strip()
    if inp == "a":
        print("a - ppkwadratu b - ppprostokata c - pptrapezu ")
        inp = input(": ").lower().strip()
        if inp == "a":
            a = float(input("a "))
            print(f"kwadrat o boku {a} ma pp = {a*a}")
        elif inp == "b":
            a = float(input("a: "))
            b = float(input("b: "))
            print(f"prostokat o boku {a} i {b} ma pp = {a*b}")
        elif inp == "c":
            a = float(input("a: "))
            b = float(input("b: "))
            h = float(input("h: "))
            print(f"trapez o podstawach {a} i {b} i wysokosci {h} ma pp = {(a+b)*h/2}")
        else:
            print("nie ma takiej komendy")    
    elif inp == "b":
        print("a - pptrojkata b - ppkola")
        inp = input(": ").lower().strip()
        if inp == "a":
            a = float(input("a: "))
            h = float(input("h: "))
            print(f"trojkat o podstawie {a} i wysokosci {h} ma pp = {a*h/2}")
        elif inp == "b":
            r = float(input("r: "))
            print(f"kolo o promieniu {r} ma pp = {PI*r**2}")
        else:
            print("nie ma takiej komendy")    
    else:
        print("nie ma takiej komendy")        
else:
    print("nie ma takiej komendy")