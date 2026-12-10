# Ввести N. Вывести первые N чисел Фибоначчи (0, 1, 1, 2, 3, 5, 8, ...).

a = 0
b = 1
n = int(input())
if n == 1:
    print(0)
elif n == 2:
    print(0, 1)
else:
    print(0, 1, end = ' ')
    for i in range(n - 2):
        c = a + b
        print(c, end=' ')
        a = b
        b = c