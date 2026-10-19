from random import randint
x = [randint(-50, 50) for el in range(100)]
#zad. 1


for _ in range(10):
    print(randint(1, 100))
#zad. 2
x=[]
for _ in range(20):
    el = randint(100, 200)
print(el)
if el % 2 == 0 and el % 5 != 0:
    x.append(el)
print(x)
#zad.3
d = 0
v = 0
b = 0
n = 0
k = 0
zdanie = ("vvvvfddsbjwdnjdkndvb: ")
for znak in zdanie:
    if znak == "d":
        d += 1
    elif znak == "v":
        v += 1
    elif znak == "b":
        b += 1
    elif znak == "n":
        n += 1
    elif znak == "k":
        k += 1
print("d:", d)
print("v:", v)
print("b:", b)
print("n:", n)
print("k:", k)
#zad. 5
from random import randint
y = 0
lista = [randint(-50,50) for el in range(100)]
print(lista)
for el in lista:
    if el < 0:
        y += 1
print(y)
#zad. 6
from random import randint
y = 0
lista = [randint(-50,50) for el in range(100)]
print(lista)
for el in lista:
    if el >= 0:
        y += 1
print(y)
    #zadanie 7
y = []
for el in x:
    if el %2 == 0:
        y.append(el)
print(y)
    #zadanie 8
y = []
for el in x:
    if el %2 != 0:
        y.append(el)
print(y)
    #zadanie 9 
y = []
for el in x:
    if el %5 == 0 and el %7 == 0:
        y.append(el)
print(y)
    #zadanie 10
a = int(input("a: "))
y = 0
for el in x:
    if el == a:
        y += 1
print(f"{a} wystepuje {y} razy")
    #zadanie 11
def mix_max_index(x):
    min_index = 0
    max_index = 0
    for i in range(len(x)):
        if x[i] < x[min_index]:
            min_index = i
        if x[i] > x[max_index]:
            max_index = i
    print(f"min_index: {min_index}, max_index: {max_index}")
    #zadanie 12
a = int(input("a: "))
b = int(input("b: "))
r = int(input("r: "))
z = [randint(a, b) for el in range(r)]
print(z)