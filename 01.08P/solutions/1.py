# Ввести натуральное число. Вывести сумму его цифр.

number = int(input("Введите число: "))
s = 0
while number != 0:
    s += number % 10
    number //= 10
print(s)