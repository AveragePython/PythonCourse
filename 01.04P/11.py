# Ввести координаты `x` и `y`.
# Вывести номер четверти (1–4) или сообщение, что точка на оси.

x = float(input())
y = float(input())

if x > 0 and y > 0:
    print(1)
elif x < 0 and y > 0:
    print(2)
elif x < 0 and y < 0:
    print(3)
elif x > 0 and y < 0:
    print(4)
elif x == 0 or y == 0:
    print("Лежит на оси")