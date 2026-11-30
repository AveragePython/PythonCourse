# Ввести координаты x1, y1, x2, y2.
# Вывести расстояние между точками.

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())

print(f'Расстояние: {((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5}')