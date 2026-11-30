# Ввести трёхзначное число.
# Вывести сумму цифр и число в обратном порядке.

number = int(input())
last_digit = number % 10
middle_digit = (number // 10) % 10
first_digit = number // 100
print(last_digit + middle_digit + first_digit)
print(last_digit * 100 + middle_digit * 10 + first_digit)