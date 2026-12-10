# Ввести натуральное число > 1. Вывести «простое» или «составное».

n = int(input("Введите число: "))
if n == 1:
    counter = -1
else:
    counter = 0
    for i in range(2, n + 1):
        if n % i == 0:
            counter += 1
if counter > 2:
    print("Составное")
elif counter == -1:
    print('Не простое и не составное')
else:
    print("Простое")