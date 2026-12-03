# Ввести три длины сторон. Вывести «треугольник существует»
# или «не существует».

a = float(input())
b = float(input())
c = float(input())

if a + b > c and a + c > b and b + c > a:
    print("Треугольник существует")
else:
    print("Не существует")