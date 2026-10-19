from random import randint
x = [randint(-50, 50) for el in range(100)]
    #zadanie 7
# y = []
# for el in x:
#     if el %2 == 0:
#         y.append(el)
# print(y)
    #zadanie 8
# y = []
# for el in x:
#     if el %2 != 0:
#         y.append(el)
# print(y)
    #zadanie 9 
# y = []
# for el in x:
#     if el %5 == 0 and el %7 == 0:
#         y.append(el)
# print(y)
    #zadanie 10
# a = int(input("a: "))
# y = 0
# for el in x:
#     if el == a:
#         y += 1
# print(f"{a} wystepuje {y} razy")
    #zadanie 11
# def mix_max_index(x):
#     min_index = 0
#     max_index = 0
#     for i in range(len(x)):
#         if x[i] < x[min_index]:
#             min_index = i
#         if x[i] > x[max_index]:
#             max_index = i
#     print(f"min_index: {min_index}, max_index: {max_index}")
    #zadanie 12
a = int(input("a: "))
b = int(input("b: "))
r = int(input("r: "))
z = [randint(a, b) for el in range(r)]
print(z)